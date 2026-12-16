# Muse Insta Automation

Complete end-to-end Instagram AI/tech content system for Muse: two accounts,
twice-daily reels + daily carousel, script scoring, locked voices, hook rule,
daily improvement loops, self-recheck auto-publish.

Clone this repo into a fresh Muse account, follow the bootstrap below (or paste
[BOOTSTRAP_PROMPT.md](BOOTSTRAP_PROMPT.md) to Muse), and the same system
continues running with the same schedules.

## What runs every day (Asia/Kolkata)

| Production | Publish | What |
|---|---|---|
| 05:00 | 07:00 | Morning reel, both accounts (varied pillar) |
| 12:00 | 13:00 | Carousel, both accounts (paper-brand) |
| 17:00 | 19:00 | Evening reel, both accounts (GitHub trending repos format) |

Accounts (locked mapping, never swap):
- **@aionpaper.daily** (English) = papercut-explainer style
- **@kagazparai** (Hinglish) = paper-reel style

Full rules: [LOCKED_RULES.md](LOCKED_RULES.md). Channel plan:
[channel/CHANNEL_PLAN.md](channel/CHANNEL_PLAN.md).

## Repo layout

- `skills/` — 6 custom Muse skills (paper-reel, papercut-explainer,
  reel-script-writer, reel-storyboard, reel-seo, carousel-designer)
- `reels-system/` — pipeline.py, voice.py, carousel renderer, script scoring
  rubric, reference patterns, templates
- `channel/` — channel plan
- `schedules/` — exact cron job definitions to recreate
- `state/` — topic log (dedupe continuity), performance + improvement logs
- `setup.sh` — idempotent installer for files/clones (inspect before running)

## Bootstrap on a fresh Muse account

Prereqs: Node 20+, Python 3.12, ffmpeg, git, ~12 GB free disk, 8 GB RAM
(renders/voice run sequentially, never in parallel).

1. **Clone this repo** and run `./setup.sh` (or do its steps manually). It:
   - copies `skills/*` to `~/workspace/custom-skills/`
   - copies `reels-system/` to `~/workspace/tools/reels-system/`
   - clones the two style engines into `~/workspace/tools/video-studio/repos/`:
     - https://github.com/haiderfarooq3/paper-reel (MIT)
     - https://github.com/0xS4N4TG/papercut-explainer (MIT; uses Remotion —
       source-available license, free for individuals/small teams, paid above
       threshold — re-check before heavy commercial use)
   - creates the goal workspace `~/workspace/goals/ai-tech-instagram-reels-channel/`
     with `files/CHANNEL_PLAN.md` and `hidden_files/` state logs from `state/`
2. **Install engine deps**: `npm install` in paper-reel; papercut episodes
   scaffold via its `new_episode.sh` (per-episode node_modules ~484MB,
   reuse with `DONOR=`; render MUST use `--concurrency=1
   --image-format=png`, short-path `TMPDIR=~/workspace/.tmp-pc`, and
   `--browser-executable` pointing at the chrome-headless-shell that
   setup.sh installed under `~/.cache/puppeteer/` — resolve the version
   dir dynamically, never hardcode it). setup.sh also downloads the
   carousel OFL fonts (Anton/Bebas Neue/Archivo/Noto Sans Devanagari)
   to `~/workspace/tools/assets/fonts/` and installs playwright-core +
   chrome-headless-shell for the carousel renderer.
