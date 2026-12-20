#!/usr/bin/env python3
"""Align a known reel script to a dry voice file -> captions.json.

Wave 3A (2026-12-16). Replaces letter-count word timing (wave-1 report
section 3/4) with faster-whisper word timestamps mapped onto the KNOWN
script tokens -- ASR text is never trusted as the caption text
("ChatGPT" -> "chat GPT", "seventeen" -> "17" are expected splits).

Usage:
  align_captions.py --audio dry_voice.wav --script script.txt \
      --out captions.json [--language en|hi] [--storyboard storyboard_en.json]

Script input, one of:
  --script FILE        display text, one spoken line/scene per line
  --script-text TEXT   same, inline (\\n separates lines)
  --say-file FILE      TTS say-text lines (e.g. Devanagari for HI); aligned
                       against, display text comes from --script by line
  --storyboard FILE    canonical v2 storyboard; scenes give display
                       (voice) + say + hook/interrupt/proof flags

Output captions.json: words[] (display token, start/end s, source
aligned|interpolated|estimated, highlight flag), pages[] (2-4 word
caption pages), markers {hook_end_s, interrupt_start_s, proof_start_s,
method}, coverage stats, timing_source: aligned (or estimated --
flagged, never silent -- if coverage is so low the timings are mostly
interpolation, or if the ASR alignment fails the sanity gate below).

Wave 5 (2026-12-16), from the wave-4B HI test: with the script as
initial_prompt, HI ASR hallucinated repetitions (88 ASR words vs 33
script, first word at 2.7 s, 36% zero-duration words) yet coverage
read 100%; --no-prompt was clean (34/33, first word 0.0 s). So:
  * --language hi defaults to NO initial_prompt (--prompt forces it;
    other languages keep the prompt default, --no-prompt disables).
  * Sanity gate on every alignment; any failure rejects the ASR
    timings: ASR/script word ratio > 1.4, first word start > 1.0 s,
    zero-duration share > 10%, paired-timestamp share > 10%
    (adjacent words sharing identical start+end).
  * A rejected prompted run retries once without the prompt (unless
    --prompt was forced); a still-rejected alignment falls back to
    estimated timing (letter-weighted over the audio duration),
    timing_source="estimated", reasons in warnings + sanity block.
  * --per-line aligns each script line/scene separately against its
    proportional slice of the ASR word sequence, so drift or a
    hallucinated stretch in one line cannot pull later lines' timings.
  * DP merge moves (1 script = 2 ASR, 2 script = 1 ASR) now require
    similarity >= 0.45 and carry a heavier penalty: at similarity ~0
    (e.g. Devanagari say-text vs Urdu-script HI ASR output) merges
    used to win over plain 1-1 mapping, pairing up timestamps.

Environment gotchas (wave-1 proof, handled here):
  * proxy env vars break huggingface_hub -> stripped before import, and
    the model is loaded from the local HF-cache snapshot path, so no
    hub call happens at all. --allow-download opts back in.
  * PyAV version mismatch breaks faster-whisper file decode -> audio is
    decoded with ffmpeg to 16 kHz mono float32 and passed as a numpy
    array; PyAV never touches the file.
  * RAM guard: refuses to start below --min-free-mb MemAvailable
    (default 700 MB), cpu_threads=2, int8, one worker. Base model.
  * faster-whisper lives in ~/workspace/tools/voice/venv; if the current
    interpreter lacks it, this script re-execs itself with that python.
"""
import os
import sys

# --- env hygiene BEFORE importing anything that reads proxies -----------
_KEEP_PROXY = "--keep-proxy" in sys.argv
if not _KEEP_PROXY:
    for _v in ("http_proxy", "https_proxy", "all_proxy",
               "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"):
        os.environ.pop(_v, None)
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")

import argparse
import json
import re
import subprocess
import unicodedata
from pathlib import Path

VENV_PY = Path.home() / "workspace/tools/voice/venv/bin/python"


def _ensure_faster_whisper():
    try:
        import faster_whisper  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("ALIGN_CAPTIONS_REEXEC") == "1" or not VENV_PY.exists():
        sys.exit("faster-whisper not importable and venv python missing: "
                 f"{VENV_PY}")
    os.environ["ALIGN_CAPTIONS_REEXEC"] = "1"
    os.execv(str(VENV_PY), [str(VENV_PY), os.path.abspath(__file__),
                            *sys.argv[1:]])


