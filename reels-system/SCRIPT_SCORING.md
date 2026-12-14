# Reel Script Scoring — QA gate (har script, voice/render se PEHLE)

User rule (2026-12-14 09:10 IST): script generate hone ke baad score
karo, reference patterns se compare karo, correction chahiye to fix
karke rescore karo, tab proceed karo. Adapted from avatar-kit
SCRIPT_SCORING.md; CTA criterion changed to this channel's no-bait rule.

## Rubric — /100 (EN aur Hinglish dono alag score)

| # | Criterion | Max | Full marks kab |
|---|---|---|---|
| 1 | **Hook** (pehle 2s) | 20 | Payoff visual + bada hook text frame 0 par, specific number/scene, curiosity gap; generic claim ("ye tool amazing hai") = aadhe marks max |
| 2 | **Structure / open loop** | 15 | Hook mein open loop khule, payoff se pehle band ho; pattern interrupt ~3s; ek idea per beat; catch/limit beat hai |
| 3 | **Clarity** | 15 | Simple words, ek line = ek saans, TTS par natural; muted on-screen text se story samajh aaye |
| 4 | **Proof / numbers** | 15 | Asli verified number/step/demo beat; har claim fact map mein primary source ke saath; honesty beat (limit khud bolo) |
| 5 | **Audience pain** | 15 | Normal user/student/job/paisa/exam ka specific dard ya fayda; "ye mere kaam ka hai" feeling |
| 6 | **CTA** | 10 | Ek real question ya loop ending; save/share layak takeaway; ZERO engagement bait / comment-keyword |
| 7 | **Pace** | 5 | 35-45s, ~90-115 words, sentences short; visual change har 3-4s planned |
| 8 | **Caption-ability** | 5 | Har beat ka on-screen text <=5 words, ek phrase highlight ho sake; spoken keyword pehle 5s mein |

## Thresholds (gate)
- **>=80 — PROCEED**: voice/render par jao.
- **65-79 — REVISE**: kamzor criteria fix karke rescore; pass bina voice nahi.
- **<65 — REWRITE**: hook/structure dobara likho.

## Process + time guard
1. Script likho, reference pattern cite karo (reference_patterns.md se
   kaunsa pattern follow kiya), phir rubric par score karo — har
   criterion ke neeche ek-line wajah. Score `script_score.md` run
   folder mein (EN + HI dono, revision history ke saath).
2. Scoring + revision 25-min script checkpoint ke andar. Slot khatre
   mein ho to max EK revision, phir best version se proceed aur score
   report mein note karo — voice/render window kabhi mat khao.
3. Final scores har run report mein user ko dikhao.
