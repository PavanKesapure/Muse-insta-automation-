#!/usr/bin/env python3
"""AI tech reels pipeline: research -> script -> storyboard -> render -> QA
-> approval -> publish. State lives in each run folder's state.json so a
restarted run resumes instead of repeating work (incl. never double-posting).

QA v2 (2026-12-16, overnight wave 2B):
- Style is per ACCOUNT, both slots: EN @aionpaper.daily = papercut-explainer,
  HI @kagazparai = paper-reel. Opus-kinetic is banned on these accounts.
- validate-storyboard accepts BOTH schemas: legacy {start,end,voice} and
  current {t:"0-3s",asset,on_screen,visual} (never crashes on schema drift).
- qa-video: frame-0 non-blank, loudness LUFS/true-peak, silence/freeze/black
  detection, duration 24-50s, cover exists+1080x1920, duplicate sha256 vs
  topic log / sibling run files, caption hashtag WARN >5, fake-bait check.
  PASS/WARN exit 0 (WARN-only still publishable, reported); any FAIL exit 1.
- qa-video motion gate (2026-12-16, overnight wave 7A, WARN-only initially):
  thresholded frame-diff on the rendered file, sampled 10fps at 108x192 gray
  (ffmpeg raw frames + PIL histogram; pure-Python fallback without PIL).
  A sampled interval is a motion frame when >=1.0% of pixels change by >16/255
  (thresholding keeps paper grain / idle parallax drift from passing alone;
  the raw >4/255 motion % and median changed-pixel % are reported alongside).
  WARN if motion frames <50% or longest flat segment >1.5s; never FAIL yet,
  and a measurement error is WARN, not a publish blocker. Tighten only after
  a week of measured numbers (wave-6 research T1).
- Bait = fake promise only. A genuine comment question ("comment mein apna
  station batao", "APNA STATION COMMENT KARO") is allowed, and a keyword CTA
  ("comment REPO") is allowed when the promised link is actually delivered
  in the caption text. Keyword/promise with no delivered link = FAIL.
CLI is backward compatible: all pre-v2 subcommands/flags keep working;
new flags are optional.
"""
import argparse, hashlib, json, math, re, subprocess, sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path.home() / "workspace/goals/ai-tech-instagram-reels-channel"
FILES = ROOT / "files"
LOG = ROOT / "hidden_files/topic_log.jsonl"
IG_CLI = "/opt/hatch/bin/instagram-cli"
SLOTS = ["morning", "evening"]
# Locked per-account styles, identical for morning and evening slots.
ACCOUNT_STYLES = {"aionpaper.daily": "papercut-explainer",
                  "kagazparai": "paper-reel"}
LANG_STYLES = {"en": "papercut-explainer", "hi": "paper-reel"}
ACCOUNT_LANG = {"aionpaper.daily": "en", "kagazparai": "hi"}
# Back-compat name: STYLES is now the account->style mapping (was slot->style,
# with the banned opus-kinetic for evenings). Slot choices use SLOTS.
STYLES = dict(ACCOUNT_STYLES)
BANNED_STYLES = {"opus-kinetic", "opus", "kinetic"}

# --- Fake-bait detection (promise vs delivery, not substring ban) ----------
_LINK_RE = re.compile(r"(https?://|www\.|github\.com/|t\.me/|bit\.ly/)", re.I)
# Words that follow "comment" in genuine CTAs, never a keyword promise.
_COMMENT_OK_WORDS = {"karo", "kar", "karen", "karein", "your", "yours", "mein",
                     "me", "below", "answer", "station", "here", "now",
                     "please", "karke", "batao", "bataiye", "the", "a", "an",
                     "if", "what", "which", "would", "do", "did", "is"}
# Promises that are fake regardless of any link in the caption.
_ALWAYS_BAIT = [
    (re.compile(r"\bfollow\s+(?:karo\s+)?(?:for|to|warna|nahi\s+to)\s+"
                r"(?:part|see|unlock|watch|get\s+part)", re.I),
     "follow-for-part-2 bait"),
    (re.compile(r"\bfollow\s+(?:karo\s+)?warna\b", re.I), "follow-or-else bait"),
    (re.compile(r"\btag\s+(?:karo\s+)?\d+\s*(?:friends?|people|doston?|logon?)?\b", re.I),
     "tag-N-friends bait"),
    (re.compile(r"\b(?:share|comment|follow|tag)\s+(?:karo\s+)?warna\b", re.I),
     "do-it-or-else (warna) bait"),
    (re.compile(r"\bshare\s+(?:this\s+)?or\s+(?:else|bad\s+luck|you\s+will)\b", re.I),
     "share-or-else bait"),
]
# Promise shapes that are only honest if the link is delivered in the text.
_PROMISE_BAIT = [
    (re.compile(r"\b(?:comment|type|write|dm)\s+(?:the\s+word\s+|word\s+)?"
                r"[\"'“]?\w+[\"'”]?\s+(?:to|for|and|&)\s+"
                r"(?:get|receive|unlock|download|the\s+link|link|dm)", re.I),
     "comment-keyword promise with no delivered link in caption"),
    (re.compile(r"\bcomment\s+(?:the\s+word|word)\s+[\"'“]?\w+", re.I),
     "comment-the-word promise with no delivered link in caption"),
    (re.compile(r"\b(?:i'?ll|we'?ll|will)\s+(?:dm|send)\s+you\s+(?:the\s+)?"
                r"(?:link|guide|pdf|file|repo)", re.I),
     "DM-the-link promise with no delivered link in caption"),
    (re.compile(r"\bdm\s+(?:me\s+)?[\"'“]?\w+[\"'”]?\s+(?:to|for)\s+"
                r"(?:get|receive|unlock|download)", re.I),
     "DM-keyword promise with no delivered link in caption"),
]
# ALL-CAPS or quoted keyword right after comment/type (e.g. comment REPO,
# comment karo REPO, comment "GUIDE"). Genuine words are excluded above.
_KEYWORD_RE = re.compile(
    r"\b(?:comment|type|write)\s+(?:karo\s+|kar\s+|the\s+word\s+|word\s+)?"
    r"(?:[\"'“]([A-Za-z][A-Za-z0-9_-]{1,})[\"'”]|(?-i:([A-Z][A-Z0-9_-]{2,}))\b)",
    re.I)


