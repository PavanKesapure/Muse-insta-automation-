# Avatar Reel Engine — Style Spec

Canvas: **1080×1920 (9:16), 30 fps**, duration sweet spot 30–50 s.
Differentiation comes from three things kept identical across reels:
your own avatar, your accent palette, and your caption position.
Pick them once; recognition compounds. The token values below are the
reference implementation's defaults — replace the palette/avatar with
your own identity, keep the grammar.

## Two composition lanes (same identity, same QA)

1. **Config-driven card engine (routine lane).** Section-flip
   backgrounds, pill-highlight headline top-center, one clean UI proof
   card centered per beat, avatar bottom-center with pose-swap
   crossfade. A new reel is one `config.json`; no HTML edits.
   Deterministic: timeline entrances + seek-pure functions for the rest.
2. **Metaphor-machine lane (flagship lane).** One physical metaphor
   (factory, vault, elevator, control room…) fills the hero zone for
   the whole reel; new information arrives as a new part/card/sticker
   on the same machine, never a new slide. Denser, more bespoke;
   top-left sentence captions, mono section labels, headline stamps.

## Palette tokens (example defaults — make them yours)

Card-engine lane:

| Token | Value | Use |
|---|---|---|
| Terracotta | `#C84B31` | Section background / accent |
| Cream | `#F4EDE3` | Section background (light) |
| Near-black | `#141414` | Section background (dark) / CTA |

Metaphor-machine lane:

| Token | Value | Use |
|---|---|---|
| Dark base | `#0B0B0F` / `#1E1E2E` | Backgrounds |
| Primary accent | `#FF8A00` | Emphasis, CTA |
| Secondary | `#FF2D8D`, `#7B3FFF` | Myth/doubt, identity section |
| Payoff numbers | `#FFD43B` | Hero counters |
| Tech UI | `#00D4FF` | In-prop UI accents |

Do not clone a reference creator's exact palette + avatar + caption
position combination; that reads as a copy and converts poorly.

## Layout (card-engine lane)

- Dotted-grid texture over section backgrounds; background flips every
  beat (rotate the three themes, never the same twice in a row).
- Headline: top-center, ~47 px / 800 weight, ≤ ~7 words per line, one
  phrase wrapped in a contrasting pill highlight.
- Proof card: one per beat, centered, ~860 px shell, radius ~30,
  double shadow, chrome bar (window dots + mono title + status pill).
  Entrance ~0.36 s, slight overshoot (`back.out`-style), from
  scale ~0.87 / y +38 / rotation ±1.6°.
- Avatar: bottom-center, ~900×670 box, 0.15 s pose-swap crossfade +
  pop + gentle bob. Pose changes on beat/sentence boundaries, not
  randomly. Never flipped.
- Thin progress bar; final beat is a phone-DM-mock CTA card.

## Layout zones (metaphor-machine lane, px on 1080×1920)

| Zone | y | Contents |
|---|---|---|
| Top strip | 24–80 | Mono `// 01 — section` left; structure counter right (`STEP 3/6`) |
| Caption zone | 96–346 | Spoken sentence, top-left, ≤2 lines |
| Headline stamp | 350–520 | Optional 2–3 word stamp, 96–140 px condensed, key word in accent |
| Hero machine | 480–1498 | One metaphor machine + floating micro-cards |
| Persistent mini-prop | 1540–1760 | Small recurring object bottom-left (visual thread) |
| Avatar slot | 1382–1920 | Bottom-right, ~26–30% of frame width, bottom flush |
| Platform UI danger | bottom ~1720–1920, right rail | No critical text/face/hand here |

Text safe margin: 48 px sides. Overlaps are by design (stamp over
machine edge, cards over machine, avatar over corner) but never over
caption text, the pointing hand, or the payoff number.

## Captions

- Word-timed to the voice; one sentence on screen at a time; hard
  replace on the next sentence (synced to the 0.20–0.30 s pause).
- Metaphor lane: top-left sentence captions — past words grey
  (`#8A8A96` on dark), current word white, exactly one emphasis word
  per sentence in accent italic serif. 44–52 px grotesque sans,
  line-height ~1.15. No caption during the CTA keyword hold except the
  keyword itself.
- Caption words = spoken words. If a word isn't worth captioning, cut
  it from the script. Muted test: on-screen text alone tells the story.

## Card library (card-engine lane)

Every card accepts a chrome title, status pill (tone variants), a dark
surface flag, and a mono footer footnote. Sub-animations are timed to
the beat length automatically (staggers, typing, strikes, fills).

| Type | Purpose |
|---|---|
| `usageMeter` | Label + % fill + hero count-up (limits, usage, progress) |
| `chatCard` | Chat messages + optional meter + typing composer |
| `loopRows` | Rows with a cycling lit row + spinning loop badge |
| `stampCard` | Item list + rotated verdict stamp slap |
| `fileCard` | File emblem + chips (config/memory files) |
| `explorerTree` | File-tree rows with highlighted target |
| `checklist` / `mdBlocks` | Sequential check-on items / markdown blocks |
| `strikeChips` | Words struck through one by one (myths, removals) |
| `appRows` | App/tool rows lighting up in order |
| `bigNumber` | Kicker + hero value + sub-line (price, %, count) |
| `repoCard` | Repo owner/name/desc/stars/forks/language/licence/topics |
| `terminalCard` | Terminal lines typing out (command / ok / dim tones) |
| `beforeAfterBars` | Before vs after labelled bars |
| `priceCard` | Price pop + feature list |
| `screenshotGrid` | 3×2 tile grid, lit tile cycles |
| `phoneDmCta` | DM notification + comment-keyword pill (final beat) |

Honest limit: the engine recombines known cards. A topic needing a
truly novel visual (map, custom chart, product-UI clone) needs a new
card component (~30–60 lines) rather than a forced metaphor that lies.

## Pacing & audio identity

- Hook payoff visible < 1.5 s; frame 1 is already the most interesting
  frame. Pattern interrupt ~second 3.
- Visual change every ~0.6–1.0 s; ≥25 beats per ~40 s; no static hold
  > ~2 s. Section flip / hard cut every 3–6 s, synced to a sentence
  boundary + pose swap; never mid-sentence, never a fade.
- Counters animate to exact, verified numbers — proof, not decoration.
  Proof counters appear early.
- Voice is the mix: mono, **−14 LUFS, true peak ≤ −1.5 dBTP**, first
  sound ≤ 0.05 s, sentence gaps 0.20–0.30 s, no mid-reel pause
  > 0.45 s, ~1 s tail after the CTA. Default no music bed; optional
  whisper bed 26–30 dB under voice. ~1 SFX accent per visual beat.
- Pose map: hook = point at viewer, myth/question = thinking,
  shock = surprised, proof = explaining/laptop, win = celebrate,
  CTA = point at viewer / point down + comment mock.

## CTA frame (last ~3 s)

Full-bleed accent or dark section; comment-box / DM mock with the
keyword typing itself in, keyword huge and spelled exactly as in the
caption, one short line of what they get. Silence-drop just before
the cut; keyword spoken in the last 3 s; ~1 s hold after the last
word; final frame screenshot-clean (loopable if planned). Non-keyword
CTAs keep the same frame and swap the mock (save / send / vote).
