# Reels System — AI Tech Instagram Channel

Full system from schedule to upload for the two AI/tech accounts.
LOCKED styles (2026-12-13 17:21 IST): @kagazparai (Hinglish) =
paper-reel; @aionpaper.daily (English) = papercut-explainer. Opus
kinetic is BANNED on these accounts. Each slot makes a DIFFERENT topic
and design per account (alag-topics rule, 2026-12-14; see end of file).
Publishing is self-recheck + auto-publish (2026-12-14), NOT user
approval per post.
See locked mapping at the end of this file.

## Flow

```
05:00 / 17:00 IST cron (Muse scheduled jobs ai-tech-reels-morning/evening)
  -> trend research (Instagram + X trends, primary-source verification)
  -> pipeline.py score-topics   (weighted score + 30-day dedupe)
  -> Hinglish script 35-45s, hook in first 2s
  -> storyboard.json -> pipeline.py validate-storyboard (improvement gate)
  -> image assets (Antigravity CLI `agy` if installed+authenticated;
     else fallback assets — see Image generation section)
  -> voice per account -> render (EN papercut / HI paper-reel)
  -> pipeline.py qa-video       (1080x1920, duration, audio, cover, contact sheet)
  -> caption (hook + takeaway + share-trigger + comment CTA + follow-reason, 3-5 tags, no fake bait)
  -> SELF-RECHECK gate (strict checklist below; all PASS or HOLD + report)
  -> publish via Instagram connector (duplicate-guarded)
  -> log topic (30-day dedupe) + metrics.py register (pending metrics row)
19:00 / 07:00 publish targets. Self-recheck fail/doubt = hold, never post.
Uncertain publish = check profile first, never blind-retry.
NOTE: pipeline.py still encodes the pre-2026-12-14 model (per-slot style
incl. banned opus-kinetic, single topic, --approved-by-user gate) — do
not use its publish/approval path; the locked process is CHANNEL_PLAN.md
+ this file until pipeline.py is rewritten (wave-1 audit P0).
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
| [akra skill](https://github.com/ryuxdsgn/akra/blob/main/skills/akra/SKILL.md) | Faceless Shorts workflow: niche scout → script → storyboard → build → QA → approval → upload, episode states | **Adopted the pattern**: episode state machine, storyboard gate, weekly review. (Its approval-before-upload step is superseded here by self-recheck, 2026-12-14.) |
| [youtube-agentic-ai-studio](https://github.com/raunakpatil/youtube-agentic-ai-studio) | Research→fact-check→script→voice→render→publish pipeline | Reference only; YouTube-focused, our renderers are papercut-explainer (EN) / paper-reel (HI). |

## Commands

```sh
python3 pipeline.py init-run --slot morning
python3 pipeline.py score-topics --input <run>/topics.json
python3 pipeline.py validate-storyboard --storyboard <run>/storyboard.json
python3 pipeline.py qa-video --video <run>/video.mp4 --cover <run>/cover.jpg --contact-sheet <run>/contact.jpg
python3 pipeline.py caption --hook "..." --takeaway "...?" --tags AI,TechHindi,Hinglish --out <run>/caption.txt
# pipeline.py publish is LEGACY (user-approval gate, superseded 2026-12-14
# by self-recheck + auto-publish via the Instagram connector) — do not use.
python3 metrics.py register --url <live-url> --kind reel --account <acct> \
    --date <YYYY-MM-DD> --slot morning|evening --published-at <ISO+05:30> --from-runs