def has_delivered_link(text):
    return bool(_LINK_RE.search(text or ""))


def find_fake_bait(text, delivered_link=None):
    """Return list of fake-bait reasons. Empty = allowed.

    Genuine comment questions and keyword CTAs whose link is delivered in
    the caption (or passed as delivered_link) are allowed.
    """
    text = text or ""
    reasons = [why for rx, why in _ALWAYS_BAIT if rx.search(text)]
    link_ok = has_delivered_link(text) or bool(delivered_link)
    if not link_ok:
        reasons += [why for rx, why in _PROMISE_BAIT if rx.search(text)]
        for m in _KEYWORD_RE.finditer(text):
            kw = (m.group(1) or m.group(2) or "")
            if kw.lower() not in _COMMENT_OK_WORDS:
                reasons.append(
                    f"comment keyword '{kw}' promised but no link delivered "
                    "in caption")
                break
    return reasons


def hashtag_count(text):
    return len(re.findall(r"#\w+", text or "", flags=re.UNICODE))


def now(): return datetime.now().astimezone().isoformat(timespec="seconds")
def load(p, default=None):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else default
def save(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
def run_dir(d, slot, root=None): return Path(root or FILES) / f"{d}-{slot}"
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def set_state(rd, state, note=""):
    st = load(rd / "state.json", {})
    st.update(state=state, updated_at=now())
    st.setdefault("history", []).append({"state": state, "at": now(), "note": note})
    save(rd / "state.json", st)
    return st


def style_for(account=None, lang=None):
    if account:
        return ACCOUNT_STYLES.get(account.lstrip("@").lower())
    if lang:
        return LANG_STYLES.get(lang.lower())
    return None


def cmd_init(a):
    rd = run_dir(a.date, a.slot, a.root); rd.mkdir(parents=True, exist_ok=True)
    if (rd / "state.json").exists() and not a.force:
        print(f"run exists, resuming: {rd}"); print(json.dumps(load(rd/'state.json'), indent=2)); return
    account = a.account.lstrip("@").lower() if a.account else None
    style = style_for(account, a.lang)
    save(rd / "state.json", {"date": a.date, "slot": a.slot,
        "account": account, "styles": dict(ACCOUNT_STYLES),
        "style": style or "papercut-explainer (EN) / paper-reel (HI)",
        "category": "AI/tech",
        "language": {"en": "English", "hi": "Hinglish"}.get(
            (a.lang or ACCOUNT_LANG.get(account, "")).lower(),
            "English (EN) + Hinglish (HI)"),
        "publish_target": "07:00" if a.slot == "morning" else "19:00",
        "state": "research", "created_at": now(),
        "history": [{"state": "research", "at": now(), "note": "init"}]})
    (rd / "research.md").write_text(
        "# Trend research\nSources: Instagram trends, X trends, primary-source verification.\n"
        "Candidates go in topics.json: title, angle, trend, fit, visual, confidence, evergreen (0-5 each), sources[].\n")
    save(rd / "topics.json", [])
    (rd / "script.md").write_text(
        "# Script (24-50s, hook in first 2s; EN papercut-explainer / HI paper-reel, both slots)\n")
    save(rd / "storyboard.json", {"account": account or "", "style": style or "",
        "title": "", "hook": "", "payoff": "", "cta_question": "", "scenes": []})
    (rd / "caption.txt").write_text("")
    print(f"run ready: {rd} styles=EN papercut-explainer / HI paper-reel "
          f"publish_target={'07:00' if a.slot=='morning' else '19:00'} IST")


def tokens(s): return set(re.findall(r"[a-z0-9]+", s.lower())) - {
    "ai", "the", "a", "in", "mein", "ka", "ki", "ke", "hai", "kya", "aur"}
def cmd_score(a):
    topics = load(a.input, [])
    recent = []
    if LOG.exists():
        cutoff = date.today() - timedelta(days=30)
        for line in LOG.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                if date.fromisoformat(e["date"]) >= cutoff: recent.append(e)
    w = {"trend": .30, "fit": .25, "visual": .20, "confidence": .15, "evergreen": .10}
    scored = []
    for t in topics:
        score = sum(float(t.get(k, 0)) * v for k, v in w.items())
        dup = None
        for e in recent:
            tt, et = tokens(t["title"]), tokens(e["title"])
            if tt and et and len(tt & et) / max(len(tt), len(et)) > 0.6: dup = e["title"]
        scored.append({**t, "score": round(score, 2), "duplicate_of": dup})
    scored.sort(key=lambda x: (x["duplicate_of"] is not None, -x["score"]))
    for s in scored:
        print(f"{s['score']:.2f}  {s['title']}" + (f"  [DUPLICATE of {s['duplicate_of']}]" if s["duplicate_of"] else ""))
    pick = next((s for s in scored if not s["duplicate_of"]), None)
    print("PICK:", pick["title"] if pick else "none — research more topics")


# --- Storyboard validation (both schemas, never crashes) -------------------
def _parse_time(v):
    """Seconds from a number, '3', '3s', '0:03', '1:02.5' or None."""
    if isinstance(v, (int, float)):
        return float(v)
    if not isinstance(v, str):
        return None
    s = v.strip().lower().removesuffix("s").strip()
    if not s:
        return None
    if ":" in s:
        parts = s.split(":")
        try:
            total = 0.0
            for p in parts:
                total = total * 60 + float(p)
            return total
        except ValueError:
            return None
    try:
        return float(s)
    except ValueError:
        return None


def scene_times(scene):
    """(start, end) from legacy start/end or current t:'0-3s'; (None,None) if bad."""
    if not isinstance(scene, dict):
        return None, None
    start, end = _parse_time(scene.get("start")), _parse_time(scene.get("end"))
    if start is not None and end is not None:
        return start, end
    t = scene.get("t") or scene.get("time") or scene.get("range")
    if isinstance(t, str):
        m = re.split(r"\s*(?:-|–|—|to)\s*", t.strip())
        if len(m) == 2:
            return _parse_time(m[0]), _parse_time(m[1])
        single = _parse_time(t)
        return single, None
    if isinstance(t, (list, tuple)) and len(t) == 2:
        return _parse_time(t[0]), _parse_time(t[1])
    return start, end


def cmd_validate(a):
    errs, warns = [], []
    try:
        sb = load(a.storyboard)
    except Exception as e:  # invalid JSON etc: FAIL with message, no traceback
        print(f"ERROR: cannot read storyboard: {e}")
        print("STORYBOARD: FAIL (unreadable)")
        sys.exit(1)
    if not isinstance(sb, dict):
        print("ERROR: storyboard file missing or not a JSON object")
        print("STORYBOARD: FAIL (missing)")
        sys.exit(1)
    scenes = sb.get("scenes") or []
    if not isinstance(scenes, list) or not scenes:
        errs.append("no scenes in storyboard")
        scenes = scenes if isinstance(scenes, list) else []
    schema = ("t-range" if scenes and isinstance(scenes[0], dict)
              and "t" in scenes[0] else "start/end")
    # Account/style mapping (both slots): mismatch or banned style = ERROR.
    account = str(sb.get("account", "")).lstrip("@").lower()
    style = str(sb.get("style", "")).lower()
    if style in BANNED_STYLES or "opus" in style or "kinetic" in style:
        errs.append(f"style '{style}' is banned on these accounts "
                    "(EN papercut-explainer / HI paper-reel)")
    elif account and style and ACCOUNT_STYLES.get(account) not in (None, style):
        errs.append(f"style '{style}' does not match account @{account} "
                    f"(locked: {ACCOUNT_STYLES[account]})")
    # Hook/payoff/CTA: top-level (legacy) or derived from scenes (current).
    first = scenes[0] if scenes and isinstance(scenes[0], dict) else {}
    last = scenes[-1] if scenes and isinstance(scenes[-1], dict) else {}
    if not sb.get("hook") and not first.get("on_screen"):
        errs.append("hook missing (no top-level hook, no first-scene on_screen)")
    if not sb.get("payoff") and not last.get("on_screen"):
        errs.append("payoff missing (no top-level payoff, no last-scene on_screen)")
    if "?" not in str(sb.get("cta_question", "")):
        last_text = " ".join(str(last.get(k, "")) for k in
                             ("on_screen", "visual", "voice", "id")).lower()
        if any(w in last_text for w in ("comment", "cta", "?")):
            warns.append("cta_question missing/not a question; comment CTA "
                         "derived from last scene")
        else:
            warns.append("cta_question should be a real question")
    if 0 < len(scenes) < 8:
        warns.append(f"only {len(scenes)} scenes; aim 8-12 beats")
    total, prev_end = 0.0, None
    no_asset, no_voice = [], []
    for i, s in enumerate(scenes):
        if not isinstance(s, dict):
            errs.append(f"scene {i+1} is not an object")
            continue
        start, end = scene_times(s)
        if start is None or end is None:
            errs.append(f"scene {i+1} has no usable timing "
                        f"(start/end or t:'0-3s'); got t={s.get('t')!r} "
                        f"start={s.get('start')!r} end={s.get('end')!r}")
            continue
        dur = end - start
        total = max(total, end)
        if dur <= 0:
            errs.append(f"scene {i+1} end <= start ({start}-{end}s)")
        if i == 0 and start != 0:
            errs.append("first scene must start at 0")
        if i == 0 and dur > 3.5:
            errs.append(f"hook scene {dur:.1f}s >3.5s; hook must land in 2s")
        elif i == 0 and dur > 3:
            warns.append(f"hook scene {dur:.1f}s; aim <=3s (payoff in first 2s)")
        if prev_end is not None and abs(start - prev_end) > 0.51:
            warns.append(f"scene {i+1} starts {start:.1f}s but previous ends "
                         f"{prev_end:.1f}s (gap/overlap)")
        prev_end = end
        if dur > 5:
            warns.append(f"scene {i+1} is {dur:.1f}s; visual change every 2-3s")
        if len(str(s.get("on_screen", "")).split()) > 5:
            errs.append(f"scene {i+1} on-screen text >5 words")
        if not s.get("visual"):
            errs.append(f"scene {i+1} has no visual")
        if not s.get("asset"):
            no_asset.append(i + 1)
        if not (s.get("voice") or s.get("say") or s.get("line")):
            no_voice.append(i + 1)
    if no_asset:
        warns.append(f"scenes {no_asset} have no named asset (asset-density rule)")
    if no_voice:
        warns.append(f"scenes {no_voice} have no per-scene voice line"
                     + (" (top-level voice only)" if sb.get("voice") else ""))
    if scenes and not 24 <= total <= 50:
        errs.append(f"total {total:.0f}s outside 24-50s")
    for w_ in warns: print("WARN:", w_)
    for e in errs: print("ERROR:", e)
    print("STORYBOARD:", "FAIL" if errs else "PASS",
          f"({len(scenes)} scenes, {total:.0f}s, schema={schema}"
          + (f", {len(warns)} warn" if warns and not errs else "") + ")")
    sys.exit(1 if errs else 0)


# --- QA v2 ------------------------------------------------------------------
def _probe(path):
    out = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
                          "-show_streams", "-show_format", str(path)],
                         capture_output=True, text=True, timeout=60)
    return json.loads(out.stdout)


