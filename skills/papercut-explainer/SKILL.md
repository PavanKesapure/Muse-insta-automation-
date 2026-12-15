---
name: papercut-explainer
description: Make premium layered construction-paper 9:16 explainer reels with the Remotion papercut library (0xS4N4TG/papercut-explainer) - 24 paper-diorama backdrops, parallax camera moves, tape-pull cuts, taped banners, torn word captions, synthesized SFX/music beds. Use for polished vertical explainers where camera movement and sets matter more than speed.
---

# Papercut-explainer (Remotion layered-paper reels)

Installed 2026-12-13 from https://github.com/0xS4N4TG/papercut-explainer (MIT,
HEAD 8d79194) at `~/workspace/tools/video-studio/repos/papercut-explainer/`.
Do NOT run its `install.sh`/`harnesses.sh` (they symlink skills into other agents'
global config folders and write `~/.config/papercut-explainer/`). Manual local
setup below is the supported path here. The repo's own 9 stage skills live in
`repos/papercut-explainer/skills/*/SKILL.md` - read the matching one per stage
(strategy/hook/script/storyboard/voice/build/qa) when doing a full episode.

## When to use
- Polished 20-35s vertical explainers: real sets, camera orbit/push, transitions,
  hook title card, banner fact track + word captions.
- Slower/heavier than `paper-reel` (Remotion, ~484MB node_modules per episode
  project, minutes per render). Not for long-form (Rover rig) or maps (Vox).

## License (read before monetized use)
- Repo code/assets MIT; fonts SIL OFL 1.1; SFX/music synthesized in code (no audio
  files to license); 16 of 24 backdrops AI-generated (usable, rights may not be
  enforceable) - all per repo `THIRD_PARTY.md`.
- **Remotion itself is source-available, not MIT**: free for individuals and small
  teams, paid licence above its company-size threshold
  (https://www.remotion.dev/license). A solo creator channel fits the free tier as
  described in THIRD_PARTY.md, but re-check the current terms before heavy
  commercial use. Nothing from Remotion is vendored; npm fetches it.

## Linux setup (already proven)
```bash
export PAPERCUT_LIB=$HOME/workspace/tools/video-studio/repos/papercut-explainer/library
export PAPERCUT_PY=$HOME/workspace/tools/video-venv/bin/python   # numpy+Pillow+soundfile OK
export PAPERCUT_CONFIG=$HOME/workspace/projects/<proj>/papercut-config.env  # keep config local, not ~/.config
export CHROME_PATH=$HOME/.cache/puppeteer/chrome/linux-158.0.8127.88/chrome-linux64/chrome
bash $PAPERCUT_LIB/new_episode.sh <series-dir> 01-slug CompId out-name   # npm i inside episode (~40s, 484MB)
```
- Remotion's own headless-Chrome download timed out on this VM: always pass
  `--browser-executable=$CHROME_PATH` to `remotion still/render`.
- Skip the repo Qwen3-TTS voice pipeline (4-6GB, least-tested part). Use studio
  Kokoro Hindi or the user's approved voice takes + hand-written timing (below).

## Episode workflow (proof-proven)
Project example: `~/workspace/projects/paper_styles_demo/papercut-series/episodes/01-sentry/`
1. `narration/script.json`: `[{"id":"l1_hook","text":"Roman Hinglish line"}, ...]`
2. Voice takes in `narration/voice/final_narrator/<id>.wav` (Kokoro `hm_omega`,
   `lang='hi'`, Devanagari `say` text - see `paper-reel` skill) and
   `narration/timing_narrator.js`:
   `const VO = {"order":[ids], "seg":{id:{"dur":s,"file":"voice/final_narrator/<id>.wav","words":[{"w","s","e"}]}}};`
   Word s/e are seconds relative to the line; estimated spread is acceptable.
3. Scenes in `papercut/src/scenes/S0XName.tsx` (copy pattern from
   `examples/hello-reel/scenes/`): `Backdrop` name from
   `library/papercut/public/bg/backdrops/backdrops.json` (24 sets), `OrbitCamera`
   + `Depth`, `Critter` with `acc` (cap/hardhat/headphones/visor/monocle...) and
   `tag`, `PopIn at={cue('word')}` props, `Pill` labels. CTA scene: `CtaPhoneDM`
   with `keyword`, `typeAt={cue('comment')}`. Cue words must exist in that scene's
   line or `cueOf` throws. Read `library/papercut/CATALOG.md` for kit props, not
   the kit source.
4. `papercut/episode.json`: comp/out, `bed` (e.g. `marimba-Am-120`), hook title
   (`lines`/`hot`/`hold`), `scenes` [[sceneId,lineId,0]...], `banners` per scene
   (hard fact the voice does not repeat), `cuts` (e.g. `tapePull`).
5. Build + check + render (sequential; concurrency 1 on this VM):
   ```bash
   cd <episode>/papercut
   python3 $PAPERCUT_LIB/papercut/stubs.py
   python3 $PAPERCUT_LIB/tools/build_vo.py     # voiceover.wav, captions.json, src/plan.json
   npx tsc --noEmit
   python3 $PAPERCUT_LIB/tools/cues.py && node $PAPERCUT_LIB/audio/render.mjs  # music+fx (needs CHROME_PATH)
   npx remotion still CompId out/still.png --frame=100 --browser-executable=$CHROME_PATH --log=error  # LOOK
   npx remotion render CompId out/<name>.mp4 --browser-executable=$CHROME_PATH --concurrency=1 --image-format=png --codec=h264 --crf=18 --x264-preset=fast --log=error
   ```
   Encode flags explicit since 2026-12-16 (was implicit preset=medium,
   `--crf=20`): `--x264-preset=fast --crf=18` — faster encode, slightly higher
   quality target; flat paper art + Instagram re-encode make slower presets
   wasted CPU (paper-reel proof same day: medium/crf18/animation vs slow/crf14
   = -22% time, -39% size, SSIM 0.994). Validate size/SSIM on the next full
   reel; revert to `--x264-preset=medium` only if file size balloons.
   **Critical:** `--concurrency=1 --image-format=png` are mandatory on this VM.
   Default JPEG capture and/or 2 parallel tabs tile the SVG-filter paper layers
   into a repeating grid in full renders (stills and short ranges can look fine,
   the video is broken - verified 2026-12-13, `--gl=angle` does not fix it).
   Always extract frames across the whole rendered MP4 and look, not just
   stills. PNG frames are ~2.5MB each and Remotion writes them to
   `$TMPDIR`: `/tmp` here is a 512MB tmpfs and fills mid-render (write error), so
   `export TMPDIR=$HOME/workspace/.tmp-pc` (short path - Chrome singleton socket
   fails on long paths) before rendering.
   Composition already mixes voice + ducked music bed + fx. Output 1080x1920
   30fps. Avoid `library/tools/render.sh` unless needed (ProRes cache = GBs,
   `--gl=angle` may need editing on Linux).
6. ffprobe + frame checks, deliver MP4 + contact sheet. Never post unasked.
   **Per-stage timing log (every run):** wrap each stage in `time` (or
   `date +%s` before/after) — build_vo, audio render, still, remotion render —
   and record seconds per stage + render ms/frame (render_s×1000/frames) +
   output MB into the run folder's `state.json` (or `timing.log` beside the
   MP4 if no state file). No timing log = no optimisation claims later.

## Limits
- Written/tested by author on macOS; Linux path above is our adaptation (proven
  for scaffold, audio render, still, full render).
- Per-episode node_modules ~484MB; reuse via `DONOR=<old episode>/papercut/node_modules`
  env when scaffolding more episodes in a series.