3. **Voices** (built-in TTS primary from 2026-12-16, user instruction
   superseding the Chatterbox lock): `voice.py --backend auto` = Muse
   built-in TTS (/opt/hatch/bin/tts, no setup/account needed; ONE voice both accounts, user-chosen 2026-12-16: Burnished Trophy
   `avocado_v2:atlas` EN+HI, speed 110, ~15 s/script).
   Fallbacks below are optional resilience; install only if wanted:
   - Kokoro fallback (~340 MB): `kokoro-v1.0.onnx` + `voices-v1.0.bin` from
     https://github.com/thewh1teagle/kokoro-onnx releases into
     `~/workspace/tools/kokoro/`; `pip install kokoro-onnx soundfile`.
     EN voice `am_onyx`, HI voice `hm_omega`.
   - Chatterbox default voice: clone https://github.com/resemble-ai/chatterbox
     (MIT) into `~/workspace/tools/voice/chatterbox`, copy
     `reels-system/voice/gen_sample.py` to `~/workspace/tools/voice/`, then
     exact venv commands (CPU-only, known-good):
     ```bash
     python3 -m venv ~/workspace/tools/voice/venv
     ~/workspace/tools/voice/venv/bin/pip install --upgrade pip
     ~/workspace/tools/voice/venv/bin/pip install torch==2.6.0 torchaudio==2.6.0 \
       --index-url https://download.pytorch.org/whl/cpu
     ~/workspace/tools/voice/venv/bin/pip install -e ~/workspace/tools/voice/chatterbox
     ~/workspace/tools/voice/venv/bin/pip install soundfile librosa
     ```
     Verify: `~/workspace/tools/voice/venv/bin/python -c "import torch, chatterbox; print(torch.__version__)"`.
     Models from Hugging Face (ResembleAI):
     - English: Chatterbox Multilingual V3 (~3.0 GB) →
       `~/workspace/tools/voice/models/chatterbox-mtl-v3/`
       Settings frozen: exaggeration 0.7, cfg 0.5, temperature 0.8.
     - Hindi: `ResembleAI/Chatterbox-Multilingual-hi` (MIT;
       `t3_hi.safetensors` 2.14 GB) →
       `~/workspace/tools/voice/models/chatterbox-hi/` (shared V3 `s3gen.pt`,
       `ve.pt`, `conds.pt`, tokenizer files alongside).
       Settings: exaggeration 0.65, cfg 0.3, temperature 0.7.
     Chatterbox output carries Resemble's PerTh watermark. Generation is slow
     on CPU (~20 min per 40 s reel per language, ~5.5 GB peak RAM) — voices
     first, renders after, never parallel. Kokoro is the timed fallback.
4. **Art stack (no Antigravity dependency, 2026-12-14)**: PRIMARY hero art
   = Muse native `media.generate_image` (verified poster quality, textless,
   mascot bible, subject in lower half, empty cream top for headline, view
   before use, max ~2-3 per carousel/reel) + local SVG library
   `reels-system/art/svg/` (mascot poses/props/scenes, renderer supports
   .svg) + CSS devices + Pillow padding. Full doc:
   `reels-system/art/README.md`. Antigravity below is OPTIONAL only when
   quota returns — never block/wait on it.
   **Antigravity CLI** (optional image assets): install from
   https://antigravity.google/cli/install.sh to `~/workspace/tools/antigravity/agy`,
   sign in once with Google OAuth (user completes it via secure flow; never
   paste codes in chat; start `agy login --no-browser` only when the user
   is ready immediately — OAuth URLs expire). Headless: `agy -p "<prompt>"`,
   max 2 images/account/slot, cut-paper style, no text/logos in image.
   **Generated images are saved under
   `~/.gemini/antigravity-cli/brain/<session-id>/`, not the working
   directory** — after each generation, copy the newest image from there
   into the run's `assets/` folder and verify dimensions/style. If
   unavailable, local assets fallback — production never blocks on it.
5. **Instagram accounts**: link @aionpaper.daily and @kagazparai through
   Muse's Instagram connector (Accounts Center). Login/password/OTP are done
   by the user via secure flow — never in chat. Verify both professional
   accounts are connected and resolve their account IDs from the connector
   by handle (never hardcode IDs). Accounts already exist with name/bio/DP;
   DP images are not in this repo — only regenerate (paper-brand style) if
   recreating accounts from scratch.
6. **Create the goal first, then schedules**: create the goal/tracked item
   `ai-tech-instagram-reels-channel` (the cron owner must exist before the
   jobs), then create the three cron jobs exactly as in
   `schedules/` (same ids, bodies, daily times, timezone Asia/Kolkata,
   owner goal `ai-tech-instagram-reels-channel`). Replace
   `<your-main-chat-id>` with the delivery chat. See
   [schedules/README.md](schedules/README.md).
7. **First-run verification checklist** (all must pass before first slot):
   - `pipeline.py --help`, `voice.py --help`, `bash -n setup.sh`,
     `node --check reels-system/carousel/render.mjs` clean
   - fonts present in `~/workspace/tools/assets/fonts/` (4 TTFs);
     chrome-headless-shell present under `~/.cache/puppeteer/`
   - one Kokoro + one Chatterbox sample per language, levels sane
     (~-14 LUFS, no clipping); EN settings frozen 0.7/0.5/0.8
   - one short test render per style (papercut concurrency=1/PNG),
     frames checked across the whole clip
   - carousel renderer test spec -> slides + contact sheet, QA lint PASS
   - `pipeline.py publish --run <test-run> --self-recheck-passed --dry-run`
     resolves BOTH accounts by handle correctly
   - Muse native hero art test image viewed/verified textless + SVG
     library renders in carousel spec (Antigravity only if quota available)
   - topic/performance logs present in goal hidden_files; schedules
     read-back verified (05:00/12:00/17:00 Asia/Kolkata)
   Then let the next slot run. Carousel note: publish DIRECTLY at 13:00 —
   Instagram scheduling via connector returns HTTP 403.