def _ffmpeg(args, timeout=240):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin"] + args,
                          capture_output=True, text=True, timeout=timeout)


# --- Measured motion gate (wave 7A, WARN-only) -------------------------------
MOTION_SAMPLE_FPS = 10
MOTION_W, MOTION_H = 108, 192
MOTION_PIXEL_DIFF = 16        # per-pixel |diff| must exceed this (of 255)
MOTION_CHANGED_FRAC = 0.01    # >=1.0% of pixels changed => motion interval
MOTION_RAW_DIFF = 4           # low threshold, reported only (grain/drift)
MOTION_WARN_PCT = 50.0        # WARN below this motion-frame %
# 2026-12-17 nightly: 1% gate saturated at 100% on both reels (grain/parallax),
# so also report strong motion (>=5% pixels changed; today 72.5%/75.1%).
# WARN-only below 40% until a week of data; never blocks publish.
STRONG_CHANGED_FRAC = 0.05
STRONG_WARN_PCT = 40.0
FLAT_WARN_S = 1.5             # WARN above this longest-flat length


def measure_motion(path):
    """Thresholded frame-diff motion on the rendered file (sampled, light).

    Returns dict: motion_pct, raw_motion_pct, median_changed_pct,
    longest_flat_s, flat_start_s, flat_end_s, intervals, sample_fps.
    Raises on decode failure / too few frames; caller treats that as WARN.
    """
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-vf",
         f"fps={MOTION_SAMPLE_FPS},scale={MOTION_W}:{MOTION_H},format=gray",
         "-an", "-f", "rawvideo", "-"],
        capture_output=True, timeout=240)
    if r.returncode != 0:
        raise ValueError(f"ffmpeg exit {r.returncode}: "
                         f"{r.stderr.decode(errors='replace')[-300:]}")
    frame_size = MOTION_W * MOTION_H
    n_frames = len(r.stdout) // frame_size
    if n_frames < 2:
        raise ValueError(f"only {n_frames} sampled frame(s) decoded")
    try:
        from PIL import Image, ImageChops
    except ImportError:
        Image = ImageChops = None
    changed, raw_changed = [], []  # per-interval changed-pixel fractions
    prev_img = prev_bytes = None
    for i in range(n_frames):
        chunk = r.stdout[i * frame_size:(i + 1) * frame_size]
        if Image is not None:
            img = Image.frombytes("L", (MOTION_W, MOTION_H), chunk)
            if prev_img is not None:
                hist = ImageChops.difference(img, prev_img).histogram()
                changed.append(sum(hist[MOTION_PIXEL_DIFF + 1:]) / frame_size)
                raw_changed.append(
                    sum(hist[MOTION_RAW_DIFF + 1:]) / frame_size)
            prev_img = img
        else:  # pure-Python fallback; same thresholds, just slower
            if prev_bytes is not None:
                n_diff = n_raw = 0
                for cur_px, prev_px in zip(chunk, prev_bytes):
                    d = cur_px - prev_px
                    if d > MOTION_PIXEL_DIFF or d < -MOTION_PIXEL_DIFF:
                        n_diff += 1
                    if d > MOTION_RAW_DIFF or d < -MOTION_RAW_DIFF:
                        n_raw += 1
                changed.append(n_diff / frame_size)
                raw_changed.append(n_raw / frame_size)
            prev_bytes = chunk
    motion = [c >= MOTION_CHANGED_FRAC for c in changed]
    best = cur = 0
    best_end = -1  # index of last interval in the longest flat run
    for i, is_motion in enumerate(motion):
        cur = 0 if is_motion else cur + 1
        if cur > best:
            best, best_end = cur, i
    ordered = sorted(changed)
    mid = len(ordered) // 2
    median = (ordered[mid] if len(ordered) % 2
              else (ordered[mid - 1] + ordered[mid]) / 2)
    return {
        "motion_pct": 100.0 * sum(motion) / len(motion),
        "raw_motion_pct": 100.0 * sum(
            c >= 0.001 for c in raw_changed) / len(raw_changed),
        "median_changed_pct": 100.0 * median,
        "strong_motion_pct": 100.0 * sum(
            c >= STRONG_CHANGED_FRAC for c in changed) / len(changed),
        "longest_flat_s": best / MOTION_SAMPLE_FPS,
        "flat_start_s": (best_end - best + 1) / MOTION_SAMPLE_FPS
                        if best else None,
        "flat_end_s": (best_end + 1) / MOTION_SAMPLE_FPS if best else None,
        "intervals": len(motion),
        "sample_fps": MOTION_SAMPLE_FPS,
    }


