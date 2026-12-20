---
name: paper-reel
description: Make faceless 9:16 Hinglish explainer Shorts/Reels in the cut-paper box-mascot style (haiderfarooq3/paper-reel) - screwed headline sign, rubber stamps, counters, word-by-word paper caption chips, hard cut per voice line, local Kokoro Hindi voice. Use for quick 20-30s vertical explainers and comment-keyword CTA reels.
---

# Paper-reel (cut-paper mascot Shorts)

Installed 2026-12-13 from https://github.com/haiderfarooq3/paper-reel (MIT; vendored
`animate` kit also MIT, see repo NOTICE.md) at
`~/workspace/tools/video-studio/repos/paper-reel/` (HEAD 9c5bc57). Proof:
`~/workspace/your_files/paper_styles_demo/01_paper-reel_sentry_1080x1920.mp4`
(25.2s, 1080x1920, 30fps) from project `~/workspace/projects/paper_styles_demo/paper-reel-sentry/`.

## When to use
- Quick faceless Shorts/Reels (18-30s): one fact, one hook, comment-keyword CTA.
- NOT for long character-lore (use `animated_explainer_video` Rover rig) or map
  stories (use `map-story-collage`). For richer layered-paper camera moves use
  `papercut-explainer` instead; this one is faster and more "meme mascot".

## Linux setup (already done, do not redo blindly)
- `npm install` inside the repo (playwright 1.58 only).
- Playwright's own Chromium download was very slow on this VM. Working adaptation:
  symlink the existing Puppeteer Chrome into the Playwright browsers path and export it:
  ```bash
  export PLAYWRIGHT_BROWSERS_PATH=$HOME/workspace/tools/video-studio/repos/.browsers
  export NODE_PATH=$HOME/workspace/tools/video-studio/repos/paper-reel/node_modules
  # .browsers/chromium-1208/chrome-linux64 -> ~/.cache/puppeteer/chrome/linux-*/chrome-linux64
  # .browsers/chromium_headless_shell-1208/chrome-headless-shell-linux64 -> ~/.cache/puppeteer/chrome-headless-shell/linux-*/chrome-headless-shell-linux64
  ```
  If Playwright is upgraded, the `1208` folder name changes: ask
  `node -e "console.log(require('playwright').chromium.executablePath())"` and re-link.
- No whisper-cli on this VM. Word times are estimated by `tools/voice.mjs`
  (letter-count spread inside each line). That was good enough for chips/stamps in
  the proof. For exact sync, install whisper.cpp + ggml model later, or align with
  faster-whisper from `~/workspace/video_edit/venv` and rewrite `voice.json`.
- macOS fonts (SuperClarendon/Avenir/Chalkduster) are absent; kit falls back to
  serif/sans on Linux and still looks right (see proof stills).

## Workflow
1. Copy starter: `cp -R ~/workspace/tools/video-studio/repos/paper-reel/templates/starter <project>`
   (or `bin/reel new <project>`; `--from khan-skill` for the worked example).
2. Script: 6 lines in `voice/script.json`, one scene per line, hook first, CTA last.
   `text` = Roman Hinglish (this is what caption chips show); `say` = Devanagari
   (what Kokoro Hindi speaks). Keep numbers spoken-style. Line id cannot be `voice`.
3. Voice (Kokoro Hindi, offline, free) with the studio venv:
   ```bash
   ~/workspace/tools/video-venv/bin/python - <<'PY'   # per line: k.create(say, voice='hm_omega', speed=1.08, lang='hi')
   # model: ~/workspace/tools/kokoro/kokoro-v1.0.onnx + voices-v1.0.bin; write voice/<id>.wav, set "file" in script.json
   PY
   node ~/workspace/tools/video-studio/repos/paper-reel/tools/voice.mjs <project>
   ```
   `hm_omega` = Hindi male, `hf_alpha` = Hindi female. For the user's approved deep
   cinematic voice, drop ElevenLabs/Muse TTS takes as `voice/<id>.wav` instead and
   run the same `voice.mjs`. Do NOT use repo `kokoro_lines.py` as-is for Hindi: it
   hardcodes `lang='en-us'` and English voices.
4. Scenes: edit `src/scenes.js`, one `SCENES.<lineId>` per line. Fingerprint per
   scene: full-bleed wall colour (change every scene), `prSign('HEADLINE', {kicker:'SERIES NAME'})`
   (default kicker is "SKILL SPOTLIGHT" - always override), one hero prop cued on a
   spoken word via `VW(lineId,'word').t0` (stamp/counter/checklist/receipt), mascot
   `clawd(...)` bottom-right with a different hat per scene, 3+ background details,
   `prChips()` last. Update `SFX_CUES()` word references when line ids/words change.
   Kit API + layout grid: repo `SKILL.md` and `references/style.md`.
   Gotcha: `prCounter` does not shrink long numbers - keep values <=3 digits
   (e.g. label `SUNS x10000`, count to 100).
   Motion/idle life (2026-12-16 wave 8B): kit components breathe by default
   (wall scraps drift + panel/streak crawl, sign sway, mascot bob/squash/lean,
   counter rock, chip sway + active-word pulse, badge pulse, note/folder/receipt
   sway, clock second hand, stamp settle) — authors do NOT need to hand-animate
   idle; spend scene effort on word-cued sub-beats instead (hero prop beat every
   ≤1.2s). Opt-outs if a scene must be still: `prWall {scraps:false,drift:false}`,
   `prSign {sway:false}`, `clawd {idle:0}`, `prCounter/prReceipt/prFolder {idle:false}`,
   `prClock {sec:false}`. Proof (8s idle-heavy scene, pipeline motion gate):
   65.8%→98.7% motion frames, median changed 1.37%→2.97%. Custom backgrounds
   that skip `prWall` get no scraps — call `prScraps(seed)` directly.
5. Check stills, then export (sequential, RAM-tight VM; 3 workers):
   ```bash
   node $REPO/tools/build.mjs <project>
   node $REPO/tools/still.mjs <project> 2,6.5,11,15,19.5,23 stills.png --scale 0.4   # LOOK at it
   node $REPO/tools/export.mjs <project> --workers 3 --no-captions
   ```
   Output `<project>/renders/final.mp4`: 1080x1920, 30fps, voice over ducked lo-fi
   bed + SFX, loudnorm -14 LUFS. Proof render took 5m38s total (frames 3m28s at
   ~275ms/frame + slow-preset encode). Final encode changed 2026-12-16 in
   `tools/export.mjs`: `slow/crf14` → `medium/crf18 -tune animation` (5s HI
   segment proof: -22% encode time, -39% size, SSIM 0.994 vs crf14 master;
   Instagram re-encodes anyway). Keep `--no-captions` — never a 2nd-pass
   caption burn for a publish file. Delete `<project>/frames/` after export.
   **Per-stage timing log (every run):** export.mjs already prints frames
   (s + ms/frame), audio.wav/stems s, and `timing: encode …s (…ms/frame)`;
   copy those numbers + output MB into the run folder's `state.json` (or
   `timing.log` beside the MP4). No timing log = no optimisation claims later.
6. Verify with ffprobe + extracted frames; give MP4 + contact strip + caption with
   comment keyword. Never post without explicit go-ahead.

## License / limits
- Repo + vendored kit MIT. Kokoro Apache-2.0, Playwright Apache-2.0, ffmpeg LGPL/GPL
  build-dependent. No API keys, no paid anything. Mascot is a generic box character
  (not a likeness); rename/recolour it for a series brand if wanted.
- Estimated word timing (above) is the main quality limit vs the macOS original.