python3 metrics.py due        # 24h/72h/7d checkpoint checks due now
python3 metrics.py dashboard  # Sunday markdown dashboard
python3 pipeline.py status
```

## Still pending (user side)

Accounts are live and linked (2026-12-13); signup/Creator/linking are
done. Remaining manual items are tracked in CHANNEL_PLAN.md (name
fields, category, highlights/pinned posts).

## Voice stack status (updated 2026-12-16)

**PRIMARY from 2026-12-16 morning run, user instruction 2026-12-16
00:19 IST ("tumhara built-in text to speech use karo kal se"),
superseding the Chatterbox lock below: Muse built-in TTS**
(`voice.py --backend auto` = builtin via /opt/hatch/bin/tts; ONE voice both accounts, user-chosen 2026-12-16: Burnished Trophy
avocado_v2:atlas (masculine British enthusiastic) EN+HI, speed 110;
~12-15s generation per reel script, negligible RAM; Hindi Devanagari
say-text, tech terms Roman, numbers as spoken words; fallback chain
builtin -> Chatterbox -> Kokoro with loud WARN). Samples:
builtin_tts_en_sample.mp3 / builtin_tts_hi_sample.mp3 in
~/workspace/your_files/voice_samples/ (tested + transcribe-back
verified 2026-12-16). Voice checkpoints shrink: both voices done
~5min after script lock; renders start ~40min earlier than the
Chatterbox era.

Former lock (2026-12-13 18:34 IST, now first fallback only):
Chatterbox default, English frozen exactly as approved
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
(Superseded 2026-12-14 by alag topics/design per account — see end of
file.) Shared trend research (IG+X) and primary-source verification;
separate topic selection, script, voice, render, caption, cover, QA and
self-recheck per account. Run files: `video_en_papercut.mp4`, `video_hi_paperreel.mp4`,
`cover_en.jpg`, `cover_hi.jpg`, `caption_en.txt`, `caption_hi.txt`.
Renders sequential (RAM-tight); papercut is the long pole, start early.

## Image generation — Antigravity CLI (user-approved route, 2026-12-13)

User instruction: "Image generation ke liye tum Antigravity CLI use kar
sakte ho." The user explicitly approved installation on 2026-12-13.
Status on this VM: **installed, authentication pending, no test image
yet**. Antigravity CLI **1.5.30** is at
`~/workspace/tools/antigravity/agy` (not on PATH). The official
installer was downloaded and inspected first; it supports `--dir`, but
its final native `agy install` handoff configures shell paths/settings,
so that handoff was not run. Instead, the installer's own manifest and
SHA-512 verification steps were followed to place only the verified
binary in the workspace. No shell profiles were created or edited.
`agy --version` and `agy --help` pass. `agy login --status` reports
not signed in; `agy login --no-browser` was started and produced a
Google OAuth URL, but that attempt timed out after 5 minutes waiting
for the authorization code/full callback URL, so its URL must not be
reused. Restart `agy login --no-browser` only when the user is ready
to complete Google sign-in immediately. Workflow remains on fallback
until auth completes
and a headless test image passes; do not claim Antigravity images yet.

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
  tool works headlessly after sign-in and returns an artifact file
  path; older reports conflict (hangs/no tool). Treat headless image
  generation as UNVERIFIED for this VM until our own test image is
  generated and checked. Aspect ratio is a tool field per reports;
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
2. Fallback (current state): papercut's bundled backdrops, paper-reel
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
Additive only; reels workflow/schedules/voices unchanged. Daily carousel
schedule pending user proof review + slot decision (proposed 12:00 produce
/ 13:00 publish IST).
Carousel daily schedule live 2026-12-13: cron ai-tech-carousel-daily,
produce 12:00 PM IST, publish target 1:00 PM IST both accounts,
self-recheck gate before publish (direct publish; connector scheduling
returns 403), day-by-day improvement loop (performance +
improvement logs in goal hidden_files). Proof v2 published 2026-12-13:
EN https://www.instagram.com/p/Dg5YPPtExd1/ HI https://www.instagram.com/p/Dg5YXN3E6SM/

## Self-recheck + auto-publish (user instruction 2026-12-14 00:50 IST)
"Tum khud recheck karke approve kar diya karo" — this REPLACES the
user-approval gate for scheduled daily content (morning/evening reels +
1 PM carousel, both accounts). Muse self-rechecks and publishes without
waiting for user approval. Strict checklist, ALL must PASS before publish:
facts verified vs primary source, no invented claims; correct
account/style/language mapping (EN papercut @aionpaper.daily, Hinglish
paper-reel @kagazparai, carousel per-account format/palette); hook rule
for reels (payoff first 2s, pattern interrupt ~3s); voice correct
(Muse built-in TTS atlas both accounts from 2026-12-16, or noted
Chatterbox/Kokoro fallback); QA lint pass
(dimensions, duration, audio levels, cover / carousel overflow+contrast);
caption SEO + genuine comment CTA (question, or keyword only with the
link really delivered in caption) + no fake bait; contact
sheet/frames visually checked; topic not duplicate (30-day log).
Any check fails/uncertain: fix within slot and recheck, else HOLD publish
and message user with reason — never publish failing content. Uncertain
publish outcome: check profile before any retry, never blind-retry.
After publishing, report to user with live links, preview files, and what
was checked. Earlier approval-gate lines above are superseded by this.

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
  improvement pass and publish self-recheck. Antigravity verified
  authenticated 2026-12-14 (agy login --status OK); headless image
  attempt that morning returned no file, so local fallback remains
  mandatory and quota guard max 2 images/account/slot stands.
- Reels daily improvement loop: previous insights ->
  goal hidden_files/reels_performance_v2.jsonl via metrics.py (below) ->
  one improvement + hypothesis in reels_improvement_log.md -> Sunday
  dashboard. (v1 *_performance_log.jsonl files are kept read-only
  history; do not append to them.)

## GitHub-repo content (2026-12-14)
Daily at least one reel slot is a GitHub-repo reel (other slot different
pillar); carousels run repo listicles 2-3x/week in rotation. Verify stars/
license/activity on the repo page, never invent; prefer MIT/Apache +
maintained; no scraper/ban-risk tools; 30-day repo dedupe with owner/repo
in topic log. Script pattern: hook result+free, problem, repo reveal,
3 features with proof visuals, honesty catch, who-it's-for, question CTA.

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Supersedes "both versions of one topic" above. Each slot: different topic and
different design per account (EN global/papercut/Anton, HI desi/paper-reel/
Baloo 2; evening trending repos both accounts, different repos; carousel
different topic+palette+cover per account). Shared scan, separate
selection/scoring/scripts/storyboards/SEO, per-account dedupe/logging/
improvement. All other locked rules unchanged.

## Timing checkpoints + restart resilience (.done markers)

Why: 3 of the first 6 slots slipped because a runtime restart killed a
long sequential step (voice/render/publish) and the run redid or waited
on work that was already finished (wave-1 audit, 2026-12-16). Rules:

Checkpoint budget per reel slot (built-in TTS era; T = publish target
07:00/19:00 IST, production starts T-2h):
- Topic bank pre-picked the night before where possible (evening repo
  shortlist especially); morning slot may be fully pre-produced overnight
  with only a fact recheck in the morning (done 2026-12-16, biggest
  de-risker for the 5 AM slot).
- T-95m: scripts + script scores + storyboards locked (both accounts).
- T-90m: both voices done (~15s each built-in TTS; fallback chain noted
  in report if used).
- T-90m: papercut render starts immediately (long pole); paper-reel
  render next; renders sequential, never parallel with heavy work.
- While renders run: captions/SEO, covers, QA contact sheets.
- T-20m: publish-ready buffer (QA + self-recheck complete).
- T-30m escalation: if only one account is ready, publish it first
  (ready-first rule, user 2026-12-14) and the other follows the same
  slot; never hold a ready reel for a late one. Warn early with a
  revised time if the slot will slip.

.done-marker protocol (every long step, per account):
1. Write output to a temp name in the run folder, then rename atomically
   to the final name (a restart mid-write never leaves a truncated
   "final" file).
2. Immediately write `<step>.done` next to it containing: step name,
   account, finished_at (IST ISO), output filename, byte size, sha256.
   Steps: script, storyboard, voice_en, voice_hi, render_en, render_hi,
   cover_en, cover_hi, qa, caption_en, caption_hi, publish_en,
   publish_hi.
3. On resume (restart, retry, or a later run picking up the folder):
   check markers first. A step with a .done whose sha256 still matches
   is NEVER redone — especially voice and render. A marker whose file is
   missing/hash-mismatched means redo that step only.
4. state.json keeps a `history` list: append {checkpoint, at_ist, note}
   at each checkpoint above (never overwrite history) so timing
   forensics do not depend on file mtimes.
5. Publish step: before any publish/retry, verify the post is not
   already live on the profile (uncertain outcome = check, never
   blind-retry); after publish, write publish_<acct>.done with the live
   URL and register the metrics pending row (below).
6. Carousel slot (12:00 produce / 13:00 publish): same markers per
   account (spec, slides, cover, qa, caption, publish); direct publish
   only (connector scheduling 403s).

## Metrics v2 (metrics.py, added 2026-12-16)

File: goal `hidden_files/reels_performance_v2.jsonl` — one row per
(url, checkpoint), checkpoint 24h/72h/7d checked at fixed ages after
publish (+-2h; off-window rows flagged, real age_hours kept). Reels and
carousels share the file (`kind` field). v1 logs migrated 2026-12-16
(22 rows -> 16 posts: 12 measured + 4 pending; placeholder/metrics
duplicates merged, repo/score/hook/CTA joined from run folders,
originals kept untouched). Migrated rows are `checkpoint_source:
legacy_bucket` (checked at varying ages, bucketed to nearest checkpoint)
and do NOT satisfy a fixed-age checkpoint — `metrics.py due` will still
ask for the real 24h/72h/7d checks, which upsert over them.

Workflow:
- At publish: `metrics.py register --url ... --published-at <actual IST>
  --from-runs` (pending row; joins script_score/hook/CTA/voice).
- At each checkpoint: read insights via the connector, then
  `metrics.py upsert --url ... --checkpoint 24h --views ... --viewers
  ... --shares ... --saves ...` (unspecified fields keep stored values).
  Derived rates are computed by the tool: sends/reach, saves/reach,
  likes/reach, follows/reach, watch_ratio (avg_watch/duration);
  reach = viewers, sends = shares.
- Sunday: `metrics.py dashboard --week-end <Sunday>` — per-account
  medians, previous-week comparison, CHANNEL_PLAN decision flags
  (skip>40% x2, watch<35%, sends/reach <0.3% / >1.5%, follows/viewers,
  pillar pause), followers block, per-post table, checkpoint coverage.
- Minimum-n noise guard: <4 measured posts/account or median viewers
  <100 = NOISE; flags print as "would-flag (suppressed)" and no format
  decision is taken on that data. One variable changed per day, named in
  the improvement log with the checkpoint date that will judge it.
- `metrics.py validate` after any hand edit; writes are atomic
  (tmp+rename) like the .done protocol above.

## Overnight v2 tool pointers (2026-12-16, waves 2–5; plan: CHANNEL_PLAN.md "OVERNIGHT v2 TOOLS")

Cron bodies wired 2026-12-16 (user approved 07:08 IST): all three
crons carry a "V2 TOOLS WIRED" section (reels: script v2, caption
align, QA v2, encode, 30 SVG, CC0 SFX, metrics register/due;
carousel: 10 formats, 30 SVG, metrics, render/QA; SFX/align/script
lanes reel-only). Schedules unchanged.

- **Script scoring v2**: `SCRIPT_SCORING.md` — /100 rubric (hook /20,
  send+pain /15, proof-by-8s /15, structure /10, clarity /10, CTA
  hierarchy /10, pace /10, caption+SFX /10) with hard caps (cap =
  REVISE regardless of total), length lanes (morning test 24–32s,
  evening repo 32–42s, ~2.3 words/sec atlas), named send-recipient +
  hook-family logging in `script_score.md`. Gate ≥80 / 65–79 / <65.
- **Caption alignment**: `align_captions.py` — faster-whisper word
  timestamps mapped onto known script tokens -> `captions.json`
  (words/pages/markers/coverage). HI: `--language hi --per-line`
  (per-line slices; HI defaults to no initial_prompt — prompted HI
  hallucinates) + `--say-file` for Devanagari say-text. Sanity gate
  rejects bad ASR (ratio >1.4, first word >1.0s, zero-duration or
  paired timestamps >10%); fallback is flagged
  `timing_source="estimated"`, never silent. RAM guard 700 MB default.
  ```sh
  python3 align_captions.py --audio <dry_voice.wav> --script <script.txt> \
      --out <run>/captions.json --language en
  python3 align_captions.py --audio <dry_voice.wav> --script <script_hi.txt> \
      --say-file <say_hi.txt> --out <run>/captions_hi.json \
      --language hi --per-line
  ```
- **Metrics v2**: `metrics.py` — see "Metrics v2" section above
  (register at publish, upsert at 24h/72h/7d, due, Sunday dashboard,
  validate; noise guard <4 posts or median viewers <100).
- **QA v2**: `pipeline.py qa-video` (frame-0 non-blank, black/freeze/
  silence, loudness −14 LUFS ±1 pass, true-peak, duration 24–50s,
  cover 1080x1920, duplicate sha256, style-mapping/opus-kinetic FAIL,
  caption hashtag WARN, fake-bait-as-promise FAIL; WARN-only exit 0,
  any FAIL exit 1 = hold) and `validate-storyboard` accepting both
  legacy {start,end,voice} and current {t,asset,on_screen,visual}
  schemas. `pipeline.py publish` remains LEGACY — do not use.
  ```sh
  python3 pipeline.py qa-video --video <run>/video.mp4 --cover <run>/cover.jpg \
      --caption <run>/caption.txt --account <acct> --style <style> \
      --contact-sheet <run>/contact.jpg --json
  ```
- **Encode settings**: paper-reel final `libx264 -preset medium
  -crf 18 -tune animation` (was slow/crf14; proof −22% time, −39%
  size, SSIM 0.994), `--no-captions`, no 2nd-pass burn; papercut
  Remotion `--concurrency=1 --image-format=png --codec=h264 --crf=18
  --x264-preset=fast`; carousel animated cover libx264/yuv420p/crf19/
  +faststart. Audio loudnorm −14 LUFS TP −1 48kHz. Log frames/encode
  timing + output MB per run.
- **Carousel formats (10 implemented)**: `carousel/render.mjs` +
  `carousel/tokens.json` v8 — `spec.format` required, slide types must
  match the family or lint fails fast: `case-file`, `comic-strip`,
  `poster-listicle`, `visual-dictionary`, `khata-bahi`,
  `split-screen`, `ticket-receipt`, `diary`, `before-after`,
  `timeline-story` (tlCover/tlStop/tlMap/tlCta route-line journey,
  wave 9A). No planned-only formats remain. Missing art is FATAL
  pre-Chrome for every family. Different format+palette+topic per
  account.
- **SFX CC0 vendored**: `art/sfx/` — 27 wyzowl/sfx-kit WAV
  (2,602,152 bytes, 48kHz/24-bit) + CC0 LICENSE, manifest status
  vendored with bytes/sha256. Cue placement start = anchor - sync_at_s,
  gain_db default -14 (ticks -16), peak <= -12 dBFS under voice;
  synthesised fallback. WAVs not in GitHub snapshot (UTF-8-only);
  re-vendor per art/sfx/README.md.
- **Motion gate (wave 7A, WARN-only)**: `pipeline.py qa-video` also
  measures motion — thresholded frame-diff at 10fps/108x192 gray,
  motion frame = >=1.0% pixels changing by >16/255; WARN if motion
  frames <50% or longest flat segment >1.5s, never a publish blocker
  yet. Paper-reel kit idle-life (wave 8B) makes components breathe by
  default (proof 65.8%→98.7% motion frames); see
  `skills/paper-reel/SKILL.md`.
- **Art library (30 SVG)**: `art/README.md` is the authority;
  `art/svg/INDEX.md` lists all 30 (7 mascot poses, 20 props incl.
  desi set + rough underline/circle, 3 scenes), regenerated by
  `art/make_svg_library.py`. Stack: Muse native hero art -> SVG
  library -> CSS scenes -> art bank -> Antigravity optional only.
