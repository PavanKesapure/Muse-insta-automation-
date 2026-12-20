---
name: decode-style-reel
description: Decode-style AI/tech explainer reels — bright gradient world, chibi anime host + robot sidekick acting every scene, pill kicker + huge kinetic Hinglish headline, centre drawn prop/UI card, numbered points, honest catch, lead-magnet/send CTA. Grammar learned from @letsdecode.shivam deep study (2026-12-20, 11/11 reels frame-by-frame); character, scripts, assets, voice all original — never copy his. Trigger "decode style reel banao" / "shivam style video".
---

# Decode-Style Reel — permanent setup (2026-12-20)

Study: `~/workspace/your_files/letsdecode_shivam_study/STUDY.md` (grammar + Drive
catalogue) and `TUTORIALS_GITHUB_FEASIBILITY.md`. Engine:
`~/workspace/tools/decode-reel-studio/` (README there = runbook).
Proof (unpublished): `~/workspace/your_files/letsdecode_shivam_study/proof/`.

## Honest virality note (lock this thinking)
His 2 viral reels (1.09–1.10M) were topic-led: Muse India launch + 1B free
tokens + referral mechanic, in Hinglish. Same grammar on cold topics = median
17 comments. **Grammar alone ≠ viral.** Every reel needs the topic engine +
lead magnet below, or expect his median, not his peak.

## Account/language decision (Pavan, LOCKED 2026-12-21 00:28 IST)
**Hinglish decode-style videos @aionpaper.daily par hi chalengi** — Pavan's
explicit decision, superseding the English-only lock for this account.
Character Aarav+Piku, ElevenLabs Viraj emotion voice (below). @kagazparai
permanently disabled — do not touch/login/retry; NO new account.
Production STILL PAUSED (morning/evening crons disabled) until Pavan approves
proof/first publish and explicitly says resume — decision ≠ resume order.
Launch plan: `~/workspace/your_files/letsdecode_shivam_study/LAUNCH_PLAN.md`.
Account safety unchanged: health-check before publish, self-recheck strict,
rotating publish times, hold on 403/restriction (verify profile first, no
blind retry/browser upload), no fake bait, lead magnet only real file that
exists before promise, DM follow-first in Hinglish (pehli line follow ask
value reason ke saath, phir pura jawab; sirf unko jo pehle message karein).

## Grammar locks
- Canvas 1080×1920, 30fps. Warm gradient world (our indigo→violet→coral→amber),
  rotating sunburst, bokeh, skyline silhouette + floor glow. Watermark
  top-centre. Safe zones: headline top 12–28%, prop centre, caption bottom
  above IG UI (~118px), host bottom-left never covering prop/text.
- Host alive in EVERY scene: full body bottom-left, or circular head-badge
  bottom-left when a big card takes centre. Pose/expression swap per beat
  (point/shrug/celebrate/think/present/approve/wave × smile/wow/smirk/
  serious/sleepy/determined), subtle bob so no beat is frozen. Robot sidekick
  near prop (or inside prop acting: walking path, waiting at gate).
