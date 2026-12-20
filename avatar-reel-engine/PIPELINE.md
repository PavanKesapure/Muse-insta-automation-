# Avatar Reel Engine — Pipeline

One-sentence topic in → approval-ready reel out. Steps run in order;
voice before render, never in parallel (memory). A failed QA gate
blocks delivery — fix and re-run, do not ship around it.

## 1. Topic intake + fact/duplicate check

- Expand the sentence into a fact set verified against **primary
  sources only** (official docs, blog, pricing, release notes). No
  invented stats, prices, benchmarks or dates; an unverified claim is
  cut or labelled as theory/illustrative on-card.
- Duplicate check against the topic log / last 30 days of published
  reels. Same topic + same angle = new angle or new topic; note the
  check in the run folder.
- Pick structure by topic type: 3-myths claim, list of tools, setup
  steps, boring-topic dare, heist/story, identity story. Pure
  metaphor/style with no claim or utility flops — every reel needs a
  concrete promise.
- Choose the lane: config-driven card engine for routine topics;
  metaphor-machine lane for flagships. If no metaphor fits honestly,
  use micro-cards only.

## 2. Script + scoring gate

- Word budgets for ~40 s: English 105–120 words, Hindi/Hinglish
  90–100 words. (Shorter 26–30 s card-engine reels: ~75–85 words at
  faster TTS speed.)
- Hook lands < 1.5 s: payoff visual + large hook text + spoken hook
  together; no intro/logo/greeting. Write 3 hook variants, pick the
  strongest true one, keep variants in the script file.
- Spoken primary keyword (searchable topic phrase) inside the first
  5 s. Payoff before the last 3 s, in the hook's own terms; final
  line loops back to frame 1. One idea per reel.
- Hinglish: Roman Hindi, short spoken sentences, tech terms stay
  English, numbers spoken naturally. English: plain global English,
  re-hooked natively, not a literal translation.
- Fact map at the bottom of the script: each claim → source.
- **Scoring gate:** score /100 with
  [`../reels-system/SCRIPT_SCORING_AVATAR.md`](../reels-system/SCRIPT_SCORING_AVATAR.md)
  **before** voice/render. ≥80 proceed, 65–79 revise + rescore,
  <65 rewrite. Save the score file in the production folder.

## 3. Storyboard

- ≥25 beats for a ~40 s reel (visual change every ~0.6–2.5 s
  depending on lane, pattern interrupt ~second 3). Beat table: time
  window / spoken line / on-screen text / visual (card or machine
  part) / avatar pose / SFX.
- Pose map per STYLE_SPEC.md; pose/expression changes on beat changes.
- Muted test on paper: on-screen text alone must tell the story.

## 4. Voice first (before any render)

- Production: the locked TTS voice for the language. Demo/internal
  proof: the fast fallback voice. Generate **before** rendering and
  never in parallel with it.
- Pace: English ~180–210 wpm, Hindi/Hinglish ~170–190 wpm. First
  voice ≤ 0.03–0.05 s in, sentence gaps 0.20–0.30 s, no mid-reel
  pause > 0.45 s, ~1 s tail after CTA. Trim dead air at the voice
  stage, not in the mix.
- Retime beats to measured line durations: each beat start = previous
  start + measured duration + ~0.25 s gap; total duration = last line
  end + ~1.2 s. Re-generate voice once so timings match final starts.
- Timing checkpoints inside a 2-hour production slot: script locked
  within ~25 min, voices done by ~65 min, QA + SEO ready ~15 min
  before publish. If late, the second language falls back to the fast
  voice and the report says so.

## 5. Config + composition

- Scaffold a fresh production folder from the template; fill one
  config (slug, topic, duration, palette/accent, voice settings, CTA,
  and `lines[]` — one entry per beat: start, spoken text, headline
  with one pill-highlight phrase, theme, pose, card type + data).
  Do not hand-edit template files in place.
- Last line = CTA beat (DM/comment mock card, CTA pose, dark/accent
  theme). Headlines ≤ ~7 words/line; illustrative numbers labelled.
- Keep captions clear of the avatar and of platform UI safe zones
  (top ~12%, bottom ~20%, right rail).

## 6. Stills QA (always before full render)

Render one still per beat, build a contact sheet, actually look at
it. Fix overlaps first (long chrome titles/status pills and >3-row
cards are the usual culprits), clipped text, and pose mismatches.
Stills are cheap; a full re-render is not.

## 7. SFX + mix (voice-first)

- Auto-cue SFX from beats (card arrival, stamp thud, checklist ticks,
  strike on big numbers, riser + chime into CTA) at fixed gains;
  manual cue overrides allowed per production. Write a cue sheet.
- Mix: mono, voice dominant, bed absent or 26–30 dB under, SFX under
  voice, two-pass loudnorm to **−14 LUFS, true peak ≤ −1.5 dBTP**
  (target −2.0), LRA ≤ 3.0.

## 8. Render

- 1080×1920, 30 fps, sequential, concurrency 1 on small machines
  (budget roughly 7–8 min per ~30 s reel on a 4-core CPU VM; per-frame
  browser raster is the bottleneck, extra workers may not help).
- Determinism lint on every invocation; staging copies never modify
  the engine template. Delete frame intermediates after export.

## 9. QA gates

Run every gate in [QA_GATES.md](QA_GATES.md): automated checks on the
rendered MP4 plus a contact sheet across the **whole** video (tiling/
overlap bugs can hide in stills) and a full watch at phone size.
Check hook frame 1, second 3, payoff, CTA frame.

## 10. Caption / SEO + CTA rotation

- Caption: primary keyword in the first line (~125 chars), 2–4 short
  verified-fact lines, 3–5 hashtags (1 broad, 2 niche, 1 branded; no
  engagement-bait tags), cover text ≤ 3 words. Claims must match what
  the reel shows.
- Rotate CTA type (keyword funnel / save-send question / identity
  ending). A keyword is short, topic-specific and actually delivered;
  no fake scarcity. Judge by claims per 1k views, not raw comments.
- Log topic + keyword + CTA type in the topic log for the duplicate
  check and weekly review.

## 11. Owner approval before publish

Present the exact MP4 + caption + cover. Publish only after explicit
approval of that exact package, to the account the owner names.
Never auto-publish; never publish a re-render the owner has not seen.
