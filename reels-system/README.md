# Reels System — AI Tech Instagram Channel

Full system from schedule to upload for the two AI/tech accounts.
LOCKED styles (2026-12-13 17:21 IST): @kagazparai (Hinglish) =
paper-reel; @aionpaper.daily (English) = papercut-explainer. Opus
kinetic NOT used. Each slot makes both versions of one topic.
See locked mapping at the end of this file.

## Flow

```
05:00 / 17:00 IST cron (Muse scheduled jobs ai-tech-reels-morning/evening)
  -> trend research (Instagram + X trends, primary-source verification)
  -> pipeline.py score-topics   (weighted score + 30-day dedupe)
  -> EN + Hinglish scripts 35-45s, payoff hook in first 2s, pattern
     interrupt ~3s; script scoring gate >=80 before voice (SCRIPT_SCORING.md)
  -> storyboard.json -> pipeline.py validate-storyboard (hook + asset-density gate)
  -> image assets (Antigravity CLI `agy` if installed+authenticated;
     else fallback assets — see Image generation section)
  -> voice per account -> render (EN papercut / HI paper-reel)
  -> pipeline.py qa-video       (1080x1920, duration, audio, cover, contact sheet)
  -> SEO captions caption_en.txt / caption_hi.txt (keyword first line,
     real question, 3-5 tags, no bait)
  -> SELF-RECHECK checklist (below) — all checks PASS or HOLD
  -> pipeline.py publish --self-recheck-passed   (both accounts, duplicate-guarded)
  -> pipeline.py log-topic      (30-day dedupe log)
19:00 / 07:00 publish targets. No user-approval gate (user instruction
2026-12-14): Muse rechecks itself and auto-publishes; any failed/uncertain
check = HOLD + message user. Uncertain publish = check profile, never retry.
```

Run state lives in each run folder's `state.json`
(`~/workspace/goals/ai-tech-instagram-reels-channel/files/YYYY-MM-DD-<slot>/`),
so a restarted run resumes and a published run can never post twice.

## GitHub resources evaluated (2026-12-13)

