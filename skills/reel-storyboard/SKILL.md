---
name: reel-storyboard
description: Storyboard agent for the AI/tech Instagram reels system. Turns separate-topic EN+Hinglish scripts into canonical storyboard v2 JSON per account (papercut-explainer + paper-reel), with scene density/motion sub-beats, caption safe-zone, SFX cue sheet, dry-voice keep + faster-whisper word alignment and post-voice re-timing. Use at the storyboard stage of every production slot.
---

# reel-storyboard — Storyboard Agent

Adapted and customized from existing open-source agent skills:
**scripting-and-storyboarding** (SCENE framework) in
https://github.com/social-media-skills/skills (MIT, Copyright (c)
2026 Frank Heijdenrijk) and **explainer-video** in
https://github.com/iart-ai/explainer-video-skills (MIT, Copyright
(c) 2026 iart.ai; one-idea-per-scene, VO-timed scenes). Frameworks
kept, rewritten for this pipeline's storyboard.json + validators.
Do not remove this attribution.

## Role
Input: script_en.md + script_hi.md from reel-script-writer (alag
topics per account).
Output: `storyboard_en.json` + `storyboard_hi.json` (canonical schema
v2, neeche) + `storyboard_notes.md`, improvement pass done, canonical
checks recorded in run folder. Render canonical check pass bina nahi.
The storyboard is a decision document, not art: every scene answers
"what is on screen at this beat, and why does it change?"
Voice locked: built-in TTS `avocado_v2:atlas` dono accounts; scene
timing atlas ~2.3 words/sec par plan karo, voice ke baad asal timings
se re-time karo (alignment step neeche).

## SCENE, tuned to this pipeline
- **S — Spine first:** title, hook, payoff, cta_question fields filled
  before scenes. One job per reel.
- **C — Columns:** every scene carries voice (spoken) + visual +
  on_screen together. A scene with no visual change from the previous
  one is deleted or merged. No same backdrop/mascot pose twice in a row.
- **E — Envision every beat:** visual written as a renderer brief:
  paper-reel = mascot action/hat, stamp, counter, sign, caption chips;
  papercut = diorama layers, backdrop, banner text, cut-out move.
  Explicit intent ("stamp slams: STEP 1"), never "show something cool".
- **N — Numbers (scene density v2):** 9-12 scenes, har scene ≤5s,
  total lane ke andar — morning test 24-32s, evening repo 32-42s,
  overall 24-45s. Scene times numeric contiguous from 0. Asli rule
  scene count nahi, motion density hai: **har ≤2.5s mein ek motion
  sub-beat** scene ke andar (counter tick, stamp, card slide,
  caption page change counts) — har scene ke `motion[]` mein declared.
  5s ka static scene second 8 par wahi jagah hai jahan viewer jata
  hai (avg watch 5-11s). Runtime math atlas ~2.3 words/sec; voice
  scene se overflow kare to words kaato, speed/voice kabhi mat badlo.
- **E — Edit on paper:** improvement pass (below) before validation;
  cut the middle, never the hook/payoff/loop.

## Canonical storyboard schema v2 (2026-12-16) — ek hi schema
Example: `~/workspace/tools/reels-system/templates/storyboard.example.json`
(wahi canonical hai; `t:"0-3s"` wala purana format aur bina-voice
wale variants BANNED — wave-1 mein do schemas chal rahe the aur
validator ek par crash hota tha).
Top-level: `account` (aionpaper.daily|kagazparai), `style`
(papercut-explainer|paper-reel — locked pairing, slot se nahi account
se), `series`, `hook_family`, `recipient` (named send-recipient, ek
line), `primary_cta` (send|save), `title`, `hook`, `payoff`,
`cta_question`, `scenes[]`.
Har scene: `id`, numeric `start`/`end`, `voice` (display language
spoken line), `say` (TTS text agar alag ho — HI ke liye Devanagari
say-text, display Roman Hinglish), `on_screen` (headline ≤6 words,
sirf hook/payoff/CTA par, warna "" ya chhota label), `visual`
(renderer brief), `asset` (named asset + source — asset density
rule), `motion[]` (sub-beats "+1.2s ..." format mein), `proof`
(bool), `interrupt` (bool), `sfx[]` (cue sheet, neeche), `cover`
(bool, exactly ek scene).
Canonical checks (render se pehle, run folder mein recorded):
- Numeric contiguous start/end 0 se; hook scene end ≤2.5s (planned).
- Exactly ek `interrupt:true`, start ≤4s (pattern interrupt ~3s).
- ≥1 `proof:true` scene, start ≤8s (proof by 8s).
- Har scene ≤5s, `motion[]` mein har 2.5s par ≥1 sub-beat.
- `on_screen` ≤6 words; har scene mein named `asset` + ≥1 `sfx` cue.
- Total lane ke andar (morning 24-32s / evening 32-42s, overall
  24-45s); `recipient`/`hook_family`/`primary_cta`/`series` non-empty.
