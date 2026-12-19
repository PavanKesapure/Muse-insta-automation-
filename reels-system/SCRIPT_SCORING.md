# Reel Script Scoring — QA gate v2 (har script, voice/render se PEHLE)

User rule (2026-12-14 09:10 IST): script generate hone ke baad score
karo, reference patterns se compare karo, correction chahiye to fix
karke rescore karo, tab proceed karo.

**v2 (2026-12-16, overnight wave 2C)** — wave-1 audit
(`goals/ai-tech-instagram-reels-channel/hidden_files/overnight_wave1_script.md`)
+ growth research 2026-12-16 se. Wajah: v1 rubric CTA stacking ko
reward karta tha, send-recipient aur proof-timing check hi nahi karta
tha, pace 35-45s mein lock tha, aur caption-ability /5 decorative thi —
isiliye ≥80 wale reels bhi median 54.6% skip / 17.3% watch-ratio par
the. v2 mein woh criteria + hard caps hain jinse script sach mein fail
ho sakti hai. Locked cheezein unchanged: EN @aionpaper.daily =
papercut-explainer, HI @kagazparai = paper-reel, alag topic/design per
account, voice = built-in TTS `avocado_v2:atlas` dono accounts par
(voice badal kar length fit kabhi nahi — words kaato).

## Rubric v2 — /100 (EN aur Hinglish dono alag score)

| # | Criterion | Max | Full marks kab | Hard cap |
|---|---|---|---|---|
| 1 | **Hook (0-2s)** | 20 | Payoff object frame 0 par; headline ≤6 words, mute par 1s mein padh jaye; specific number/scene; 3 hook variants likhe + chosen hook family log ki; **cold-audience test pass** (neeche) | Generic claim ("ye tool amazing hai") = ≤10; **cold-audience test fail = ≤10 (hard cap, REVISE)** |

### Cold-audience test (2026-12-19 nightly, data se)
Wajah: 93-94 score wale plain-words hooks par bhi skip 63.8-87.1% aaya —
rubric clarity check karta tha, ye nahi ki cold non-follower ko pehli
line se lage "ye mere liye hai". Line 1 (spoken + headline, dono ek hi
promise) tab pass jab inmein se kam se kam EK ho:
(a) **universal pain** jo bina niche ke samjhe (PC slow, paisa, time,
phone, job ki roz ki dikkat); ya
(b) **bada specific number/curiosity** jo non-niche viewer ko bhi roke
("8 hours audio, one request" type — apni ekmatra 6-share reel yahi thi).
Niche topic (students/devs/designers) ho to line 1 pehle universal
stakes bole, niche noun/proof line 2 se aaye. Sirf niche noun + "free"
line 1 mein = fail. `script_score.md` mein `hook_audience_scope:
universal|number-curiosity|niche` lazmi log karo taaki skip-rate scope
ke hisaab se measure ho sake (review 2026-12-26, ~14 reels).
| 2 | **Send design + pain** | 15 | Named recipient likhne se PEHLE ek line mein fix ("dost jiska kal exam hai"); spoken send line usi recipient ko naam se bole; topic recipient test pass kare; specific pain/fayda (student/job/paisa/exam) | Named recipient nahi = ≤6 |
| 3 | **Proof by 8s** | 15 | Pehla verified number/demo beat ≤8s par START ho; honesty catch/limit beat hai; har claim fact map mein primary source ke saath | Proof 12s ke baad = ≤7 |
| 4 | **Structure / open loop** | 10 | Loop hook mein khule, payoff par band ho; pattern interrupt ~3s; ek idea per beat; proof se pehle ka har beat stakes badhaye warna cut | — |
| 5 | **Clarity / mute test** | 10 | On-screen sequence akele story bole; sentences ≤12 words; atlas-TTS-safe (numbers words mein, tongue-twister nahi, symbols spell out) | — |
| 6 | **CTA hierarchy** | 10 | EK primary CTA (send; listicle/checklist mein save) + comment CTA (genuine question ya delivered keyword, neeche rule) + specific follow reason (kab / kya / kiske liye agla wala); loop visual rhyme hai, spoken ask nahi | Last 6s mein 3+ spoken asks = ≤5; comment CTA missing = ≤5; fake bait = 0 |
| 7 | **Pace / length** | 10 | Lane ke andar (neeche); visual change / motion sub-beat ≤2.5-3s; duration estimate atlas par ~2.3 words/sec | >45s = ≤4 |
| 8 | **Caption + SFX plan** | 10 | Caption pages 2-4 words, keyword/number highlighted, safe-zone respected (storyboard skill); har scene ke liye SFX cue sheet entry jo ek spoken word par anchored ho (type/anchor_word/offset_ms/gain_db) | SFX cue sheet nahi = ≤5 |