| Resource | What it does | Decision |
|---|---|---|
| [Postiz](https://github.com/gitroomhq/postiz-app) (AGPL, ~41k stars) | Self-hosted scheduler, 14+ networks incl. Instagram/X, MCP + CLI | **Future option** if we expand to many platforms. Heavy (Postgres+Redis+Temporal) and still needs our own Meta developer app + review. Not needed while Muse cron + Instagram connector cover scheduling/publishing officially. |
| [Mixpost](https://github.com/inovector/mixpost) (MIT Lite) | Laravel scheduler | Lite posts only to Facebook/X/Mastodon; Instagram needs paid Pro. Skip. |
| Official Meta Graph API via [instagram-publish](https://pypi.org/project/instagram-publish/) / [autopost-kit](https://github.com/djguan-jpg/autopost-kit) | Reels publishing create→poll→publish | Sound approach, but needs Meta app, Creator account, 60-day token refresh, public video URL. Our Instagram connector (Accounts Center) does this without app review — use that; keep Graph API as fallback. |
| [pytrends](https://github.com/GeneralMills/pytrends) | Google Trends velocity/related queries, India geo | **Optional add-on** for topic scoring signal. Unofficial API, can break; never the only source. |
| [snscrape](https://github.com/JustAnotherArchivist/snscrape) / [twscrape](https://github.com/vladkens/twscrape) / Instaloader | Scrape X/Instagram without official API | **Avoid.** Needs account cookies/rotation, breaks often, risks the channel account. Trend research uses Muse social search + web verification instead. |
| Unofficial uploaders (instagrapi-style) | Post via private Instagram API | **Avoid.** Ban risk for a brand-new channel. Official connector only. |
| [akra skill](https://github.com/ryuxdsgn/akra/blob/main/skills/akra/SKILL.md) | Faceless Shorts workflow: niche scout → script → storyboard → build → QA → approval → upload, episode states | **Adopted the pattern**: episode state machine, storyboard gate, self-recheck before upload, weekly review. |
| [youtube-agentic-ai-studio](https://github.com/raunakpatil/youtube-agentic-ai-studio) | Research→fact-check→script→voice→render→publish pipeline | Reference only; YouTube-focused, our renderers are papercut/kinetic. |

## Commands

```sh
python3 pipeline.py init-run --slot morning
python3 pipeline.py score-topics --input <run>/topics.json
python3 pipeline.py validate-storyboard --storyboard <run>/storyboard.json
python3 pipeline.py qa-video --video <run>/video_en_papercut.mp4 --cover <run>/cover_en.jpg --contact-sheet <run>/contact_en.jpg
python3 pipeline.py qa-video --video <run>/video_hi_paperreel.mp4 --cover <run>/cover_hi.jpg --contact-sheet <run>/contact_hi.jpg
python3 pipeline.py caption --hook "..." --takeaway "...?" --tags AI,TechHindi,Hinglish --out <run>/caption_en.txt
# after the strict self-recheck checklist passes for BOTH accounts:
python3 pipeline.py publish --run <run> --self-recheck-passed          # both accounts
python3 pipeline.py publish --run <run> --self-recheck-passed --dry-run # verify mapping only
python3 pipeline.py status
```

## Accounts (already exist; fresh-machine steps)

@aionpaper.daily and @kagazparai already exist as Creator accounts with
name/bio/DP set. On a fresh Muse account: link both via Meta Accounts
Center / Instagram connector (user logs in via secure flow; never ask for
password/OTP in chat), verify both professional accounts connected, and
resolve account IDs from the connector by handle — never hardcode IDs.
If recreating accounts from scratch, DP art must be regenerated in the
paper-brand style (cream/ink/yellow, account name, scissors motif) —
DP images are not in this repo.

## Voice stack status (2026-12-13)

**LOCKED 2026-12-13 18:34 IST by user: Chatterbox is the default voice**
(`voice.py --backend auto` = Chatterbox; Kokoro only as loud-WARN
fallback on failure/timeout or when voice generation would miss the
publish target). English is frozen exactly as approved
(chatterbox_en_sample.wav): Multilingual V3, exaggeration 0.7,
cfg_weight 0.5, temperature 0.8 — user: "English mat change karna,
English badiya hai." Hindi upgraded to the dedicated Hindi finetune
ResembleAI/Chatterbox-Multilingual-hi (MIT; t3_hi.safetensors 2.14GB; s3gen_v3.pt 1.06GB also downloaded but
the current loader rejects it (missing tokenizer buffers), so the
shared V3 s3gen.pt decoder + ve/conds/tokenizer are used) in
~/workspace/tools/voice/models/chatterbox-hi/, tuned exaggeration 0.65,
cfg_weight 0.3, temperature 0.7 for slower deliberate pacing; Hindi
say-text in Devanagari (English tech terms may stay Roman). Base V3 in
~/workspace/tools/voice/ (venv torch 2.6.0+cpu, model ~3.0GB in
hf-cache, venv 1.7GB). MIT license; output carries Resemble PerTh
neural watermark. Locked workflow: script lock -> generate BOTH voices
sequentially -> renders; never parallel with renders.

Samples in ~/workspace/your_files/voice_samples/ (all 48kHz mono,
mastered, TP -1.0, no clipping/long silence):
- chatterbox_en_sample.wav 4.44s, -14.5 LUFS
- chatterbox_hi_sample.wav 5.28s, -14.7 LUFS
- kokoro_en_baseline.wav 6.21s, -15.6 LUFS (10.8s wall incl. load)
- kokoro_hi_baseline.wav 7.08s, -14.7 LUFS (11.5s wall incl. load)
Note Chatterbox delivery is much faster-paced than Kokoro on the same
lines (4.4s vs 6.2s EN); pacing may need adjustment if locked.

Measured Chatterbox timing (CPU, 4 threads, sequential):
EN load 71s + generate 130s for 4.4s audio (RTF ~29.5), peak RSS 5.52GB.
HI load 43s + generate 152s for 5.1s audio (RTF ~29.8), peak RSS 5.45GB,
215.6s total via voice.py incl. mastering.
Extrapolated 40s reel voice: ~20min generation per language, ~41min for
both versions incl. loads. That fits the 2h slot ONLY if both voices are
generated right after script lock, before renders, with nothing heavy in
parallel (research/storyboard ~30m + voice ~41m + renders 34-45m +
QA/captions = ~105-120m). Any delay/contention -> Kokoro fallback
(~1min total). Never run Chatterbox alongside renders (5.5GB peak RSS
on a 7.8GB VM).

## LOCKED style mapping (user correction 2026-12-13 17:21 IST)

- @kagazparai (Hinglish) = **paper-reel** (box mascot, stamps, word-by-word
  paper captions). Skill: `~/workspace/custom-skills/paper-reel/SKILL.md`
- @aionpaper.daily (English) = **papercut-explainer** (layered cut-paper,
  Remotion; `--concurrency=1 --image-format=png`, short TMPDIR).
  Skill: `~/workspace/custom-skills/papercut-explainer/SKILL.md`
- Opus kinetic is NOT used for these accounts (2026-12-13 kinetic evening
  reel rejected on style, never publish it).

Each cron slot (05:00/17:00 IST, publish targets 07:00/19:00) produces
BOTH versions of one researched topic: shared trend research (IG+X),
primary-source verification, scoring/dedupe and storyboard core;
separate script, voice, render, caption, cover, QA and self-recheck per
account. Run files: `video_en_papercut.mp4`, `video_hi_paperreel.mp4`,
`cover_en.jpg`, `cover_hi.jpg`, `caption_en.txt`, `caption_hi.txt`.
Renders sequential (RAM-tight); papercut is the long pole, start early.

## Image generation — Antigravity CLI (user-approved route, 2026-12-13)

User instruction: "Image generation ke liye tum Antigravity CLI use kar
sakte ho." The user explicitly approved installation on 2026-12-13.
Status: **installed and authenticated** (verified 2026-12-14, headless
test image generated and visually checked). On a fresh machine sign-in is
still required once. Antigravity CLI **1.5.30** is at
`~/workspace/tools/antigravity/agy` (not on PATH). The official
installer was downloaded and inspected first; it supports `--dir`, but
its final native `agy install` handoff configures shell paths/settings,
so that handoff was not run. Instead, the installer's own manifest and
SHA-512 verification steps were followed to place only the verified
binary in the workspace. No shell profiles were created or edited.
`agy --version`, `agy --help` and `agy login --status` pass once signed
in. Sign-in: start `agy login --no-browser` only when the user is ready
to complete Google sign-in immediately (OAuth URL expires; never reuse an
old one, never ask for codes in chat — user completes it via secure flow).
**Where generated images land (learned 2026-12-14, do not repeat the
morning mistake):** headless `agy -p` writes image artifacts under
`~/.gemini/antigravity-cli/brain/<session-id>/`, NOT the working
directory. After generating, find the newest image there
(`ls -t ~/.gemini/antigravity-cli/brain/*/ | head`), copy it into
`<run>/assets/`, verify dimensions/style, and record prompt + source path
in research.md. An attempt that "returned no file" usually means the file
is in that brain folder. Quota guard stands: max 2 images/account/slot.

Verified from official Google sources (antigravity.google/docs,
checked 2026-12-13):
- CLI binary is `agy`. Official Linux/macOS install:
  `curl -fsSL https://antigravity.google/cli/install.sh | bash`
  (default binary location `~/.local/bin/agy`; inspected script also
  supports `-d/--dir <path>`). It downloads a platform manifest and
  payload from Google infrastructure, verifies SHA-512, extracts the
  single `antigravity` binary as `agy`, then invokes
  `agy install [--dir <path>]` to configure environment paths and shell
  settings. On this VM, use the full workspace path above and do not
  run `agy install` unless shell-profile changes are explicitly
  approved.
- Auth: `agy login --no-browser` prints a Google OAuth URL and waits
  for the authorization code/full callback URL; `agy login --status`
  checks cached auth. Headless mode uses cached credentials after
  sign-in. The user must do the Google sign-in themselves; never ask
  for password/API key in chat, never paste sign-in codes into chat.
- Headless: `agy -p "<prompt>"` (aliases --print/--prompt), output
  formats text/json/stream-json. Never use
  `--dangerously-skip-permissions` in scheduled runs.
- Image model: Antigravity platform image generation is Nano Banana
  family (official blog: Nano Banana 3 in Antigravity, 8 Dec 2026).
  Third-party reports (Aug-Dec 2026) say a built-in `generate_image`
  tool works headlessly after sign-in. VERIFIED on this system
  2026-12-14: test image generated (cut-paper robot, 756x1344, 9:16)
  and found under ~/.gemini/antigravity-cli/brain/<session-id>/.
  Aspect ratio is a tool field per reports;
  request 9:16 and verify actual dimensions, crop/pad locally.
- Cost/quota: free tier exists; Google AI Pro/Ultra raise limits;
  rate limits and AI-credit pools vary by plan/task. Exact image
  quota unverified — budget max 2 generated images per account per
  slot (cover + 1 backdrop/prop), reuse across EN/HI where style
  allows, and check `/usage` after sign-in. Commercial-use terms for
  generated images were not verified from official terms; re-check
  before monetized use.

Image step in every slot (after storyboard validation, before voice):
1. If `agy` is installed AND authenticated: generate per-account
   assets (EN papercut: layered cut-paper backdrop/cover art; HI
   paper-reel: paper-texture scene/prop art). Prompt rules: cut-paper
   style, cream paper + ink + one yellow accent, NO text/letters in
   the image (all text added locally), no real-person likeness, no
   logos. Save to `<run>/assets/`, record prompt + date + tool output
   path in research.md, verify dimensions with ffprobe/file.
2. Fallback (whenever agy is missing/unauthenticated/errors/off-style):
   papercut's bundled backdrops, paper-reel
   paper assets, studio assets, and locally composed covers
   (PIL/ffmpeg, DP style). The reel must never block on Antigravity.
3. QA contact sheet must include the generated/fallback asset frames;
   reject watermarked, text-garbled or off-style images and fall back.

## Agent skills (script / storyboard / SEO, added 2026-12-13)

Customized from existing MIT GitHub agent skills
(social-media-skills/skills by Frank Heijdenrijk; iart-ai/
explainer-video-skills), attribution in each file:
- `~/workspace/custom-skills/reel-script-writer/SKILL.md` (WATCH)
- `~/workspace/custom-skills/reel-storyboard/SKILL.md` (SCENE)
- `~/workspace/custom-skills/reel-seo/SKILL.md` (MATCH)
Production runs must read and follow these at script, storyboard
and caption stages respectively.

## Hook rule (user-approved 2026-12-13 21:03 IST)
First-reel data: ~half of viewers left within 3 seconds on both accounts. From 2026-12-14: first 2s = payoff visual + large hook text (no intro/brand opening); ~3s pattern interrupt; visual change every 3-4s; end real question or loop. Script hook payoff-first (keyword in first 5s); storyboard scene 1 = payoff+hook text, ~3s scene = pattern interrupt; validator/QA checks both.

## Carousel system (added 2026-12-13, user-approved)
`carousel/render.mjs` + `carousel/tokens.json`: paper-brand 1080x1350
carousel renderer (spec JSON -> PNG slides, QA lint, cover A/B, contact
sheet, alt text). Skill: ~/workspace/custom-skills/carousel-designer/.
Proof: goals/ai-tech-instagram-reels-channel/files/carousel-proof/.
Additive only; reels workflow/schedules/voices unchanged.
Carousel daily schedule live 2026-12-13: cron ai-tech-carousel-daily,
produce 12:00 PM IST, publish 1:00 PM IST both accounts, self-recheck
auto-publish (no user-approval gate), day-by-day improvement loop
(performance + improvement logs in goal hidden_files).
**Publish directly at 13:00 — do NOT use Instagram scheduling:** the
connector's scheduled-post route returned HTTP 403 on 2026-12-14 and the
carousel went out ~23 min late. Produce by ~12:45, self-recheck, then
publish immediately at/around 13:00. Proof v2 published 2026-12-13:
EN https://www.instagram.com/p/Dg5YPPtExd1/ HI https://www.instagram.com/p/Dg5YXN3E6SM/

## Self-recheck + auto-publish (user instruction 2026-12-14 00:50 IST)
"Tum khud recheck karke approve kar diya karo" — this REPLACES the
user-approval gate for scheduled daily content (morning/evening reels +
1 PM carousel, both accounts). Muse self-rechecks and publishes without
waiting for user approval. Strict checklist, ALL must PASS before publish:
facts verified vs primary source, no invented claims; correct
account/style/language mapping (EN papercut @aionpaper.daily, Hinglish
paper-reel @kagazparai, carousel paper-brand); hook rule for reels
(payoff first 2s, pattern interrupt ~3s); voice correct (Chatterbox EN
unchanged / Hindi v2, or noted Kokoro fallback); QA lint pass
(dimensions, duration, audio levels, cover / carousel overflow+contrast);
caption SEO + no engagement bait/comment-keyword; contact
sheet/frames visually checked; topic not duplicate (30-day log).
Any check fails/uncertain: fix within slot and recheck, else HOLD publish
and message user with reason — never publish failing content. Uncertain
publish outcome: check profile before any retry, never blind-retry.
After publishing, report to user with live links, preview files, and what
was checked.

## Reels upgrade (user feedback 2026-12-14 09:10 IST)
- Topic diversity: 8-pillar rotation, morning/evening pillars
  differ, no same-company/model-news back-to-back, diversity
  bonus/penalty vs last 7 days in topic scoring, pillar in topic log.
- Script scoring gate: SCRIPT_SCORING.md in this folder (/100,
  >=80 proceed / 65-79 revise / <65 rewrite, both languages,
  before voice, script_score.md in run folder, one-revision guard).
- Reference patterns: reference_patterns.md in this folder; script
  cites pattern followed; updated from own performance data.
- Asset density: every scene >=1 named visual asset beyond
  text/background; cover+payoff richest; checked in storyboard
  improvement pass and publish self-recheck. Antigravity authenticated
  and headless image generation verified 2026-12-14; images land in
  ~/.gemini/antigravity-cli/brain/<session-id>/ (copy to run assets).
  Local fallback remains mandatory; quota guard max 2 images/account/slot.
- Reels daily improvement loop: previous insights ->
  goal hidden_files/reels_performance_log.jsonl -> one improvement
  + hypothesis in reels_improvement_log.md -> Sunday summary.

## GitHub-repo content (2026-12-14)
Daily at least one reel slot is a GitHub-repo reel (other slot different
pillar); carousels run repo listicles 2-3x/week in rotation. Verify stars/
license/activity on the repo page, never invent; prefer MIT/Apache +
maintained; no scraper/ban-risk tools; 30-day repo dedupe with owner/repo
in topic log. Script pattern: hook result+free, problem, repo reveal,
3 features with proof visuals, honesty catch, who-it's-for, question CTA.