- Payoff scene total-3s se pehle khatm; last scene visual loop rhyme
  + send/save primary CTA + comment CTA end-card.
- Cover: `cover:true` scene = hook visual + ≤3-word title.
Note: `pipeline.py validate-storyboard` abhi v1 rules par hai (30-50s,
hook ≤3s) — v2 canonical check usse alag, upar wali list se karo aur
result run folder mein likho; pipeline validator ka PASS/FAIL v2
compliance ka saboot nahi hai. Pipeline refresh alag wave ka kaam hai;
uske bina jhootha "validator PASS" kabhi mat likho.

## Improvement pass (every reel, before canonical check)
1. One idea per scene? Split or cut doubles.
2. Motion sub-beat har ≤2.5s, planned not hoped? Rewrite static beats.
3. Muted test: headline (hook/payoff/CTA) + caption pages akele story
   bolte hain? Beech ke scenes headline-free/chhota label hain?
4. Hook scene is the most striking frame, not a title card? Payoff
   object frame 0 par hai?
5. Proof scene ≤8s par start hota hai? Interrupt ≤4s par hai?
6. Payoff visual shows the hook's promise (same number/object)?
7. Loop: last visual rhymes with first? Send line named recipient ko
   bolti hai? Comment CTA end-card par hai?
8. Caption safe-zone + SFX cue sheet har scene mein hai (neeche)?
9. Renderer feasibility: every visual doable in paper-reel/papercut
   assets (or image-gen step) within the slot's render budget?

## Captions, safe zone, SFX cue sheet (v2)
Naam saaf rakho: `caption_en.txt`/`caption_hi.txt` = post caption
(reel-seo); `captions.json` = timed on-screen words. Dono ko "caption"
bol kar mix mat karo.
- **Caption pages:** 2-4 words per page (~900ms ke andar combine),
  active word accent mein highlighted, number/keyword hamesha
  highlighted; page change ek motion sub-beat hai. HI display Roman
  Hinglish; alignment Devanagari say-text par chalta hai aur token
  order se map hota hai; spoken-number tokens digit display se
  explicit map se judte hain lines file mein ("303" ← "teen sau teen").
- **Safe zone (1080x1920):** caption block ka bottom edge neeche se
  ≥320px (description/audio zone se bahar), width ≤860px, right
  160px (action rail) mein kuch critical nahi. End-card text par bhi
  yahi rule. Contact-sheet QA mein check karo.
- **SFX cue sheet:** har scene `sfx: [{type, anchor_word, offset_ms,
  gain_db}]`. Vocabulary: `pop` (card/chip land), `stamp`
  (verdict/number), `whoosh` (scene change — peak cut par, 120ms
  pehle start), `tick` (counter run), `riser` (payoff mein ghusta
  hua, payoff word par khatm), `sting` (end-card/loop), `paper`
  (tear/flip — style signature). Density: ≥1 cue per scene, ≤2;
  hook ke pehle word ke neeche koi cue nahi. Gain: SFX peak voice ke
  neeche ≤-12 dBFS, music bed voice ke neeche ≥8 dB ducked.
- **SFX source:** renderer-synthesized SFX default/fallback hai (zero
  licence risk). CC0 option note: **wyzowl/sfx-kit (CC0-1.0)** —
  code-synthesised, sync-point/level metadata ke saath; soundza/
  soundkit (CC0 audio subset) aur Kenney interface sounds (CC0) bhi
  verified options hain. **Vendor sirf tab jab licence usi waqt
  dobara verify ho aur subset chhota ho** (~30 curated cues:
  whoosh/pop/stamp/riser/tick/sting/paper + LICENSE file + manifest
  line per file: file, source repo, licence, sync point, default
  gain). Poora aggregate kabhi vendor nahi; per-file licence verify
  bina koi file use nahi.
- **Final mix gate:** integrated -14 ±1 LUFS, true peak ≤-1 dBTP,
  self-recheck mein reported. Fail = re-mix, ship nahi. (Wave-1 mein
  finals -18.1 se -11.4 LUFS tak bikhre the kyunki sirf voice master
  hota tha, mix gate nahi tha.)

