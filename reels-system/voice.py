#!/home/hatch/workspace/tools/video-venv/bin/python
"""Voice CLI for the reels system: text + language -> mastered wav.

Backends:
  builtin   - PRIMARY since user instruction 2026-12-16 00:19 IST
              ("tumhara built-in text to speech use karo kal se"),
              superseding the Chatterbox lock of 2026-12-13.
              Muse built-in TTS via /opt/hatch/bin/tts (no account
              needed). ONE voice for BOTH accounts, user-chosen 2026-12-16:
              Burnished Trophy (avocado_v2:atlas, masculine British
              enthusiastic) for EN and HI alike, speed 110, ~12-15s per reel
              script, negligible RAM. Hindi say-text in Devanagari,
              English tech terms may stay Roman (verified 2026-12-16:
              GPT-SoVITS/GPU/voiceover/clone pronounced clearly).
              Numbers written as spoken words. On failure: Chatterbox,
              then Kokoro, each with a loud WARN.
  kokoro    - studio Kokoro ONNX (EN am_onyx deep male, HI hm_omega).
              Hindi text must be Devanagari for Kokoro.
  chatterbox- former LOCKED default (user decision 2026-12-13 18:34 IST),
              now first fallback only.
              EN: Multilingual V3, settings exactly as the approved
              chatterbox_en_sample.wav (exaggeration 0.7, cfg 0.5,
              temperature 0.8) — do not change English.
              HI: dedicated Hindi finetune ResembleAI/
              Chatterbox-Multilingual-hi (t3_hi + s3gen_v3), tuned
              exaggeration 0.65, cfg 0.3, temperature 0.7 for slower,
              deliberate pacing. Hindi say-text in Devanagari (English
              tech terms may stay Roman).
              Installed ~/workspace/tools/voice/, CPU, sequential only,
              RAM-heavy (~5.5GB peak): generate voices right after
              script lock, BEFORE renders, never parallel with renders.
              On Chatterbox failure/timeout it falls back to Kokoro
              with a loud WARN.
Mastering: highpass + gentle compression + loudnorm to -14 LUFS.
"""
import argparse, json, subprocess, sys, tempfile, time
from pathlib import Path

KOKORO_DIR = Path.home() / "workspace/tools/kokoro"
VOICE_DIR = Path.home() / "workspace/tools/voice"
VOICES = {"en": "am_onyx", "hi": "hm_omega"}
LANGS = {"en": "en-us", "hi": "hi"}
# Built-in TTS (primary from 2026-12-16). Speed 110 tested 2026-12-16:
# EN 84 words -> 28.7s, HI script -> 30.2s (reel pace).
BUILTIN_TTS = "/opt/hatch/bin/tts"
BUILTIN_VOICES = {"en": "avocado_v2:atlas", "hi": "avocado_v2:atlas"}
BUILTIN_SPEED = 110

def builtin(text, lang, voice, speed, out_raw):
    """Muse built-in TTS. Text via stdin (never argv/shell)."""
    want = voice or BUILTIN_VOICES[lang]
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        mp3 = tf.name
    r = subprocess.run([BUILTIN_TTS, "speak", "--voice", want,
                        "--language", lang,
                        "--speed", str(int(BUILTIN_SPEED * speed)),
                        "--output", mp3, "--text-stdin"],
                       input=text, capture_output=True, text=True,
                       timeout=300)
    if r.returncode != 0:
        raise RuntimeError(f"tts exit {r.returncode}: {r.stderr.strip()[:300]}")
    try:
        got = json.loads(r.stdout.strip().splitlines()[-1]).get("voice")
    except Exception:
        got = None
    if got and got != want:
        print(f"WARN: builtin TTS substituted voice {got} for {want}",
              file=sys.stderr)
    # Decode mp3 -> wav for the shared mastering step.
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3,
                    "-ar", "48000", "-ac", "1", str(out_raw)], check=True)

def kokoro(text, lang, voice, speed, out_raw):
    from kokoro_onnx import Kokoro
    import soundfile as sf
    k = Kokoro(str(KOKORO_DIR / "kokoro-v1.0.onnx"),
               str(KOKORO_DIR / "voices-v1.0.bin"))
    samples, sr = k.create(text, voice=voice or VOICES[lang],
                           speed=speed, lang=LANGS[lang])
    sf.write(out_raw, samples, sr)

def chatterbox(text, lang, out_raw):
    """Run locked Chatterbox in its own venv (torch CPU).

    Sequential only: peak RSS ~5.5GB on this 7.8GB VM. Never run
    alongside renders. EN settings are frozen (approved sample);
    HI uses the dedicated Hindi finetune with slower pacing.
    """
    import os
    env = dict(os.environ, HF_HUB_OFFLINE="1", OMP_NUM_THREADS="4",
               NO_PROXY="localhost,127.0.0.1", no_proxy="localhost,127.0.0.1")
    if lang == "hi":
        model_dir = VOICE_DIR / "models/chatterbox-hi"
        t3_model, exagg, cfg, temp = "t3_hi.safetensors", "0.65", "0.3", "0.7"
    else:
        model_dir = VOICE_DIR / "models/chatterbox-mtl-v3"
        t3_model, exagg, cfg, temp = "v3", "0.7", "0.5", "0.8"
    subprocess.run([str(VOICE_DIR / "venv/bin/python"),
                    str(VOICE_DIR / "gen_sample.py"), lang, text,
                    str(out_raw), str(model_dir), t3_model,
                    exagg, cfg, temp], check=True, env=env,
                   timeout=1800)

def master(raw, out):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
        "highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,"
        "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", str(out)], check=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--text", required=True)
    p.add_argument("--lang", choices=["en", "hi"], required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--voice")
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument("--backend",
                   choices=["auto", "builtin", "kokoro", "chatterbox"],
                   default="auto")
    a = p.parse_args()
    backend = a.backend
    if backend == "auto":
        # Built-in TTS primary by user instruction 2026-12-16 00:19 IST,
        # superseding the Chatterbox lock of 2026-12-13.
        backend = "builtin"
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        raw = tf.name
    if backend == "builtin":
        try:
            builtin(a.text, a.lang, a.voice, a.speed, raw)
        except Exception as e:
            print(f"WARN: builtin TTS failed ({e}); falling back to "
                  f"Chatterbox", file=sys.stderr)
            try:
                chatterbox(a.text, a.lang, raw)
                backend = "chatterbox(fallback)"
            except Exception as e2:
                print(f"WARN: chatterbox failed ({e2}); falling back to "
                      f"Kokoro", file=sys.stderr)
                backend = "kokoro(fallback)"
                kokoro(a.text, a.lang, a.voice, a.speed, raw)
    elif backend == "chatterbox":
        try:
            chatterbox(a.text, a.lang, raw)
        except Exception as e:
            print(f"WARN: chatterbox failed ({e}); falling back to Kokoro",
                  file=sys.stderr)
            backend = "kokoro(fallback)"
            kokoro(a.text, a.lang, a.voice, a.speed, raw)
    else:
        kokoro(a.text, a.lang, a.voice, a.speed, raw)
    master(raw, out)
    print(f"{backend} {a.lang} -> {out} in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