# ---------------------------------------------------------------- tokens
_NUM_WORDS = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13",
    "fourteen": "14", "fifteen": "15", "sixteen": "16",
    "seventeen": "17", "eighteen": "18", "nineteen": "19",
    "twenty": "20", "thirty": "30", "forty": "40", "fifty": "50",
    "sixty": "60", "seventy": "70", "eighty": "80", "ninety": "90",
    "hundred": "100", "thousand": "1000",
    # roman-Hinglish numbers (display side; say side is Devanagari)
    "ek": "1", "do": "2", "teen": "3", "chaar": "4", "paanch": "5",
    "chhe": "6", "saat": "7", "aath": "8", "nau": "9", "das": "10",
    "nabbe": "90", "sau": "100", "hazaar": "1000",
}
_PROOF_HINT = re.compile(
    r"(\d|%|percent|stars?|times|free|seconds?|minutes?|ghante|minute|"
    r"lakh|crore|million|billion|users?|downloads?)", re.I)


def norm(tok: str) -> str:
    t = unicodedata.normalize("NFKC", tok).lower()
    t = t.replace("%", " percent ")
    t = re.sub(r"[^\w\s]", "", t, flags=re.UNICODE)
    t = re.sub(r"\s+", " ", t).strip()
    return _NUM_WORDS.get(t, t)


def tokenize(line: str):
    return [t for t in re.split(r"\s+", line.strip()) if t]


def _lev_ratio(a: str, b: str) -> float:
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1,
                           prev[j - 1] + (ca != cb)))
        prev = cur
    return 1.0 - prev[-1] / max(len(a), len(b))


def _sim(a: str, b: str) -> float:
    """Similarity of two normalised token strings (may be space-joined)."""
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    ca, cb = a.replace(" ", ""), b.replace(" ", "")
    if ca == cb:
        return 0.98
    r = _lev_ratio(ca, cb)
    if ca.startswith(cb) or cb.startswith(ca):
        r = max(r, 0.8)
    return r


def align_tokens(script_norm, asr_norm):
    """DP alignment script->ASR. Returns list per script token of
    (asr_index_start, asr_index_end_exclusive) or None if unmatched.
    Allows 1 script token = 2 ASR tokens (ChatGPT->chat GPT) and
    2 script tokens = 1 ASR token, plus skips on either side."""
    n, m = len(script_norm), len(asr_norm)
    NEG = -1e9
    # dp[i][j] best score aligning script[:i] with asr[:j]
    dp = [[NEG] * (m + 1) for _ in range(n + 1)]
    bt = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            cur = dp[i][j]
            if cur == NEG:
                continue
            def upd(ni, nj, score, move):
                if score > dp[ni][nj]:
                    dp[ni][nj] = score
                    bt[ni][nj] = (i, j, move)
            if i < n and j < m:  # 1-1
                s = _sim(script_norm[i], asr_norm[j])
                upd(i + 1, j + 1, cur + (2.0 * s - 0.6), "11")
            # Merge moves only on real similarity, with a penalty that
            # loses to plain 1-1 (+skip) at sim ~0 -- otherwise
            # cross-script HI (sim 0 everywhere) pairs up timestamps
            # instead of mapping sequentially (wave-4B/5).
            if i < n and j + 1 < m:  # 1 script = 2 asr
                s = _sim(script_norm[i],
                         asr_norm[j] + " " + asr_norm[j + 1])
                if s >= 0.45:
                    upd(i + 1, j + 2, cur + (2.0 * s - 1.6), "12")
            if i + 1 < n and j < m:  # 2 script = 1 asr
                s = _sim(script_norm[i] + " " + script_norm[i + 1],
                         asr_norm[j])
                if s >= 0.45:
                    upd(i + 2, j + 1, cur + (2.0 * s - 1.6), "21")
            if i < n:  # script token unheard
                upd(i + 1, j, cur - 0.9, "10")
            if j < m:  # asr token extra
                upd(i, j + 1, cur - 0.9, "01")
    # backtrack from best end cell (allow trailing skips)
    i, j = n, m
    moves = []
    while (i, j) != (0, 0):
        prev = bt[i][j]
        if prev is None:
            break
        pi, pj, move = prev
        moves.append((pi, pj, i, j, move))
        i, j = pi, pj
    mapping = [None] * n
    for pi, pj, i2, j2, move in reversed(moves):
        if move in ("11", "12"):
            mapping[pi] = (pj, j2)
        elif move == "21":
            mapping[pi] = (pj, j2)
            mapping[pi + 1] = (pj, j2)
    return mapping