## Security

No passwords, tokens, OTPs, emails or personal data in this repo. Accounts are
referenced by handle only. Model binaries, rendered media and caches are
gitignored — download models from the sources above.

License: MIT (see [LICENSE](LICENSE)); third-party notes in
[ATTRIBUTIONS.md](ATTRIBUTIONS.md).

## Keeping this repo current
Standing rule (2026-12-14): every improvement to the live system — daily
improvement-loop changes, skill/rule/schedule/pipeline/design changes, and
the state logs — is synced back to this repo after publishing (secret-scan,
commit, push, verify). Repo sync never blocks a publish; failures are
reported and retried next run. See LOCKED_RULES.md "Repo sync".

## Growth + profile systems (2026-12-14)
- `channel/GROWTH_PLAN_1M.md` — 1M+ unique-viewer reach goal + 1K followers/week system, share-trigger/loop/follow-reason endings, Sunday dashboard + decision rules.
- `channel/PROFILE_SEO.md` — profile SEO/logo system (name-field keywords, bio formula, sister-account links, highlights/pinned plan).
- `reels-system/SCRIPT_SCORING_AVATAR.md` — avatar-reel script scoring gate (reels gate: `reels-system/SCRIPT_SCORING.md`).

## REPO SYNC — STRENGTHENED RULE (user 2026-12-14 15:04 IST: "jo hamara GitHub repo hai usme bhi changes kiya karo, tumhare mein jo jo karte ho vo")
EVERY system change syncs to the GitHub repo the SAME DAY — not only after publish. Covers: skills, schedules/cron bodies, design/carousel rules, script scoring, growth/SEO/profile systems, pipeline/render code, locked rules, channel plan, state logs — including changes made in main chat outside scheduled runs. Whoever makes the change syncs it (or hands it to the next run with a clear note). Secret-scan first (no passwords/tokens/OTPs/email/DOB/account IDs; generic placeholders; no media/models/node_modules). Push via GitHub connector snapshot, verify remote, report commit SHA or failure. Sync NEVER blocks/delays a publish; on failure retry next run/day and say so in the report.

## Overnight v2 tools (2026-12-16, waves 2–6)
- `channel/CHANNEL_PLAN.md` "OVERNIGHT v2 TOOLS" — script scoring v2, caption alignment (HI no-prompt default + sanity gate + `--per-line`, wave 5), metrics v2, QA v2, encode settings, carousel format families, 30-SVG art library. Cron bodies wired to v2 2026-12-16 (user approved); locked styles/voice unchanged.
- `reels-system/README.md` "Overnight v2 tool pointers" — commands for `align_captions.py`, `pipeline.py qa-video`, `metrics.py`.
- Carousel families v7 (wave 6A): `split-screen` (myth-vs-sach) + `ticket-receipt` implemented in `reels-system/carousel/render.mjs` + `tokens.json` v6; documented in `skills/carousel-designer/SKILL.md` "FORMAT FAMILIES v7".
- Waves 7–8 (2026-12-16): carousel families v8 — `diary` (spiral-bound journal) + `before-after` (grey→vivid transformation slider) implemented, 9 families total, `tokens.json` v7, missing-art FATAL pre-Chrome (`skills/carousel-designer/SKILL.md` "FORMAT FAMILIES v8"); `pipeline.py qa-video` measured motion gate (wave 7A, WARN-only: <50% motion frames or >1.5s flat = WARN, never blocks publish yet); paper-reel kit idle-life motion (wave 8B, components breathe by default, proof 65.8%→98.7% motion frames, `skills/paper-reel/SKILL.md`). `channel/CHANNEL_PLAN.md` + `reels-system/README.md` updated to match.
- Wave 9 + v2 cron wiring (2026-12-16, user approved 07:08 IST): carousel `timeline-story` implemented (10/10 families, tokens v8, `skills/carousel-designer/SKILL.md` FORMAT FAMILIES v9); CC0 SFX subset vendored live (27 wyzowl/sfx-kit WAV, 2,602,152 bytes + LICENSE in `reels-system/art/sfx/`, manifest vendored — WAVs excluded from UTF-8 snapshot, re-vendor instructions in that README); all three cron bodies (`schedules/`) carry V2 TOOLS WIRED sections: metrics.py register/due/upsert/dashboard, align_captions.py step (reels), QA v2 qa-video + motion WARN, script scoring v2 lanes, encode settings, 30-SVG art library, SFX cue mixing rule. Schedules unchanged (05:00/12:00/17:00 IST).