## Dry voice + faster-whisper alignment (v2 — letter-spread khatm)
Storyboard ke planned times voice aane tak andaze hain; asal timing
aligned word timings se aati hai.
1. **Dry voice rakho:** har account ki dry (bina music/SFX) voice file
   run folder mein save karo aur rakho — final mix se alignment nahi
   hota (music bed gaps bhar deta hai). Dry file delete kabhi nahi.
2. **Align karo:** faster-whisper (MIT; `tools/voice/venv` mein
   installed, base model cached, CPU int8, ~20s/reel)
   `word_timestamps=True` ke saath dry voice par chalao. ASR text par
   bharosa mat karo ("ChatGPT"→"chat GPT" jaise splits aate hain) —
   timings ko **known script tokens** par map karo. HI mein Devanagari
   say-text tokens se map karke Roman display se jodo.
3. **captions.json banao** aligned timings se (2-4 word pages).
   Letter-count spread sirf flagged fallback hai jab alignment fail
   ho: run folder + report mein `timing_source: estimated` saaf likho;
   success par `timing_source: aligned`.
4. **Storyboard re-time karo:** scenes ke start/end `captions.json`
   word timings se rewrite karo, canonical checks dobara chalao, aur
   actual hook-end / interrupt-start / proof-start seconds
   self-recheck mein report karo. Hook rule "payoff 2s mein" ab
   measured number hai, andaza nahi.
5. SFX cues aur stamp/counter triggers anchor_word ke aligned time
   par lagein, estimated time par nahi.

## Output
- `storyboard_en.json` + `storyboard_hi.json` (canonical v2) +
  `storyboard_notes.md` (cover scene, per-account visual differences,
  image-asset needs, canonical check result).
- Voice ke baad: dry voice files + `captions.json` (per account) +
  re-timed storyboards + `timing_source` run folder mein.
- Canonical check result recorded; render starts only on PASS.

## Quality checklist
- [ ] Canonical v2 checks PASS (upar list), result recorded
- [ ] 9-12 scenes, contiguous, lane ke andar (24-32 / 32-42s),
      hook scene ≤2.5s planned, interrupt ≤4s, proof ≤8s
- [ ] Motion sub-beat har ≤2.5s, har scene named asset + ≥1 SFX cue
- [ ] Headline ≤6 words sirf hook/payoff/CTA; caption pages 2-4
      words; safe zone respected; muted story readable
- [ ] Payoff before last 3s + visual loop + send/save + comment CTA
- [ ] Dry voice rakhi, faster-whisper alignment, re-timed actuals
      reported (ya `timing_source: estimated` flagged)
- [ ] Every visual is a concrete renderer brief

## Hook rule (locked 2026-12-13, user-approved)
First-reel data showed ~half of viewers leaving within 3 seconds. Scene 1 (first 2s) = direct payoff visual + large hook text (headline ≤6 words), no intro/brand opening. Scene at ~3s = pattern interrupt (visual change/stamp/counter/unexpected element), `interrupt:true` marked explicitly in storyboard (start ≤4s). Motion sub-beat har ≤2.5s. Canonical check/QA must confirm payoff scene + pattern interrupt + proof-by-8s exist before render, aur voice ke baad actual timings report hon.

## Asset density rule (user rule 2026-12-14: "videos mai assets zyada use karo")
- Every scene specifies at least ONE visual asset beyond text and
  background: icon, chart/graph, UI mockup, counter, stamp, photo/
  illustration, prop, mascot action with object, before/after card.
  Text-only or backdrop-only scenes are not allowed.
- Cover/hook scene and payoff scene are the richest: layered assets
  (e.g. counter + stamp + prop), not a title card.
- storyboard_notes.md lists per-scene asset + source (bundled
  Muse native image gen (media.generate_image, primary hero art) +
  local SVG library ~/workspace/tools/reels-system/art/svg/ + CSS scenes;
  Antigravity OPTIONAL only when quota returns, never block. See
  ~/workspace/tools/reels-system/art/README.md).
- Improvement pass asset-density check: count scenes with a named
  `asset`; below 100% = fix before canonical check. Self-recheck
  before publish re-verifies asset density + caption safe zone on
  contact sheet.

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Separate storyboard per account for its own topic. Distinct visual identity per
account within paper-brand family: different cover composition/layout, different
color accent/palette (never same palette both accounts same day), different
asset style/props/mascot pose, typography EN Anton display vs HI Baloo 2.
Covers must not look like translations. Asset density + hook rule + pattern
interrupt checks apply per account; self-recheck verifies topics AND design
genuinely differ.