def interpolate_times(words, duration):
    """Fill start/end for unmatched words between matched neighbours."""
    n = len(words)
    known = [k for k, w in enumerate(words) if w["start"] is not None]
    if not known:
        step = duration / max(n, 1)
        for k, w in enumerate(words):
            w["start"], w["end"] = round(k * step, 3), round((k + 1) * step, 3)
            w["source"] = "interpolated"
        return
    for k, w in enumerate(words):
        if w["start"] is not None:
            continue
        before = [x for x in known if x < k]
        after = [x for x in known if x > k]
        if before and after:
            b, a = before[-1], after[0]
            t0, t1 = words[b]["end"], words[a]["start"]
            span = a - b
            w["start"] = round(t0 + (t1 - t0) * (k - b) / span, 3)
            w["end"] = round(t0 + (t1 - t0) * (k - b + 1) / span, 3)
        elif before:
            b = before[-1]
            w["start"] = words[b]["end"]
            w["end"] = round(min(duration, w["start"] + 0.35), 3)
        else:
            a = after[0]
            w["end"] = words[a]["start"]
            w["start"] = round(max(0.0, w["end"] - 0.35), 3)
        w["source"] = "interpolated"


# ------------------------------------------------------------- sanity
# Wave-5 gate thresholds (wave-4B HI hallucination: ratio 2.67,
# first word 2.7 s, zero-duration 36%, paired 34%; clean runs:
# ratio ~1.0, first 0.0 s, zero 0%, paired ~0% after the DP fix).
SANITY_MAX_RATIO = 1.4
SANITY_MAX_FIRST_START_S = 1.0
SANITY_MAX_ZERO_SHARE = 0.10
SANITY_MAX_PAIRED_SHARE = 0.10


def sanity_check(say_words, asr_words, script_count):
    """Judge an ASR alignment before trusting its timings.

    say_words must already have interpolated times filled. Returns
    (passed, checks dict, reject_reasons list)."""
    n = len(say_words)
    ratio = len(asr_words) / max(script_count, 1)
    first_start = asr_words[0]["start"] if asr_words else None
    zero = sum(1 for w in say_words if w["end"] <= w["start"])
    zero_share = zero / max(n, 1)
    paired = sum(1 for a, b in zip(say_words, say_words[1:])
                 if (a["start"], a["end"]) == (b["start"], b["end"]))
    paired_share = paired / max(n - 1, 1)
    checks = {
        "asr_script_ratio": round(ratio, 3),
        "first_word_start_s": first_start,
        "zero_duration_share": round(zero_share, 3),
        "paired_timestamp_share": round(paired_share, 3),
        "thresholds": {
            "max_ratio": SANITY_MAX_RATIO,
            "max_first_word_start_s": SANITY_MAX_FIRST_START_S,
            "max_zero_duration_share": SANITY_MAX_ZERO_SHARE,
            "max_paired_timestamp_share": SANITY_MAX_PAIRED_SHARE,
        },
    }
    reasons = []
    if ratio > SANITY_MAX_RATIO:
        reasons.append(f"ASR/script word ratio {ratio:.2f} > "
                       f"{SANITY_MAX_RATIO} (hallucinated repetitions?)")
    if first_start is not None and first_start > SANITY_MAX_FIRST_START_S:
        reasons.append(f"first ASR word starts at {first_start:.2f}s > "
                       f"{SANITY_MAX_FIRST_START_S}s")
    if zero_share > SANITY_MAX_ZERO_SHARE:
        reasons.append(f"zero-duration word share {zero_share:.0%} > "
                       f"{SANITY_MAX_ZERO_SHARE:.0%}")
    if paired_share > SANITY_MAX_PAIRED_SHARE:
        reasons.append(f"paired-timestamp share {paired_share:.0%} > "
                       f"{SANITY_MAX_PAIRED_SHARE:.0%}")
    return not reasons, checks, reasons


