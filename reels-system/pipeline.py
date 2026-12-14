#!/usr/bin/env python3
"""AI tech reels pipeline: research -> script (scored) -> storyboard ->
voice -> render -> QA -> self-recheck -> auto-publish (both accounts).
State lives in each run folder's state.json so a restarted run resumes
instead of repeating work (incl. never double-posting).
Locked mapping: English @aionpaper.daily = papercut-explainer;
Hinglish @kagazparai = paper-reel. Opus kinetic is banned on these accounts.
"""
import argparse, json, re, subprocess, sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path.home() / "workspace/goals/ai-tech-instagram-reels-channel"
FILES = ROOT / "files"
LOG = ROOT / "hidden_files/topic_log.jsonl"
IG_CLI = "/opt/hatch/bin/instagram-cli"
ACCOUNTS = {
    "en": {"handle": "aionpaper.daily", "style": "papercut-explainer",
           "video": "video_en_papercut.mp4", "cover": "cover_en.jpg",
           "caption": "caption_en.txt"},
    "hi": {"handle": "kagazparai", "style": "paper-reel",
           "video": "video_hi_paperreel.mp4", "cover": "cover_hi.jpg",
           "caption": "caption_hi.txt"},
}
SLOTS = {"morning": "07:00", "evening": "19:00"}
BAIT = ["comment karo", "comment kar", "tag karo", "share karo warna",
        "comment the word", "comment x", "follow karo warna"]

def now(): return datetime.now().astimezone().isoformat(timespec="seconds")
def load(p, default=None):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else default
def save(p, data):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
def run_dir(d, slot, root=None): return Path(root or FILES) / f"{d}-{slot}"

def set_state(rd, state, note=""):
    st = load(rd / "state.json", {})
    st.update(state=state, updated_at=now())
    st.setdefault("history", []).append({"state": state, "at": now(), "note": note})
    save(rd / "state.json", st)
    return st

def cmd_init(a):
    rd = run_dir(a.date, a.slot, a.root); rd.mkdir(parents=True, exist_ok=True)
    if (rd / "state.json").exists() and not a.force:
        print(f"run exists, resuming: {rd}"); print(json.dumps(load(rd/'state.json'), indent=2)); return
    save(rd / "state.json", {"date": a.date, "slot": a.slot,
        "styles": {k: v["style"] for k, v in ACCOUNTS.items()},
        "accounts": {k: v["handle"] for k, v in ACCOUNTS.items()},
        "category": "AI/tech", "languages": ["en", "hi"],
        "publish_target": SLOTS[a.slot], "state": "research",
        "created_at": now(), "history": [{"state": "research", "at": now(), "note": "init"}]})
    (rd / "research.md").write_text(
        "# Trend research\nSources: Instagram trends, X trends, primary-source verification.\n"
        "Candidates go in topics.json: title, angle, trend, fit, visual, confidence, evergreen (0-5 each), sources[].\n")
    save(rd / "topics.json", [])
    (rd / "script.md").write_text("# Scripts EN + Hinglish (35-45s each, payoff hook in first 2s, pattern interrupt ~3s)\n# Score both with SCRIPT_SCORING.md before voice: >=80 proceed, 65-79 revise, <65 rewrite. Record in script_score.md\n")
    save(rd / "storyboard.json", {"title": "", "hook": "", "payoff": "",
        "cta_question": "", "scenes": []})
    for lang in ACCOUNTS: (rd / ACCOUNTS[lang]["caption"]).write_text("")
    print(f"run ready: {rd} EN=papercut-explainer HI=paper-reel "
          f"publish_target={SLOTS[a.slot]} IST")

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