def cmd_qa(a):
    v = Path(a.video)
    checks = []  # (status PASS|WARN|FAIL, name, detail)
    def add(status, name, detail=""):
        checks.append((status, name, detail))
    if not v.exists():
        print(f"FAIL video_exists {v} not found")
        print("QA: FAIL")
        sys.exit(1)
    try:
        info = _probe(v)
        vs = next(s for s in info["streams"] if s["codec_type"] == "video")
        aus = [s for s in info["streams"] if s["codec_type"] == "audio"]
        dur = float(info["format"]["duration"])
    except Exception as e:
        print(f"FAIL probe_ok cannot probe {v.name}: {e}")
        print("QA: FAIL")
        sys.exit(1)
    size_mb = v.stat().st_size / 1e6
    if not a.json:
        print(f"{v.name}: {vs['width']}x{vs['height']} {dur:.1f}s {size_mb:.1f}MB "
              f"audio={bool(aus)}")

    add("PASS" if (vs["width"], vs["height"]) == (1080, 1920) else "FAIL",
        "vertical_1080x1920", f"{vs['width']}x{vs['height']}")
    add("PASS" if vs.get("codec_name") == "h264" else "FAIL",
        "codec_h264", str(vs.get("codec_name")))
    try:
        num, den = (vs.get("avg_frame_rate") or "0/1").split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except Exception:
        fps = 0.0
    add("PASS" if 29.9 <= fps <= 30.1 else "WARN", "fps_30", f"{fps:.2f}fps")
    add("PASS" if 24 <= dur <= 50 else "FAIL", "duration_24_50s", f"{dur:.1f}s")
    add("FAIL" if size_mb > 100 else "WARN" if size_mb > 60 else "PASS",
        "size_mb", f"{size_mb:.1f}MB (warn >60, fail >100)")
    vbr = vs.get("bit_rate")
    if vbr:
        add("PASS" if int(vbr) >= 2_500_000 else "WARN", "video_bitrate",
            f"{int(vbr)/1e6:.2f}Mb/s (warn <2.5)")
    add("PASS" if aus else "FAIL", "has_audio",
        f"{len(aus)} audio stream(s)")
    if aus:
        sr = int(aus[0].get("sample_rate") or 0)
        add("PASS" if sr == 48000 else "WARN", "audio_sample_rate_48k",
            f"{sr}Hz")
        adur = aus[0].get("duration")
        if adur:
            delta = abs(float(adur) - float(vs.get("duration") or dur))
            add("FAIL" if delta > 0.5 else "WARN" if delta > 0.25 else "PASS",
                "audio_video_duration_match", f"delta {delta:.2f}s")

    # Style/account mapping: explicit flags win; filename tokens as a guard.
    account = a.account.lstrip("@").lower() if a.account else None
    style = a.style.lower() if a.style else None
    fname = v.name.lower()
    if "opus" in fname or "kinetic" in fname or (style and
            (style in BANNED_STYLES or "opus" in style or "kinetic" in style)):
        add("FAIL", "style_mapping", "opus-kinetic is banned on these accounts "
            "(EN papercut-explainer / HI paper-reel, both slots)")
    elif account and style:
        want = ACCOUNT_STYLES.get(account)
        add("PASS" if want == style else "FAIL", "style_mapping",
            f"@{account} -> {style}" + ("" if want == style else f", locked {want}"))
    elif account:
        add("PASS" if account in ACCOUNT_STYLES else "WARN", "style_mapping",
            f"@{account} locked style {ACCOUNT_STYLES.get(account, 'unknown account')}")
    elif "papercut" in fname or "paperreel" in fname or "paper-reel" in fname:
        inferred = "papercut-explainer" if "papercut" in fname else "paper-reel"
        add("PASS", "style_mapping", f"filename implies {inferred}")

    # Frame 0 non-blank: mean/std of a small grayscale grab.
    try:
        r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(v),
                            "-frames:v", "1", "-vf", "scale=54:96,format=gray",
                            "-f", "rawvideo", "-"],
                           capture_output=True, timeout=60)
        px = r.stdout
        if len(px) < 100:
            raise ValueError("no frame decoded")
        mean = sum(px) / len(px)
        std = math.sqrt(sum((p - mean) ** 2 for p in px) / len(px))
        ok = std >= 10 and 16 < mean < 240
        add("PASS" if ok else "FAIL", "frame0_nonblank",
            f"mean {mean:.1f} std {std:.1f} (need std>=10, 16<mean<240)")
    except Exception as e:
        add("FAIL", "frame0_nonblank", f"frame-0 extract failed: {e}")

    # Black + freeze in one scaled video pass.
    try:
        r = _ffmpeg(["-i", str(v), "-vf",
                     "scale=270:480,blackdetect=d=0.3:pix_th=0.10,"
                     "freezedetect=n=-60dB:d=1.5", "-an", "-f", "null", "-"])
        blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+) "
                            r"black_duration:([\d.]+)", r.stderr)
        add("FAIL" if blacks else "PASS", "black_segments",
            "; ".join(f"{s}-{e}s" for s, e, _ in blacks) or "none >=0.3s")
        freezes = [float(x) for x in
                   re.findall(r"freeze_duration:\s*([\d.]+)", r.stderr)]
        # A freeze running to EOF logs freeze_start with no duration/end.
        starts = [float(x) for x in
                  re.findall(r"freeze_start:\s*([\d.]+)", r.stderr)]
        if len(starts) > len(freezes):
            freezes += [max(0.0, dur - st) for st in starts[len(freezes):]]
        add("FAIL" if freezes else "PASS", "freeze_segments",
            f"longest {max(freezes):.1f}s" if freezes else "none >=1.5s")
    except Exception as e:
        add("FAIL", "black_freeze_detection", f"ffmpeg failed: {e}")

    # Measured motion gate (wave 7A): WARN-only, never blocks publish yet.
    motion_info = None
    try:
        motion_info = measure_motion(v)
        add("WARN" if motion_info["motion_pct"] < MOTION_WARN_PCT else "PASS",
            "motion_frames",
            f"{motion_info['motion_pct']:.1f}% motion frames "
            f"(WARN <{MOTION_WARN_PCT:.0f}%, WARN-only; sampled "
            f"{MOTION_SAMPLE_FPS}fps {MOTION_W}x{MOTION_H} gray, pixel "
            f"diff>{MOTION_PIXEL_DIFF}, >={MOTION_CHANGED_FRAC * 100:.1f}% "
            f"pixels changed; raw diff>{MOTION_RAW_DIFF} motion "
            f"{motion_info['raw_motion_pct']:.1f}%, median changed "
            f"{motion_info['median_changed_pct']:.2f}%, "
            f"{motion_info['intervals']} intervals; strong motion "
            f"(>={STRONG_CHANGED_FRAC * 100:.0f}% pixels) "
            f"{motion_info['strong_motion_pct']:.1f}%)")
        add("WARN" if motion_info["strong_motion_pct"] < STRONG_WARN_PCT
            else "PASS", "strong_motion_frames",
            f"{motion_info['strong_motion_pct']:.1f}% strong-motion frames "
            f"(WARN <{STRONG_WARN_PCT:.0f}%, WARN-only; 1% gate saturates "
            f"on paper grain/parallax, strong tier discriminates)")
        flat_detail = f"{motion_info['longest_flat_s']:.1f}s longest flat " \
                      f"(WARN >{FLAT_WARN_S:.1f}s, WARN-only"
        if motion_info["flat_start_s"] is not None:
            flat_detail += (f"; approx {motion_info['flat_start_s']:.1f}-"
                            f"{motion_info['flat_end_s']:.1f}s")
        add("WARN" if motion_info["longest_flat_s"] > FLAT_WARN_S else "PASS",
            "longest_flat_segment", flat_detail + ")")
    except Exception as e:
        add("WARN", "motion_frames",
            f"motion measurement failed (WARN-only, not blocking): {e}")

    # Silence + loudness in one audio pass.
    if aus:
        try:
            r = _ffmpeg(["-i", str(v), "-vn", "-af",
                         "silencedetect=noise=-45dB:d=0.6,"
                         "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
                         "-f", "null", "-"])
            silences = [float(x) for x in
                        re.findall(r"silence_duration:\s*([\d.]+)", r.stderr)]
            s_starts = [float(x) for x in
                        re.findall(r"silence_start:\s*([\d.]+)", r.stderr)]
            if len(s_starts) > len(silences):
                silences += [max(0.0, dur - st)
                             for st in s_starts[len(silences):]]
            longest = max(silences) if silences else 0.0
            add("FAIL" if longest > 1.0 else "WARN" if longest > 0.6 else "PASS",
                "silence_segments",
                f"longest {longest:.2f}s @-45dB (warn >0.6, fail >1.0)"
                if silences else "none >=0.6s @-45dB")
            m = re.search(r"\{\s*\"input_i\".*?\}", r.stderr, re.S)
            if not m:
                raise ValueError("loudnorm JSON not found in ffmpeg output")
            loud = json.loads(m.group(0))
            lufs, tp, lra = (float(loud["input_i"]), float(loud["input_tp"]),
                             float(loud["input_lra"]))
            add("PASS" if -15 <= lufs <= -13 else
                "WARN" if -16 <= lufs <= -12 else "FAIL",
                "loudness_lufs", f"{lufs:.2f} LUFS (target -14, pass +/-1, warn +/-2)")
            add("PASS" if tp <= -1.0 else "WARN" if tp <= -0.8 else "FAIL",
                "true_peak_dbtp", f"{tp:.2f} dBTP (pass <=-1.0, warn <=-0.8)")
            add("PASS" if 1 <= lra <= 8 else "WARN", "loudness_range",
                f"LRA {lra:.1f} (warn outside 1-8)")
        except Exception as e:
            add("FAIL", "loudness_silence_detection", f"ffmpeg failed: {e}")

    # Cover exists + dimensions (+ size sanity).
    cover_hash = None
    if not a.cover:
        add("FAIL", "cover_exists", "no --cover supplied")
    elif not Path(a.cover).exists():
        add("FAIL", "cover_exists", f"{a.cover} not found")
    else:
        cp = Path(a.cover)
        cover_hash = sha256_file(cp)
        try:
            cinfo = _probe(cp)
            cs = next(s for s in cinfo["streams"] if s["codec_type"] == "video")
            add("PASS" if (cs["width"], cs["height"]) == (1080, 1920) else "FAIL",
                "cover_dimensions_1080x1920", f"{cs['width']}x{cs['height']}")
        except Exception as e:
            add("FAIL", "cover_dimensions_1080x1920", f"cannot probe cover: {e}")
        ckb = cp.stat().st_size / 1024
        add("PASS" if 30 <= ckb <= 2048 else "WARN", "cover_size",
            f"{ckb:.0f}KB (warn outside 30KB-2MB)")

    # Duplicate hash: topic-log hash fields (recorded by log-topic --video)
    # plus exact-content match against sibling run files of the same size
    # (size pre-filter keeps this cheap; only same-size files are hashed).
    video_hash = sha256_file(v)
    dup_reasons, log_hash_rows = [], 0
    log_path = Path(a.topic_log) if a.topic_log else LOG
    if log_path.exists():
        for line in log_path.read_text().splitlines():
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            hashes = {str(val) for key, val in row.items()
                      if "sha256" in key or key.endswith("_hash")}
            if hashes:
                log_hash_rows += 1
            if video_hash in hashes or (cover_hash and cover_hash in hashes):
                dup_reasons.append(f"hash matches topic_log row "
                                   f"{row.get('date')} {row.get('title', '')!r}")
    scanned = 0
    if not a.no_duplicate_scan and FILES.exists():
        for pattern, target, thash in (("*/*.mp4", v, video_hash),
                                       ("*/*.mov", v, video_hash)):
            for other in FILES.glob(pattern):
                try:
                    if other.resolve() == target.resolve() or \
                            other.stat().st_size != target.stat().st_size:
                        continue
                except OSError:
                    continue
                scanned += 1
                if sha256_file(other) == thash:
                    dup_reasons.append(f"identical video already in {other}")
    add("FAIL" if dup_reasons else "PASS", "duplicate_hash",
        "; ".join(dup_reasons) if dup_reasons else
        f"sha256 {video_hash[:12]}... no match (topic_log hash rows: "
        f"{log_hash_rows}, same-size sibling videos hashed: {scanned})")

    # Caption checks (hashtags WARN >5; fake bait FAIL).
    if a.caption:
        cap_path = Path(a.caption)
        if not cap_path.exists():
            add("FAIL", "caption_exists", f"{a.caption} not found")
        else:
            cap = cap_path.read_text()
            ntags = hashtag_count(cap)
            add("WARN" if ntags > 5 or ntags < 3 else "PASS", "caption_hashtags",
                f"{ntags} hashtags (locked 3-5; >5 is WARN, not FAIL)")
            bait = find_fake_bait(cap)
            add("FAIL" if bait else "PASS", "caption_fake_bait",
                "; ".join(bait) if bait else
                "no fake promise (genuine comment CTA / delivered link allowed)")
            add("PASS" if len(cap) <= 2200 else "FAIL", "caption_length",
                f"{len(cap)} chars")
    else:
        add("WARN", "caption_not_checked",
            "pass --caption to check hashtags/fake bait")

    if a.contact_sheet:
        Path(a.contact_sheet).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-nostdin", "-i", str(v),
                        "-vf", f"fps=9/{dur:.2f},scale=270:480,tile=3x3",
                        "-frames:v", "1", a.contact_sheet], check=True)
        if not a.json:
            print("contact sheet:", a.contact_sheet)

    fails = [c for c in checks if c[0] == "FAIL"]
    warns = [c for c in checks if c[0] == "WARN"]
    if a.json:
        print(json.dumps({"video": str(v), "duration_s": dur,
                          "sha256": video_hash, "motion": motion_info,
                          "checks": [{"status": s, "name": n, "detail": d}
                                     for s, n, d in checks],
                          "result": "FAIL" if fails else
                          "PASS_WARN" if warns else "PASS"}, indent=2))
    else:
        for status, name, detail in checks:
            print(f"{status} {name}" + (f" — {detail}" if detail else ""))
    if not a.json:
        print("QA:", "FAIL" if fails else
              f"PASS (WARN only: {len(warns)})" if warns else "PASS")
    sys.exit(1 if fails else 0)


