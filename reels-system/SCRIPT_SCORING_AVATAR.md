# Script Scoring — QA gate (har script, voice/render se PEHLE)

Pavan ka rule (2026-12-14): script analyse karke score karo, improvement
chahiye to pehle fix karo — phir voice, phir render. Video sahi ho aur
script/voice kamzor ho, to reel flop hai.

## Rubric — /100

| # | Criterion | Max | Full marks kab |
|---|---|---|---|
| 1 | **Hook** (pehle 1.5s) | 20 | Payoff/dard frame 0 par, specific scene/number, curiosity gap — viewer rukna chahe. Generic claim ("X is amazing/goldmine") = aadhe marks max |
| 2 | **Structure** | 15 | Open loop hook mein khule, beech mein band ho; pattern interrupt har ~7s; beats 9–12, ek idea per beat |
| 3 | **Clarity / spoken rhythm** | 15 | Simple words, ek line = ek saans, bolne par natural; koi line padhne jaisi nahi |
| 4 | **Proof / credibility** | 15 | Asli number/screen/step dikhe; illustrative number labelled; honesty beat (limitation khud bolo) |
| 5 | **Emotion / desi pain** | 15 | India-specific dard (train, job, paisa, exam, ghar) ya universal dard specific scene mein; "ye to mere saath hua" feeling |
| 6 | **CTA** | 10 | Keyword 1-in-3 rotation + share line ("us dost ko bhejo…"); CTA value clear (exact prompt/kit milega) |
| 7 | **Length / pace** | 5 | EN 105–120 words/40s (~180–200 wpm), Hindi 90–100; pauses ≤0.4s |
| 8 | **Caption-ability** | 5 | Har beat ka pill headline ≤7 words, ek phrase highlight ho sake |

## Thresholds (gate)

- **≥80 — SHIP**: voice/render par jao.
- **65–79 — REVISE**: kamzor criteria fix karke dobara score; bina pass voice nahi.
- **<65 — REWRITE**: hook/structure dobara likho; purani script par render waste hai.

## Process

1. Script likho → rubric par khud score karo, har criterion ke neeche ek-line wajah.
2. Score file production folder mein rakho (`SCRIPT_SCORE.md`).
3. Pass (≥80) ke baad hi voice. Voice ke baad pace check: wpm 180–200,
   pause >0.4s ho to line chhoti karo ya gap trim karo.
4. Pavan ko score summary dikhao jab woh script par feedback de.