def estimated_times(words, duration):
    """Letter-weighted timing over the full audio duration -- the
    flagged fallback when ASR alignment is sanity-rejected. Sentence
    punctuation earns a small pause weight."""
    weights = []
    for w in words:
        wt = max(len(norm(w["text"]).replace(" ", "")), 2)
        if w["text"].rstrip().endswith((".", "?", "!")):
            wt += 3
        elif w["text"].rstrip().endswith(","):
            wt += 1
        weights.append(wt)
    total = sum(weights) or 1
    t = 0.0
    for w, wt in zip(words, weights):
        span = duration * wt / total
        w["start"], w["end"] = round(t, 3), round(t + span, 3)
        w["source"] = "estimated"
        t += span
    if words:
        words[-1]["end"] = round(duration, 3)


def map_say_words(say_tokens, say_seg, asr_words, segments, per_line):
    """DP-map script (say) tokens onto ASR words -> say_words with
    aligned/interpolated times (interpolation filled by caller).

    per_line: partition the ASR sequence among segments in proportion
    to their token counts and align each segment inside its slice, so
    one line's drift/hallucination cannot shift later lines."""
    script_norm = [norm(t) for t in say_tokens]
    asr_norm = [norm(w["text"]) for w in asr_words]
    if per_line and len(segments) > 1:
        mapping = [None] * len(say_tokens)
        # segment token ranges in say_tokens order
        seg_ranges, pos = [], 0
        for seg in segments:
            seg_ranges.append((pos, pos + len(seg["say"])))
            pos += len(seg["say"])
        total = max(len(say_tokens), 1)
        bounds = [round(len(asr_words) * end / total)
                  for _, end in seg_ranges]
        a0 = 0
        for (s0, s1), a1 in zip(seg_ranges, bounds):
            a1 = max(a1, a0)
            sub = align_tokens(script_norm[s0:s1], asr_norm[a0:a1])
            for k, m in enumerate(sub):
                if m:
                    mapping[s0 + k] = (a0 + m[0], a0 + m[1])
            a0 = a1
    else:
        mapping = align_tokens(script_norm, asr_norm)
    say_words = []
    for k, tok in enumerate(say_tokens):
        m = mapping[k]
        if m:
            a, b = m
            say_words.append({
                "text": tok, "segment": say_seg[k],
                "start": asr_words[a]["start"],
                "end": asr_words[b - 1]["end"],
                "source": "aligned",
                "asr_text": " ".join(w["text"] for w in asr_words[a:b]),
                "probability": min(w["probability"]
                                   for w in asr_words[a:b]),
            })
        else:
            say_words.append({"text": tok, "segment": say_seg[k],
                              "start": None, "end": None,
                              "source": "interpolated",
                              "asr_text": None, "probability": None})
    return say_words


def make_pages(words):
    """2-4 word pages; break on sentence end or >0.45 s pause, then
    balance chunk sizes so no 1-word orphan page remains."""
    segments, cur = [], []
    for idx, w in enumerate(words):
        cur.append(idx)
        nxt = words[idx + 1] if idx + 1 < len(words) else None
        sentence_end = w["text"].rstrip().endswith((".", "?", "!"))
        pause = nxt is not None and (nxt["start"] - w["end"]) > 0.45
        if nxt is None or sentence_end or pause:
            segments.append(cur)
            cur = []
    pages = []
    for seg in segments:
        # balanced chunking into 2-4 (1 only if the segment itself is 1)
        sizes = []
        left = len(seg)
        while left > 0:
            if left <= 4:
                sizes.append(left)
                left = 0
            elif left == 5:
                sizes += [3, 2]
                left = 0
            elif left == 6:
                sizes += [3, 3]
                left = 0
            elif left == 7:
                sizes += [4, 3]
                left = 0
            else:
                sizes.append(4)
                left -= 4
        pos = 0
        for size in sizes:
            idxs = seg[pos:pos + size]
            pos += size
            pages.append({
                "start": words[idxs[0]]["start"],
                "end": words[idxs[-1]]["end"],
                "text": " ".join(words[i]["text"] for i in idxs),
                "word_indices": idxs,
            })
    return pages


