# Avatar Reel Engine — QA Gates Summary

Run before showing any reel for approval. **FAIL = fix and re-render,
do not ship. WARN = look at it, decide consciously, note it in the
run report.** Script scoring is a pre-production gate (see
[`../reels-system/SCRIPT_SCORING_AVATAR.md`](../reels-system/SCRIPT_SCORING_AVATAR.md):
≥80 proceed, 65–79 revise, <65 rewrite — before voice/render).

## 1. Automated gate (on the rendered MP4)

Inputs: the MP4, word-timing JSON from the voice stage, and a small
QA config declaring what the checker cannot see (e.g. hook payoff
time, captions-safe-zone checked).

| Check | Gate | Spec |
|---|---|---|
| Duration | 15–90 s | ~40 s typical |
| Resolution / fps | 1080×1920, 24–60 fps | vertical 9:16, 30 fps default |
| Loudness | −14 LUFS ±0.5 pass, ±1 warn, else **fail** | −14.0 ±0.3, two-pass loudnorm |
| True peak | ≤ −1.5 dBTP else **fail** | target −2.0 |
| Loudness range | LRA ≤ 3.0 | 1.5–3.0, flat dynamics |
| First sound | < 0.2 s else **fail** | ≤ 0.05 s, full level from syllable one |
| Dead-air pauses | none > 0.45 s at −38 dB (excl. tail) else **fail** | sentence gaps 0.20–0.30 s |
| Tail hold | 0.6–1.4 s | 0.8–1.1 s after last voice |
| Voice-active | ≥ 78% of runtime | ~83% reference |
| Hook payoff | declared < 1.5 s else **fail** | payoff visual + big hook text in first 1.5 s |
| Visual beats | ≥25 scene changes / 40 s (warn below) | in-scene motion may not register — confirm on contact sheet |
| Voice pace (word timings) | 160–225 wpm warn band | 190–210 EN / 170–190 HI |
| Word gaps (word timings) | max ≤ 0.45 s else **fail** | trim TTS gaps to ≤ 0.30 s |
| Contact sheet | generated across the whole MP4 | eyeball it (section 2) |

## 2. Manual visual checks (contact sheet + full watch at phone size)

- [ ] **Avatar every frame** — present and on-model in every scene; no
      missing/duplicate/warped avatar; pose changes match beats;
      edges clean, never flipped.
- [ ] **Hook (0–1.5 s)** — payoff visual + large hook text already on
      screen; no intro, no logo sting; pattern interrupt ~second 3.
- [ ] **Caption legibility** — readable at phone size, high contrast,
      ≤ ~4 words per line (card lane) / ≤2 lines (metaphor lane),
      highlight tracks the voice.
- [ ] **Caption safe zone** — clear of platform UI: top ~12%
      (username/audio), bottom ~20% (caption/CTA), right rail
      (like/comment/share). Nothing important under the UI.
- [ ] **No overlap** — captions, cards, counters, avatar and stamps
      never cover each other; text never clipped by the frame edge;
      arrows/labels point at the right thing.
- [ ] **Palette identity** — colours/fonts consistent start to
      finish; background flips are deliberate section markers;
      cover frame matches the reel.
- [ ] **Beat density** — something visibly changes every ~0.6–1.0 s
      (pop, slide, counter, pose swap); no static stretch > ~2 s.
- [ ] **Numbers/proof** — every on-screen number matches script and
      source; counters end on the claimed value; illustrative numbers
      labelled; stamps land on the right claim.
- [ ] **CTA readable** — keyword large, spelled exactly as in the
      caption, typing animation completes, final frame holds
      0.8–1.1 s and is screenshot-clean.

## 3. Manual audio checks (phone speaker, low volume)

- [ ] Voice intelligible at low volume; no harshness, no reverb tail,
      mono-centred.
- [ ] SFX ≈1 per beat, none per caption word; impacts ≤6, risers ≤3,
      dings ≤2; every stamp/counter/CTA cue present and on its frame.
- [ ] Music bed absent, or whisper-quiet (26–30 dB under voice — if
      you can hum it, it's too loud); fades out under the CTA tail.
- [ ] No dead air, no breath gaps; last word doesn't get cut.

## 4. Before approval / publish

- [ ] Automated verdict PASS (or WARNs explained in the report).
- [ ] Stills contact sheet **and** full-MP4 contact sheet reviewed;
      hook frame, second 3, payoff and CTA frame checked.
- [ ] Script score file, fact map, cue sheet and SFX licence log in
      the production folder; topic logged for the 30-day duplicate
      check.
- [ ] Exact video + caption + cover shown to the owner; publish only
      after explicit approval of that exact package.
- [ ] No credentials, tokens, account IDs or personal data in any
      committed config/doc; no model binaries, `node_modules`, or
      production media in the repo.
