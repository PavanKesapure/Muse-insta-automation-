---
name: reel-storyboard
description: Storyboard agent for the AI/tech Instagram reels system. Turns EN+Hinglish scripts into pipeline storyboard.json (paper-reel + papercut scene plans), runs the improvement pass, and must pass pipeline validate-storyboard before any render. Use at the storyboard stage of every production slot.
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
Input: script_en.md + script_hi.md from reel-script-writer.
Output: `storyboard.json` (shared core) + per-account scene notes,
improvement pass done, `pipeline.py validate-storyboard` PASS.
The storyboard is a decision document, not art: every scene answers
"what is on screen at this beat, and why does it change?"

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
- **N — Numbers:** 12-16 scenes, 2-3s each, total 35-45s. Scene times
  contiguous from 0. Runtime math at ~2.5 words/sec per voice line;
  if voice overflows its scene, cut words, not speed.
- **E — Edit on paper:** improvement pass (below) before validation;
  cut the middle, never the hook/payoff/loop.

## storyboard.json contract (pipeline validator)
Format: `~/workspace/tools/reels-system/templates/storyboard.example.json`
- Fields: title, hook, payoff, cta_question, scenes[] with
  start/end/on_screen/visual/voice.
- First scene starts 0, ends <=3s (hook scene).
- On-screen text <=5 words per scene, ALL-CAPS short labels.
- Payoff scene ends before total-3s; loop scene returns to hook visual;
  final scene = question or channel sign-off stamp.
- Cover frame: mark the scene used for cover_en/cover_hi (hook visual
  + <=3-word title) in scene notes.

## Improvement pass (every reel, before validate)
1. One idea per scene? Split or cut doubles.
2. Visual change every 2-3s, planned not hoped? Rewrite static beats.
3. Muted test: on_screen sequence alone reads as a story?
4. Hook scene is the most striking frame, not a title card?
5. Payoff visual shows the hook's promise (same number/object)?
6. Loop: last visual rhymes with first? CTA question on screen?
7. Renderer feasibility: every visual doable in paper-reel/papercut
   assets (or image-gen step) within the slot's render budget?

## Output
- `storyboard.json` + `storyboard_notes.md` (cover scene, per-account
  visual differences, image-asset needs for the image step).
- Validator result recorded; render starts only on PASS.

## Quality checklist
- [ ] validate-storyboard PASS
- [ ] 12-16 scenes, contiguous, 35-45s, hook scene <=3s
- [ ] On-screen <=5 words, muted story readable
- [ ] Payoff before last 3s + loop + question CTA
- [ ] Every visual is a concrete renderer brief

## Hook rule (locked 2026-12-13, user-approved)
First-reel data showed ~half of viewers leaving within 3 seconds. Scene 1 (first 2s) = direct payoff visual + large hook text, no intro/brand opening. Scene at ~3s = pattern interrupt (visual change/stamp/counter/unexpected element), marked explicitly in storyboard.json. Visual change every 3-4s. Validation/QA must confirm payoff scene + pattern interrupt exist before render.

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
- Improvement pass adds check 8: asset density — count scenes with
  a named asset; below 100% = fix before validate. Self-recheck
  before publish re-verifies asset density on contact sheet.

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Separate storyboard per account for its own topic. Distinct visual identity per
account within paper-brand family: different cover composition/layout, different
color accent/palette (never same palette both accounts same day), different
asset style/props/mascot pose, typography EN Anton display vs HI Baloo 2.
Covers must not look like translations. Asset density + hook rule + pattern
interrupt checks apply per account; self-recheck verifies topics AND design
genuinely differ.