# ------------------------------------------------------------------ input
def load_segments(args):
    """Returns (segments, warnings). Segment: dict with display tokens,
    say tokens, flags {interrupt, proof, id}."""
    warnings = []
    if args.storyboard:
        sb = json.loads(Path(args.storyboard).read_text(encoding="utf-8"))
        segs = []
        for sc in sb.get("scenes", []):
            disp = tokenize(sc.get("voice", ""))
            say = tokenize(sc.get("say") or sc.get("voice", ""))
            if disp or say:
                segs.append({"id": sc.get("id", ""), "display": disp,
                             "say": say,
                             "interrupt": bool(sc.get("interrupt")),
                             "proof": bool(sc.get("proof"))})
        if not segs:
            sys.exit("storyboard has no scenes with voice text")
        return segs, warnings

    if args.script:
        disp_lines = [l for l in Path(args.script)
                      .read_text(encoding="utf-8").splitlines() if l.strip()]
    elif args.script_text:
        disp_lines = [l for l in args.script_text.replace("\\n", "\n")
                      .splitlines() if l.strip()]
    else:
        sys.exit("one of --script / --script-text / --storyboard required")
    if args.say_file:
        say_lines = [l for l in Path(args.say_file)
                     .read_text(encoding="utf-8").splitlines() if l.strip()]
        if len(say_lines) != len(disp_lines):
            warnings.append(
                f"say-file lines ({len(say_lines)}) != script lines "
                f"({len(disp_lines)}); pairing by order, extras dropped")
    else:
        say_lines = disp_lines
    segs = []
    for k, dl in enumerate(disp_lines):
        sl = say_lines[k] if k < len(say_lines) else dl
        segs.append({"id": f"line{k + 1}", "display": tokenize(dl),
                     "say": tokenize(sl),
                     "interrupt": k == 1, "proof": False})
    # proof heuristic for plain scripts: first line after hook that
    # carries a number/proof hint, else line 3
    proof_idx = None
    for k in range(1, len(segs)):
        if _PROOF_HINT.search(" ".join(segs[k]["display"])):
            proof_idx = k
            break
    if proof_idx is None and len(segs) > 2:
        proof_idx = 2
    if proof_idx is not None:
        segs[proof_idx]["proof"] = True
    return segs, warnings


# ------------------------------------------------------------------ audio
def decode_audio(path: str):
    """ffmpeg -> 16 kHz mono float32 numpy (PyAV bypass)."""
    import numpy as np
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000",
           "-f", "f32le", "-"]
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0 or not proc.stdout:
        sys.exit(f"ffmpeg decode failed for {path}: "
                 f"{proc.stderr.decode(errors='replace')[:300]}")
    audio = np.frombuffer(proc.stdout, dtype=np.float32).copy()
    return audio, len(audio) / 16000.0


def resolve_model(name: str, allow_download: bool) -> str:
    p = Path(name).expanduser()
    if p.exists():
        return str(p)
    cache = (Path.home() / ".cache/huggingface/hub" /
             f"models--Systran--faster-whisper-{name}" / "snapshots")
    if cache.exists():
        snaps = sorted(cache.iterdir(), key=lambda d: d.stat().st_mtime,
                       reverse=True)
        for snap in snaps:
            if (snap / "model.bin").exists():
                return str(snap)
    if allow_download:
        os.environ.pop("HF_HUB_OFFLINE", None)
        return name
    sys.exit(f"model '{name}' not in local HF cache ({cache}); "
             "pass a snapshot path or --allow-download")