def cmd_validate(a):
    sb = load(a.storyboard); errs, warns = [], []
    scenes = sb.get("scenes", [])
    if not sb.get("hook"): errs.append("hook missing")
    if not sb.get("payoff"): errs.append("payoff missing")
    if "?" not in sb.get("cta_question", ""): warns.append("cta_question should be a real question")
    if len(scenes) < 8: warns.append(f"only {len(scenes)} scenes; aim 10-16 beats")
    total = 0
    for i, s in enumerate(scenes):
        dur = float(s["end"]) - float(s["start"]); total = max(total, float(s["end"]))
        if i == 0 and float(s["start"]) != 0: errs.append("first scene must start at 0")
        if i == 0 and dur > 3: errs.append("hook scene >3s; hook must land in 2s")
        if dur > 5: warns.append(f"scene {i+1} is {dur:.1f}s; visual change every 2-3s")
        if len(str(s.get("on_screen", "")).split()) > 5:
            errs.append(f"scene {i+1} on-screen text >5 words")
        if not s.get("visual"): errs.append(f"scene {i+1} has no visual")
        if not s.get("voice"): errs.append(f"scene {i+1} has no voice line")
        if not s.get("asset"): errs.append(f"scene {i+1} has no named visual asset (asset-density rule)")
        if i == 1 and not s.get("pattern_interrupt"):
            warns.append("scene 2 should be marked pattern_interrupt (~3s)")
    if not 30 <= total <= 50: errs.append(f"total {total:.0f}s outside 30-50s")
    for w_ in warns: print("WARN:", w_)
    for e in errs: print("ERROR:", e)
    print("STORYBOARD:", "FAIL" if errs else "PASS", f"({len(scenes)} scenes, {total:.0f}s)")
    sys.exit(1 if errs else 0)

def cmd_qa(a):
    v = Path(a.video)
    out = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_streams", "-show_format", str(v)], capture_output=True, text=True)
    info = json.loads(out.stdout)
    vs = next(s for s in info["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    dur = float(info["format"]["duration"]); size_mb = v.stat().st_size / 1e6
    checks = {
        "vertical_1080x1920": (vs["width"], vs["height"]) == (1080, 1920),
        "duration_20_60s": 20 <= dur <= 60, "has_audio": has_audio,
        "under_100mb": size_mb <= 100, "cover_exists": Path(a.cover).exists() if a.cover else False}
    print(f"{v.name}: {vs['width']}x{vs['height']} {dur:.1f}s {size_mb:.1f}MB audio={has_audio}")
    for k, ok in checks.items(): print(("PASS " if ok else "FAIL ") + k)
    if a.contact_sheet:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-vf",
            f"fps=9/{dur:.2f},scale=270:480,tile=3x3", "-frames:v", "1", a.contact_sheet], check=True)
        print("contact sheet:", a.contact_sheet)
    print("QA:", "PASS" if all(checks.values()) else "FAIL")
    sys.exit(0 if all(checks.values()) else 1)

def cmd_caption(a):
    tags = [t if t.startswith("#") else "#" + t for t in a.tags.split(",") if t.strip()]
    if not 3 <= len(tags) <= 5: print("ERROR: use 3-5 hashtags"); sys.exit(1)
    cap = f"{a.hook}\n{a.takeaway}\n{' '.join(tags)}"
    low = cap.lower()
    if any(b in low for b in BAIT): print("ERROR: engagement bait in caption"); sys.exit(1)
    if len(cap) > 2200: print("ERROR: caption >2200 chars"); sys.exit(1)
    if a.out: Path(a.out).write_text(cap + "\n")
    print(cap)