def cmd_caption(a):
    tags = [t if t.startswith("#") else "#" + t for t in a.tags.split(",") if t.strip()]
    if not tags:
        print("ERROR: use 3-5 hashtags", file=sys.stderr); sys.exit(1)
    if len(tags) > 5:
        print(f"WARN: {len(tags)} hashtags; locked rule is 3-5", file=sys.stderr)
    elif len(tags) < 3:
        print(f"WARN: {len(tags)} hashtags; locked rule is 3-5", file=sys.stderr)
    cap = f"{a.hook}\n{a.takeaway}"
    if a.link:
        cap += f"\n{a.link}"
    cap += f"\n{' '.join(tags)}"
    bait = find_fake_bait(cap, delivered_link=a.link)
    if bait:
        print("ERROR: fake engagement bait in caption: " + "; ".join(bait),
              file=sys.stderr)
        sys.exit(1)
    if len(cap) > 2200:
        print("ERROR: caption >2200 chars", file=sys.stderr); sys.exit(1)
    if a.out: Path(a.out).write_text(cap + "\n")
    print(cap)


def cmd_publish(a):
    rd = Path(a.run); st = load(rd / "state.json", {})
    if st.get("state") == "published":
        print("REFUSED: already published", st.get("published_url", "")); sys.exit(1)
    video, cover, cap_file = rd / "video.mp4", rd / "cover.jpg", rd / "caption.txt"
    for f in (video, cover, cap_file):
        if not f.exists(): print("MISSING:", f); sys.exit(1)
    caption = cap_file.read_text().strip()
    bait = find_fake_bait(caption)
    if bait:
        print("REFUSED: fake engagement bait: " + "; ".join(bait)); sys.exit(1)
    if hashtag_count(caption) > 5:
        print(f"WARN: caption has {hashtag_count(caption)} hashtags (locked 3-5)")
    if not a.approved_by_user:
        set_state(rd, "awaiting_approval")
        print("AWAITING APPROVAL: show user exact video+caption+cover first."); return
    acc = json.loads(subprocess.run([IG_CLI, "accounts"], capture_output=True, text=True).stdout)
    accounts = acc.get("accounts", [])
    if not accounts:
        print("NOT UPLOADED: no Instagram account linked. Connect via Meta Accounts Center first.")
        set_state(rd, "approved_not_uploaded", "account not linked"); return
    if len(accounts) > 1 and not a.account_id:
        print("REFUSED: multiple accounts linked; pass --account-id for the chosen one."); sys.exit(1)
    account_id = a.account_id or accounts[0].get("user_fbid") or accounts[0].get("id")
    cmd = [IG_CLI, "post-feed", "--account-id", str(account_id), "--file", str(video),
           "--cover", str(cover), "--caption", caption]
    if a.dry_run: print("DRY RUN:", " ".join(cmd[:3]), "... --file", video, "--cover", cover); return
    set_state(rd, "publishing")
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-2000:]); print(r.stderr[-1000:], file=sys.stderr)
    if r.returncode == 0:
        st = set_state(rd, "published"); st["publish_result"] = r.stdout[-1000:]; save(rd / "state.json", st)
        print("PUBLISHED")
    else:
        set_state(rd, "publish_uncertain", "check Instagram before any retry")
        print("UNCERTAIN: do not retry; check the account first."); sys.exit(1)