### Length lanes (pace criterion 7)
- **Morning test lane: 24-32s ≈ 60-75 words** (test lane — judge watch
  ratio + sends/reach par, raw views par nahi; ~14 reels ke baad review).
- **Evening repo lane: 32-42s ≈ 75-95 words.** Evening ko chup-chaap
  morning lane tak mat ghatao; repo listicle ko item count chahiye to
  42s tak theek hai.
- Overall allowed band 24-45s; 45s se upar hard cap (≤4/10 pace).
- Word budget atlas ki measured speed par: **~2.3 words/sec** (line gaps
  samet), purana 2.5 w/s estimate nahi — wahi scripts ko ~40s par le
  jata tha jab plan 35s ka hota tha.

### Text layers (hook text ka confusion khatm)
Do alag layers hain, dono ke alag limits:
- **Headline** (bada on-screen text): ≤6 words, sirf frame 0 / payoff /
  CTA par. Beech ke scenes mein headline-free ya chhota label.
- **Caption pages** (timed on-screen words, `captions.json`): 2-4 words
  per page, active word accent mein highlighted, number/keyword hamesha
  highlighted. Ye post caption (`caption.txt` / `caption_en.txt` /
  `caption_hi.txt`) se alag cheez hai — naam mix mat karo.

## Thresholds (gate)
- **>=80 — PROCEED**: voice/render par jao.
- **65-79 — REVISE**: kamzor criteria fix karke rescore; pass bina voice nahi.
- **<65 — REWRITE**: hook/structure dobara likho.
- **Koi bhi hard cap trigger = REVISE, total chahe kitna bhi ho.**
  Cap wali kamzori fix karke rescore karo; cap ko total se compensate
  karna banned hai.

## `script_score.md` mein lazmi log (har account, revision history ke saath)
- Har criterion ke neeche ek-line wajah + cap trigger hua ya nahi.
- Hook family (number / before-after / myth / named-audience /
  contrarian / effort-contrast) + 3 variants mein se chuna hua hook.
- Named recipient (ek line) + primary CTA type (send / save).
- Proof-start second (planned; voice ke baad actual storyboard re-time
  se confirm — reel-storyboard skill).
- Word count + estimated duration @2.3 w/s + lane (morning test /
  evening repo).
- Weekly review: score-vs-outcome aur skip-rate by hook family —
  bina iske rubric calibrate nahi hoga.

## Process + time guard
1. Script likho, reference pattern cite karo (reference_patterns.md se
   kaunsa pattern follow kiya), phir rubric par score karo.
2. Scoring + revision 25-min script checkpoint ke andar. Slot khatre
   mein ho to max EK revision, phir best version se proceed aur score
   report mein note karo — voice/render window kabhi mat khao. (Cap
   trigger par bhi yahi guard: ek revision mein cap fix karo, warna
   best version + cap report mein saaf likho — chhupao mat.)
3. Final scores har run report mein user ko dikhao.

## Comment CTA rule (locked, v2 mein hierarchy ke saath)
COMMENT CTA (user rule 2026-12-14 18:52 IST, 2026-12-15 morning run se
live): har reel comment CTA par khatm hoti hai — end-card visual +
spoken line, caption mein repeat. Do allowed forms, topic ke hisaab se:
(A) genuine question jo viewer sach mein answer kar sake (EN: "Tell me
in the comments — would you use this?" HI: "Comment mein batao — tum ye
use karoge?"); (B) useful keyword real value se juda (e.g. "Comment
REPO" / "Comment mein REPO likho") SIRF jab delivery sach ho: repo/tool
link caption mein + keyword comments ko link reply mile (DM aaye to
follow-first rule waisa hi). **Promise = delivery**: jo keyword bola,
wahi resource mile; no fake promises, no bait-and-switch, no "comment X
for part 2".
v2 hierarchy: comment CTA reach mechanic NAHI hai (sends hain) — isiliye
primary CTA send/save rehta hai, comment secondary, follow specific
reason ke saath, loop visual. Teeno-chaaro spoken asks aakhri 6s mein
thonsna ab marks kataata hai (criterion 6 cap), pehle marks deta tha.