def cmd_publish(a):
    """Self-recheck auto-publish BOTH accounts (user instruction 2026-12-14:
    "Tum khud recheck karke approve kar diya karo"). No user-approval gate.
    Caller must have run the strict self-recheck checklist (LOCKED_RULES.md)
    and pass --self-recheck-passed; this command re-verifies files, bait,
    duplicate state and account mapping before posting."""
    rd = Path(a.run); st = load(rd / "state.json", {})
    if st.get("state") == "published":
        print("REFUSED: already published", st.get("published_urls", "")); sys.exit(1)
    if not a.self_recheck_passed:
        print("REFUSED: run the self-recheck checklist first, then pass "
              "--self-recheck-passed. Failing/uncertain content is HELD, "
              "never published."); sys.exit(1)
    langs = ["en", "hi"] if a.lang == "both" else [a.lang]
    jobs = []
    for lang in langs:
        acc = ACCOUNTS[lang]
        video, cover, cap_file = rd / acc["video"], rd / acc["cover"], rd / acc["caption"]
        for f in (video, cover, cap_file):
            if not f.exists(): print("MISSING:", f); sys.exit(1)
        caption = cap_file.read_text().strip()
        if not caption: print("MISSING caption text:", cap_file); sys.exit(1)
        if any(b in caption.lower() for b in BAIT):
            print("REFUSED: engagement bait in", cap_file); sys.exit(1)
        jobs.append((lang, acc, video, cover, caption))
    acc_json = json.loads(subprocess.run([IG_CLI, "accounts"],
                          capture_output=True, text=True).stdout)
    accounts = acc_json.get("accounts", [])
    if not accounts:
        print("NOT UPLOADED: no Instagram account linked. Connect via Meta Accounts Center first.")
        set_state(rd, "self_recheck_passed_not_uploaded", "account not linked"); return
    def find_id(lang, handle, explicit):
        if explicit: return explicit
        for ac in accounts:
            name = str(ac.get("username") or ac.get("handle") or "").lstrip("@")
            if name == handle:
                return ac.get("user_fbid") or ac.get("id")
        return None
    explicit = {"en": a.account_id_en, "hi": a.account_id_hi}
    results = {}
    for lang, acc, video, cover, caption in jobs:
        account_id = find_id(lang, acc["handle"], explicit[lang])
        if not account_id:
            print(f"REFUSED: cannot resolve @{acc['handle']} from linked "
                  f"accounts; pass --account-id-{lang}. Never guess the account.")
            sys.exit(1)
        cmd = [IG_CLI, "post-feed", "--account-id", str(account_id),
               "--file", str(video), "--cover", str(cover), "--caption", caption]
        if a.dry_run:
            print(f"DRY RUN {lang} @{acc['handle']}:", " ".join(cmd[:3]),
                  "... --file", video, "--cover", cover); continue
        set_state(rd, "publishing", lang)
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(r.stdout[-2000:]); print(r.stderr[-1000:], file=sys.stderr)
        if r.returncode != 0:
            set_state(rd, "publish_uncertain",
                      f"{lang}: check Instagram profile before any retry")
            print("UNCERTAIN: do not retry; check the account first."); sys.exit(1)
        results[lang] = r.stdout[-1000:]
        print(f"PUBLISHED {lang} @{acc['handle']}")
    if not a.dry_run:
        st = set_state(rd, "published"); st["publish_results"] = results
        save(rd / "state.json", st)

def cmd_log(a):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        entry = {"date": a.date, "slot": a.slot, "title": a.title,
                 "style": "papercut-explainer+paper-reel", "url": a.url or ""}
        if a.pillar: entry["pillar"] = a.pillar
        if a.repos: entry["repos"] = [r.strip() for r in a.repos.split(",") if r.strip()]
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("logged:", a.title)

def cmd_status(a):
    rows = sorted(FILES.glob("*-morning")) + sorted(FILES.glob("*-evening"))
    for rd in sorted(rows):
        st = load(rd / "state.json", {})
        print(rd.name, st.get("styles", st.get("style", "?")), st.get("state", "?"))
    if not rows: print("no runs yet")

def main():
    p = argparse.ArgumentParser(description=__doc__); sub = p.add_subparsers(required=True)
    s = sub.add_parser("init-run"); s.add_argument("--slot", choices=SLOTS, required=True)
    s.add_argument("--date", default=str(date.today())); s.add_argument("--root")
    s.add_argument("--force", action="store_true"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("score-topics"); s.add_argument("--input", required=True); s.set_defaults(fn=cmd_score)
    s = sub.add_parser("validate-storyboard"); s.add_argument("--storyboard", required=True); s.set_defaults(fn=cmd_validate)
    s = sub.add_parser("qa-video"); s.add_argument("--video", required=True)
    s.add_argument("--cover"); s.add_argument("--contact-sheet"); s.set_defaults(fn=cmd_qa)
    s = sub.add_parser("caption"); s.add_argument("--hook", required=True)
    s.add_argument("--takeaway", required=True); s.add_argument("--tags", required=True)
    s.add_argument("--out"); s.set_defaults(fn=cmd_caption)
    s = sub.add_parser("publish"); s.add_argument("--run", required=True)
    s.add_argument("--self-recheck-passed", action="store_true",
                   help="strict self-recheck checklist passed for both accounts")
    s.add_argument("--lang", choices=["both", "en", "hi"], default="both")
    s.add_argument("--account-id-en"); s.add_argument("--account-id-hi")
    s.add_argument("--dry-run", action="store_true"); s.set_defaults(fn=cmd_publish)
    s = sub.add_parser("log-topic"); s.add_argument("--title", required=True)
    s.add_argument("--slot", choices=list(SLOTS)+["carousel"], required=True); s.add_argument("--date", default=str(date.today()))
    s.add_argument("--url"); s.add_argument("--pillar"); s.add_argument("--repos")
    s.set_defaults(fn=cmd_log)
    s = sub.add_parser("status"); s.set_defaults(fn=cmd_status)
    a = p.parse_args(); a.fn(a)

if __name__ == "__main__": main()