def mem_available_mb():
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) // 1024
    except OSError:
        pass
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--audio", required=True, help="dry voice wav/mp3")
    ap.add_argument("--script", help="display script file, 1 line/scene")
    ap.add_argument("--script-text", help="display script inline")
    ap.add_argument("--say-file", help="TTS say-text file (HI Devanagari)")
    ap.add_argument("--storyboard", help="canonical v2 storyboard JSON")
    ap.add_argument("--out", required=True, help="captions.json path")
    ap.add_argument("--language", default="en",
                    help="whisper language code (en, hi, ...)")
    ap.add_argument("--model", default="base",
                    help="model name in HF cache or snapshot path")
    ap.add_argument("--allow-download", action="store_true")
    ap.add_argument("--keep-proxy", action="store_true",
                    help="do not strip proxy env vars")
    ap.add_argument("--no-prompt", action="store_true",
                    help="do not bias ASR with the script as "
                         "initial_prompt (default for --language hi: "
                         "prompted HI hallucinates, wave-4B)")
    ap.add_argument("--prompt", action="store_true",
                    help="force script as initial_prompt even for hi "
                         "(disables the no-prompt retry on sanity "
                         "reject; estimated fallback still applies)")
    ap.add_argument("--per-line", action="store_true",
                    help="align each line/scene separately against its "
                         "proportional slice of the ASR words")
    ap.add_argument("--highlight", default="",
                    help="comma-separated extra highlight words")
    ap.add_argument("--min-free-mb", type=int, default=700,
                    help="RAM guard: minimum MemAvailable to start")
    ap.add_argument("--force", action="store_true",
                    help="run despite RAM guard")
    args = ap.parse_args()

    free_mb = mem_available_mb()
    if free_mb is not None and free_mb < args.min_free_mb and not args.force:
        sys.exit(f"RAM guard: MemAvailable {free_mb} MB < "
                 f"{args.min_free_mb} MB; retry when freer or pass --force")
    _ensure_faster_whisper()
    from faster_whisper import WhisperModel

    segments, warnings = load_segments(args)
    say_tokens, say_seg = [], []
    for si, seg in enumerate(segments):
        for tok in seg["say"]:
            say_tokens.append(tok)
            say_seg.append(si)
    if not say_tokens:
        sys.exit("script has no tokens")

    audio, duration = decode_audio(args.audio)
    model_path = resolve_model(args.model, args.allow_download)
    model = WhisperModel(model_path, device="cpu", compute_type="int8",
                         cpu_threads=2, num_workers=1)
    if args.prompt and args.no_prompt:
        sys.exit("--prompt and --no-prompt are mutually exclusive")
    # Wave-5: HI defaults to no initial_prompt (prompted HI ASR
    # hallucinated repetitions in wave-4B); other languages keep the
    # prompt, which measurably helps EN token splits.
    use_prompt = args.prompt or (
        not args.no_prompt and args.language.lower() != "hi")

    def run_asr(with_prompt):
        prompt = " ".join(say_tokens)[:800] if with_prompt else None
        seg_iter, _info = model.transcribe(
            audio, language=args.language, word_timestamps=True,
            beam_size=5, temperature=0.0, vad_filter=False,
            condition_on_previous_text=False, initial_prompt=prompt)
        out_words = []
        for seg in seg_iter:
            for w in (seg.words or []):
                txt = w.word.strip()
                if txt:
                    out_words.append({
                        "text": txt, "start": round(w.start, 3),
                        "end": round(w.end, 3),
                        "probability": round(w.probability, 3)})
        return out_words

    def attempt(with_prompt):
        """ASR + align + sanity. Returns dict, or None if no ASR words."""
        asr = run_asr(with_prompt)
        if not asr:
            return None
        say = map_say_words(say_tokens, say_seg, asr, segments,
                            args.per_line)
        interpolate_times(say, duration)
        passed, checks, reasons = sanity_check(say, asr,
                                               len(say_tokens))
        return {"asr_words": asr, "say_words": say, "passed": passed,
                "checks": checks, "reasons": reasons,
                "prompt_used": with_prompt}

    result = attempt(use_prompt)
    if result is None:
        sys.exit("ASR produced no words; check the dry voice file")
    attempts = [{"prompt_used": result["prompt_used"],
                 "passed": result["passed"],
                 "reject_reasons": result["reasons"],
                 "checks": result["checks"]}]
    if not result["passed"] and use_prompt and not args.prompt:
        # Prompted run hallucinated (the wave-4B failure shape):
        # one retry without the prompt before giving up on ASR timing.
        warnings.append(
            "sanity reject on prompted ASR (" +
            "; ".join(result["reasons"]) +
            "); retrying without initial_prompt")
        retry = attempt(False)
        if retry is not None:
            attempts.append({"prompt_used": False,
                             "passed": retry["passed"],
                             "reject_reasons": retry["reasons"],
                             "checks": retry["checks"]})
            result = retry

    asr_words = result["asr_words"]
    say_words = result["say_words"]
    matched = sum(1 for w in say_words if w["source"] == "aligned")
    coverage = matched / len(say_words)
    sanity_ok = result["passed"]
    estimated = not sanity_ok or coverage < 0.6
    if not sanity_ok:
        warnings.append(
            "sanity reject: " + "; ".join(result["reasons"]) +
            " -- ASR timings discarded, estimated timing used")
        estimated_times(say_words, duration)
        matched = 0
        coverage = 0.0  # final timings use no ASR words
    elif coverage < 0.6:
        warnings.append(f"low alignment coverage {coverage:.0%}; "
                        "check language/say-text match -- timings "
                        "flagged estimated")
    sanity = {
        "passed": sanity_ok,
        "checks": result["checks"],
        "reject_reasons": result["reasons"],
        "prompt_used": result["prompt_used"],
        "alignment_mode": "per-line" if args.per_line else "whole",
        "attempts": attempts,
    }

    # display words: per segment, partition say timings over display
    # tokens (1-1 when counts match, proportional ranges otherwise --
    # e.g. display "90%" over say "nabbe percent")
    highlight_extra = {norm(w) for w in args.highlight.split(",") if w}
    words = []
    seg_word_range = {}
    for si, seg in enumerate(segments):
        say_idx = [k for k, w in enumerate(say_words) if w["segment"] == si]
        disp = seg["display"] or seg["say"]
        seg_word_range[si] = (len(words), len(words) + len(disp))
        for di, dtok in enumerate(disp):
            if len(disp) == len(say_idx):
                src = say_words[say_idx[di]]
                start, end, source = src["start"], src["end"], src["source"]
                prob = src["probability"]
            else:
                a = say_idx[int(di * len(say_idx) / len(disp))]
                b = say_idx[min(len(say_idx) - 1,
                                int((di + 1) * len(say_idx) / len(disp)))]
                start, end = say_words[a]["start"], say_words[b]["end"]
                # propagate the weakest source in the covered range
                srcs = {say_words[k]["source"]
                        for k in say_idx if a <= k <= b}
                source = ("estimated" if "estimated" in srcs else
                          "interpolated" if "interpolated" in srcs
                          else "aligned")
                prob = say_words[a]["probability"]
            words.append({
                "i": len(words), "text": dtok, "segment": seg["id"],
                "start": start, "end": end, "source": source,
                "probability": prob,
                "highlight": bool(re.search(r"\d|%", dtok))
                             or norm(dtok) in highlight_extra,
            })

    def seg_start(si):
        a, _ = seg_word_range[si]
        return words[a]["start"] if a < len(words) else None

    def seg_end(si):
        _, b = seg_word_range[si]
        return words[b - 1]["end"] if b > 0 else None

    interrupt_si = next((i for i, s in enumerate(segments)
                         if s["interrupt"]), 1 if len(segments) > 1 else None)
    proof_si = next((i for i, s in enumerate(segments) if s["proof"]), None)
    markers = {
        "hook_end_s": seg_end(0),
        "interrupt_start_s": (seg_start(interrupt_si)
                              if interrupt_si is not None else None),
        "proof_start_s": (seg_start(proof_si)
                          if proof_si is not None else None),
        "method": {
            "hook_end": "end of first scene/line (aligned word time)",
            "interrupt_start": ("start of interrupt-flagged scene"
                                if args.storyboard else
                                "start of line 2"),
            "proof_start": ("start of first proof-flagged scene"
                            if args.storyboard else
                            "start of first post-hook line with a "
                            "number/proof hint (else line 3)"),
        },
    }

    out = {
        "schema_version": 1,
        "timing_source": "estimated" if estimated else "aligned",
        "sanity": sanity,
        "audio": args.audio,
        "duration_s": round(duration, 3),
        "language": args.language,
        "model": args.model,
        "script_word_count": len(say_tokens),
        "asr_word_count": len(asr_words),
        "matched_word_count": matched,
        "coverage": round(coverage, 3),
        "asr_transcript": " ".join(w["text"] for w in asr_words),
        "markers": markers,
        "words": words,
        "pages": make_pages(words),
        "warnings": warnings,
    }
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2),
                              encoding="utf-8")
    print(f"captions -> {args.out}: {len(words)} words, "
          f"{len(out['pages'])} pages, timing={out['timing_source']} "
          f"prompt={'yes' if sanity['prompt_used'] else 'no'} "
          f"mode={sanity['alignment_mode']} "
          f"coverage {coverage:.0%} "
          f"({matched}/{len(say_tokens)}), duration {duration:.2f}s, "
          f"hook_end={markers['hook_end_s']}s "
          f"interrupt={markers['interrupt_start_s']}s "
          f"proof={markers['proof_start_s']}s")
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)


if __name__ == "__main__":
    main()
