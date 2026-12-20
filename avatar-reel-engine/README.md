# Avatar Reel Engine

Generic, reusable setup for code-drawn, avatar-led 9:16 AI/tech reels:
one-sentence topic in, approval-ready vertical reel out. This folder is
documentation only — it describes the engine, style, pipeline and QA
gates so a fresh workspace can recreate the format. It contains no
avatar artwork, voice models, credentials, account identifiers,
`node_modules`, or production media; those are created/downloaded
locally at setup time and never committed.

## What this format is

- **Additive third format.** It never silently replaces an account's
  locked primary style. Use it only when explicitly assigned to a slot
  or requested by name.
- **Avatar-led, code-drawn.** A consistent original avatar (pose +
  expression pack) anchors every frame; scenes are built from a
  config-driven card library and/or one metaphor machine per reel,
  rendered locally (HTML/GSAP-style deterministic timeline, frame
  capture, ffmpeg mux). No per-topic hand-built HTML: a new reel is
  one config file.
- **Voice-first.** Script is scored before voice; voice is generated
  before render; voice generation and rendering never run in parallel
  on a memory-constrained machine.
- **Approval-gated.** Nothing is published without the owner approving
  the exact video + caption + cover. Never auto-publish this format.

## Docs in this folder

| File | Contents |
|---|---|
| [STYLE_SPEC.md](STYLE_SPEC.md) | Canvas, layout zones, palette tokens, captions, avatar placement, card library, metaphor-machine grammar, CTA frame |
| [PIPELINE.md](PIPELINE.md) | End-to-end production steps: intake, fact check, script scoring, storyboard, voice, config, stills QA, mix, render, caption/SEO, approval |
| [QA_GATES.md](QA_GATES.md) | Automated + manual QA gates with numeric thresholds; a failed gate blocks delivery |

Script scoring rubric (shared with the reels system):
[`../reels-system/SCRIPT_SCORING_AVATAR.md`](../reels-system/SCRIPT_SCORING_AVATAR.md)
— score /100 before voice/render; ≥80 proceed, 65–79 revise + rescore,
<65 rewrite.

## Setup outline (fresh workspace)

Prerequisites: Node 20+, Python 3.12, ffmpeg/ffprobe, a headless
Chromium for frame capture, ~8 GB RAM (voice and render run
sequentially), disk space for locally downloaded voice models.

1. **Avatar pack (local only, not in repo).** Generate/commission an
   original avatar in your own identity: ~10 poses (stand, point at
   viewer, point up, explaining, talking, smartphone, laptop,
   celebrate, thinking, surprised, CTA point-down) and ~10 expressions
   (neutral, happy, excited, surprised, shocked, thinking, confused,
   serious, confident, laughing). Transparent PNGs, consistent outfit,
   outline weight and proportions across the pack; verify on a contact
   sheet before use. Never copy another creator's avatar, props or
   assets — borrow frame grammar only.
2. **Voice (local only, not in repo).** A locked TTS voice per language
   (e.g. a local neural TTS for production, a fast lightweight TTS as
   demo/fallback). Download models at setup; keep settings frozen once
   chosen; note any fallback voice in the run report. Respect the
   model licence and any watermark terms.
3. **Renderer.** A deterministic HTML composition engine: config JSON
   in, beats/cards/avatar built from it, seek-pure animation functions
   (same frame time ⇒ same frame), 1080×1920 at 30 fps, concurrency 1
   on small machines. Frame intermediates are deleted after a
   successful export.
4. **SFX.** Code-synthesised or CC0 one-shots only (pop, whoosh,
   click/tick, impact, riser, ding, typewriter, silence-drop), licence
   logged per asset. ~1 accent per visual beat, never per caption word.
5. **QA tooling.** `ffprobe` + loudness/silence analysis + a contact
   sheet extracted across the whole rendered MP4 (see QA_GATES.md).

## Hard rules

- Hook payoff visual + large hook text in the first 1.5 s; pattern
  interrupt around second 3; no intro, no logo sting.
- Facts verified against primary sources (official docs/blog/pricing/
  release notes). No invented stats, prices, benchmarks or dates;
  illustrative numbers are labelled on-card.
- Duplicate check against the topic log / last 30 days before scripting.
- Originality: own avatar, own palette, own wording. Reference study
  informs grammar (pacing, layout, density), never assets or scripts.
- CTA is genuine: a keyword only when the promised item is really
  delivered; rotate keyword / save-send question / identity ending —
  not a keyword funnel on every reel, no fake scarcity.
- No secrets, tokens, account IDs or personal data in configs or docs
  that get committed. Resolve account identity from the connected
  account at publish time; never hardcode IDs.