- Character is OURS (options A Aarav+mint bot Piku / B Meera+cat-bot /
  C Kabir+fox-bot in `engine/characters.js`; proof uses A, final pick Pavan's).
  Never his spiky-navy-hair/white-hoodie host, never his mascot, scripts,
  skill files, music or assets. His Drive files have no licence — method only.
- One idea per scene. Pill kicker (`· PEHLA KAAM ·`) + huge headline 2–5 words,
  ALL-CAPS Roman Hinglish, exactly one accent word yellow, words pop in
  staggered synced to voice start. Headline = caption layer 1; small
  word-synced caption pill bottom = layer 2 (mute viewers; reference has no
  word subtitles, ours keeps them subtle).
- Centre prop = drawn metaphor/UI card that BUILDS IN PIECES synced to spoken
  words (rows tick, chips fly in, toggle flips, gate opens). Assets integrated
  in-scene, readable, topic-specific; no floating overlay cards, no grey
  placeholders, no fake screenshots — mock UI labelled "illustration", no
  invented stats/numbers presented as real proof.
- Numbered body: ghost numeral 01/02/03 behind prop, kicker names the point.
- Motion: headline pop + card build + host bob + rays rotation. Reference
  motion is LOW (median 9.3% strong-motion frames; viral pair 8.8–10.3%,
  static 39–52%) — hook is text+promise, not motion. Our QA target: strong
  motion ≥5%, static ≤55%, no beat frozen >1.5s, scene change every 3–8s,
  whip exit ≤0.22s. Frame 0 = payoff prop + headline already building
  (engine pre-rolls scene 1 by 0.42s), never blank/intro sting.
- End: recap card + send pill + follow pill animating FOLLOW→FOLLOWING +
  handle, held ≥2s. Cover frame = hook scene still.

## Scripting system (60–75s, ~150–175 words Hinglish, 145–185 wpm, 12–16 beats)
Structure (viral template): 
1. **0–3s hook** = universal pain/FOMO + big number or curiosity, niche noun
   line 2, payoff prop frame 0. Hook ≤11 words spoken; headline ≤6.
   Families: "[sabne X kiya], par real use?", "[tool] + [bada free number]",
   "editor ko ₹X? …", "1 file + 1 line = pura app", effort-contrast
   ("tumhara AI sirf reply, mera kaam khatam").
2. **Contrast/reframe** (~5–15s): purana tareeka vs naya, loop/pain visual.
3. **3–5 numbered points**: pehla/doosra/teesra kaam; each = own scene, demo
   card, one concrete benefit/proof number (verified or clearly illustrative).
4. **Honest catch** near end: limit/price/permission — trust beat, mandatory.
5. **CTA**: lead magnet (real free file, see below) and/or named-recipient
   send ("us dost ko bhejo jo…") + comment question + follow reason. No fake
   keyword/link promises; keyword only if delivery actually works.
Score with `~/workspace/tools/reels-system/SCRIPT_SCORING.md` rubric v2 adapted:
pace lane = 60–75s (not 24–45s), everything else same; ≥80 before voice, hard
caps = revise. Log hook family, named recipient, proof-start in script_score.md.

## Topic engine + lead magnet (the actual viral lever)
- Ride ONE hot launch/tool for 2–3 reels in its launch week with a free-thing
  angle (free tokens/plan/alternative). Pillars: new AI agent launches; free
  alternative to paid tool; make-X-without-skill; tech fact-check. No generic
  AI-news summary, no repo-of-the-day.
- Lead magnet per reel or series: real skill file / prompt guide PDF / setup
  guide, delivered via bio Drive link + pinned comment (comment keyword only
  with working link reply). File must exist BEFORE the reel promises it.
  Ours to write (his zips are not licensed for reuse).

## Voice + emotion (honest method)
- Voice: Muse built-in TTS `avocado_v2:atlas`, Hindi mode, Devanagari
  say-text (English tech terms Roman OK), via reels-system `voice.py`.
  Verified 2026-12-20: 8/9 proof lines clean first try; 1 line language-detect
  rejected ("zero copy-paste" tail) → rephrased Devanagari-heavy, fixed.
  Atlas Hindi is usable; it is a British-accented male voice speaking Hindi,
  not a native desi narrator — Pavan's ear decides if it stays.
- Emotion is NOT a TTS emotion model. It is engineered: emotion tag per line
  in script ([excited-challenge] [frustrated] [reveal] [proud]
  [serious-trust] [punchy-recap] [warm-cta]) → per-line generation with speed
  variation (hook 1.06×, trust beat 0.94×, recap 1.05×), punctuation/emphasis
  in say-text, and timed pauses between lines (0.30–0.45s, longer before CTA).
  Lines generated separately = exact line boundaries for scene timing.
- Fallbacks if atlas Hindi fails a line: rephrase first; then Chatterbox Hindi
  finetune (real exaggeration control, but ~5.9GB RAM, ~27× realtime — one
  4.3s line took 218s; never parallel with render); Kokoro hm_omega last.
  Never mix voices inside one reel.
- Captions: try faster-whisper alignment (align_captions.py); Hindi ASR was
  sanity-rejected on proof (34% zero-duration) → fallback
  `engine/make_captions.py` letter-weighted inside exact line boundaries.
  Caption text always from script, never ASR.
- Audio: original synth music bed (engine/mix.py, Am-F-C-G, −21dB under voice)
  + CC0 SFX cues anchored to spoken words (slam/pop/check/whoosh) +
  two-pass loudnorm −14 LUFS, TP −1 (his fixed preset: −14.1 ±0.15).

## Daily workflow + timing (when Pavan reopens production)
1. Topic pick from hot-launch watchlist + lead-magnet file ready (15 min).
2. Script + emotion tags + score ≥80 (25-min checkpoint).
3. Voice lines + assemble + captions (10 min).
4. scenes.json from templates (hookSplit, loopConveyor, goalPath, phoneBrief,
   researchStack, followup, approvalGate, checklistRecap, ctaEnd; new template
   only when topic needs it) → build → stills contact sheet QA (20–40 min).
5. Full render (measured 0.20s/frame; 64s reel = 378s ≈ 6.3 min) + mix +
   QA gates + cover (15 min).
Total ≈ 1.5–2h first reels, target 60–75 min templated. 1 quality reel/day
first; 2/day only after 5–10 reels + pre-researched topics. Account safety
outranks cadence: health-check before publish, hold on any restriction,
verify profile after any publish error before reposting.

## QA gates (all must pass, numbers in report)
Script ≥80 · frame-0 payoff visible (still checked) · contact sheet every
scene eyeballed (no crop/overlap/placeholder, host not covering text) ·
motion strong ≥5% / static ≤55% · loudness −14±0.5 LUFS, TP ≤−1 ·
duration 60–75s · captions present + keyword highlight · honest-proof check
(mock labelled, no invented stats) · end card held ≥2s.

## Quality v2 locks (2026-12-21, measured vs reference era-2)
Gap report: `~/workspace/your_files/letsdecode_shivam_study/proof/QUALITY_GAP_V2.md`.
- Colour: era-2 reference brightness 156–192, saturation 0.39–0.44, warmth R-B
  +45–56. Stage gradient bright warm (#8B3FA8→#FFC46B) + sun disc + sparkles;
  dark saturated stage = era-1, banned for new proofs.
- Host big: full 486px / badge 272px, mascot 228px; squash-tilt acting, shaded
  character (hair strands, jacket detail). Frame-0 pre-roll 0.62s.
- Transitions: punch-in + flash + whip exit. SFX ~46 cues/reel (tick/pop per
  build step), music bed −21dB, export −14 LUFS.
- Next script: 12–16 beats (reference latest cuts every ~2s), denser centre
  props; loop/goal templates need denser cards.
- Voice: ElevenLabs v3 + audio tags is the emotion route (script format in
  proof/elevenlabs_script_ready.md); atlas = placeholder only, labelled.
- Biggest remaining gap = host art detail; generated consistent character
  sheet after Pavan picks A/B/C.

## Voice LOCKED (Pavan, 2026-12-21: "Perfect voice")
ElevenLabs **Viraj — Energetic Clear Narrator**, model **Eleven v4**, emotion
tags inline ([excited] [frustrated] [curious] [proud] [serious] [warmly]),
settings: **stability 0.40, similarity 0.75, Hindi**. Proof v2 voice file:
`~/workspace/your_files/letsdecode_shivam_study/proof/voice_elevenlabs_viraj_v4.mp3`
(54.4s, ~167 wpm — reference 145–185 range ke andar).
Credits: 8,996/10,000 left at lock time; budget ~1,000 credits/video
(~1 credit/char, script ~900-1,000 chars) = ~9 videos bache hain us balance par;
har video se pehle credits check, script chars gin kar. Atlas ab sirf emergency
fallback hai, locked voice nahi. Voice generation browser login se hota hai
(Pavan ka account); script tags ke saath ready karke do
(proof/elevenlabs_script_ready.md format), audio aate hi faster-whisper align
(--language hi --per-line), captions engine format mein convert, scenes re-time.

## Character LOCKED (Pavan, 2026-12-21)
**A: Aarav + Piku** — coral swept hair, mustard jacket, teal tee; mint round bot
Piku. Proof v2 isi ke saath hai. B (Meera+Billi-Bot) / C (Kabir+Foxy) archive
options only, production mein use nahi honge jab tak Pavan khud na badle.

## Topic-asset playbook (2026-12-21)
Full per-video breakdown: `~/workspace/your_files/letsdecode_shivam_study/TOPIC_ASSET_PLAYBOOK.md`.
Rule: prop = topic ka pehchan object frame 0 par; UI card = kaam ka saboot;
number = proof; host pose = emotion. Topic type se asset set chuno:
launch/agent = logo orb + bada number + contrast split + spec cards + steps;
listicle = menu/folder rows + har point app-UI + ghost numeral + proof number;
tutorial = BEFORE/AFTER split + STEP cards + input-output frames;
free alternative = price kata ₹X→₹0 + pain visual + "free kaise, ab sach" catch;
speed demo = command bubble + purana loop vs naya + comparison bars/timer;
fact-check = claim text + timer + reaction comments + numbered jhatke + verdict;
secret = "?" prop, naam reveal last 8s. Khaali centre banned; catch ka apna
visual card pakka; end recap checklist + send/follow.