def cmd_log(a):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    account = a.account.lstrip("@").lower() if a.account else None
    style = a.style or style_for(account) or \
        "papercut-explainer+paper-reel"
    row = {"date": a.date, "slot": a.slot, "title": a.title,
           "style": style, "url": a.url or ""}
    if account: row["account"] = account
    if a.pillar: row["pillar"] = a.pillar
    if a.repo: row["repos"] = [r.strip() for r in a.repo.split(",") if r.strip()]
    # Recording hashes makes qa-video's duplicate check bite on future runs.
    if a.video and Path(a.video).exists():
        row["video_sha256"] = sha256_file(a.video)
    if a.cover and Path(a.cover).exists():
        row["cover_sha256"] = sha256_file(a.cover)
    with LOG.open("a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("logged:", a.title)


def cmd_status(a):
    rows = sorted(FILES.glob("*-morning")) + sorted(FILES.glob("*-evening"))
    for rd in sorted(rows):
        st = load(rd / "state.json", {})
        print(rd.name, st.get("style", "?"), st.get("state", "?"))
    if not rows: print("no runs yet")


def main():
    p = argparse.ArgumentParser(description=__doc__); sub = p.add_subparsers(required=True)
    s = sub.add_parser("init-run"); s.add_argument("--slot", choices=SLOTS, required=True)
    s.add_argument("--date", default=str(date.today())); s.add_argument("--root")
    s.add_argument("--account", help="aionpaper.daily or kagazparai")
    s.add_argument("--lang", choices=["en", "hi"])
    s.add_argument("--force", action="store_true"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("score-topics"); s.add_argument("--input", required=True); s.set_defaults(fn=cmd_score)
    s = sub.add_parser("validate-storyboard"); s.add_argument("--storyboard", required=True); s.set_defaults(fn=cmd_validate)
    s = sub.add_parser("qa-video"); s.add_argument("--video", required=True)
    s.add_argument("--cover"); s.add_argument("--contact-sheet")
    s.add_argument("--caption", help="caption .txt to check hashtags/fake bait")
    s.add_argument("--account", help="aionpaper.daily or kagazparai")
    s.add_argument("--style", help="papercut-explainer or paper-reel")
    s.add_argument("--topic-log", help="topic log JSONL for duplicate-hash check")
    s.add_argument("--no-duplicate-scan", action="store_true",
                   help="skip sibling-run duplicate scan (topic log still checked)")
    s.add_argument("--json", action="store_true", help="print checks as JSON")
    s.set_defaults(fn=cmd_qa)
    s = sub.add_parser("caption"); s.add_argument("--hook", required=True)
    s.add_argument("--takeaway", required=True); s.add_argument("--tags", required=True)
    s.add_argument("--link", help="delivered link line (makes keyword CTA honest)")
    s.add_argument("--out"); s.set_defaults(fn=cmd_caption)
    s = sub.add_parser("publish"); s.add_argument("--run", required=True)
    s.add_argument("--approved-by-user", action="store_true"); s.add_argument("--account-id")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_publish)
    s = sub.add_parser("log-topic"); s.add_argument("--title", required=True)
    s.add_argument("--slot", choices=SLOTS, required=True); s.add_argument("--date", default=str(date.today()))
    s.add_argument("--url"); s.add_argument("--account")
    s.add_argument("--style"); s.add_argument("--pillar"); s.add_argument("--repo")
    s.add_argument("--video", help="record video sha256 for duplicate checks")
    s.add_argument("--cover", help="record cover sha256 for duplicate checks")
    s.set_defaults(fn=cmd_log)
    s = sub.add_parser("status"); s.set_defaults(fn=cmd_status)
    a = p.parse_args(); a.fn(a)

if __name__ == "__main__": main()
