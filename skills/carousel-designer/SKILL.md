# carousel-designer — Paper-Brand Instagram Carousels

Customized for @aionpaper.daily (English) + @kagazparai (Hinglish), user-approved
2026-12-13. Architecture informed by MIT agent skills
[dean9703111/ig-card-generator](https://github.com/dean9703111/ig-card-generator)
(spec + lint gate + contact sheet + cover A/B) and
[idrsdev/instagram-carousel-generator](https://github.com/idrsdev/instagram-carousel-generator)
(design-token JSON → HTML → PNG); Hinglish copy patterns informed by
amanshakya1606/instagram-agent-skills (MIT). Renderer and templates are our own.

## System
- Design tokens: `~/workspace/tools/reels-system/carousel/tokens.json`
  (cream #F6EFE3, paper #FFFDF6, ink #1A1714, yellow #EDBD2E, stamp red #C8402A;
  Anton display, Archivo body, Noto Sans Devanagari fallback; 1080×1350 4:5).
- Renderer: `node ~/workspace/tools/reels-system/carousel/render.mjs --spec spec.json --out dir`
  → slide_01..NN.png + cover_variant_b.png + contact_sheet.jpg + alt_text.txt.
  QA lint built in: overflow, contrast ≥4.5, slide count 7–10, bait check.
  Non-zero exit = fix spec, never publish.
- Slide templates: `cover` (kicker, headline with **marker highlight**, sub, stamp),
  `comparison` (weak vs strong / myth vs sach), `list` (big number, headline, body,
  example strip), `steps`, `stat` (big number payoff), `recap` (checklist — the save
  slide), `cta` (stamp, headline, body, real question).

## Slide plan (8–10 slides, one idea per slide)
1. **Cover = poster hook**: number or concrete promise, ≤9-word headline, marker
   highlight on the payoff words, save stamp, swipe cue. Also write coverVariantB
   (different angle) for A/B.
2. **Second hook**: comparison/problem slide — Instagram re-serves unfinished
   carousels from slide 2, so it must hook on its own.
3–7. **Value slides**: list/steps/stat, ≤38 words each, one copyable example per slide.
8. **Recap checklist**: everything on one slide — this is what gets saved.
9. **CTA**: save + share stamp, one action for today, real question.
   **Never comment-keyword bait** ("comment X to get…") — banned in this system.

## Copy rules
- English (@aionpaper.daily): plain, concrete, no hype numbers without source.
- Hinglish (@kagazparai): Roman Hinglish like the reels, tech terms in English,
  short sentences, "tum" tone. Different topic per account (user rule 2026-12-14) — never a translation.
- Every factual claim verified against a primary source before writing; listicle
  tools/prices/limits re-checked on the day. No invented stats, no fake urgency.
- Dedupe: check `hidden_files/topic_log.jsonl` (30 days) across reels + carousels;
  log carousel topics there too with style `carousel-en`/`carousel-hi`.

## Caption (with reel-seo skill)
Keyword in first line, 2–3 line value summary, save/share prompt, real question,
3–5 hashtags (broad + niche + branded). Alt text from renderer output.

## Workflow
Trend research (shared with reels) → topic dedupe → slide plan spec JSON (EN + HI)
→ render both → QA lint PASS + view contact sheets → SEO captions →
**show user exact slides + captions, publish only after approval** →
publish via Instagram connector multi-file post (4:5, same aspect) → log topic.
Never auto-publish; never retry an uncertain publish without checking the profile.

## Timing
Render is light (~20s/version). Produce midday, outside 5–7 AM / 5–7 PM reel
production RAM windows. Proposed: produce 12:00 PM, approval, publish 1:00 PM IST
(user to confirm slot before daily schedule is created).

## Creativity layer v2 (user feedback 2026-12-13: "aur creativity add karo")
Design judgment informed by MIT agent skills: Dragoon0x/taste-skills (hierarchy,
visual-audit, typography systems), connerkward/ckw-design-skill (distinctive
direction, anti-generic-AI look), wshobson/agents visual-design-foundations
(type/spacing/icon systems); component patterns (progress bar, arrows) from
jeevanbavandla/instagram-carousel-skill. Reference devices adapted into
paper-brand language (not copied): nickname-per-item (@theromanknox),
strikethrough price/word trick (@piyush.glitch), asterisk texture + tag pill
(@techwithnandini.ai), stat/price framing cards (@bitbyybit).

Rules — every carousel must pass these before showing the user:
1. **Cover = visual metaphor, not just text**: giant ghost numeral, chat
   mockup showing the transformation, starburst sticker badge, halftone corner.
2. **One visual device per slide**, never the same device twice in a row
   (renderer lint enforces): `chat` (weak ✗ / strong ✓ bubbles + AI reply),
   `beforeafter` cards, `meter` (striped weak-vs-strong bars), `flow`
   (node → node diagram), checklist rows, marquee strip on CTA.
3. **Layout rhythm**: alternate card styles (paper / yellow / ink-black),
   tilt direction, tape position; oversized outlined numeral beside headline
   with a red nickname line ("— The Role-Setter").
4. **Hand-drawn layer**: doodle arrows pointing at swipe, spark/asterisk
   motifs, circled word `__word__`, strikethrough `~~word~~`, marker
   highlight `**word**`, scissors cut-line, progress bar on every slide.
5. **Fill the frame**: no empty bottom half — device block anchors to card
   bottom; if a slide looks plain at contact-sheet size, redesign it.
6. Readability is non-negotiable: contrast ≥4.5, body ≥38px, QA lint PASS,
   and view the contact sheet yourself before reporting.

## Day-by-day improvement protocol (user instruction 2026-12-13)
Daily slot LOCKED: produce 12:00 PM IST, publish target 1:00 PM IST, both
accounts, approval gate before every publish.
Logs (goal hidden_files): `carousel_performance_log.jsonl` (one row per
published carousel: date, account, topic, pillar, hook_type, cover_variant,
slides, url, metrics) and `carousel_improvement_log.md` (one dated entry
per day).
Every run, BEFORE designing:
1. Read both logs. Fetch insights-media for the most recent carousel on
   each account (and any row with metrics still null and age >= 20h);
   write metrics back into the performance log. Available metrics: views,
   viewers (estimated), likes, comments, shares, saves, reposts, follows,
   profile visits. Per-slide retention/swipe-through is NOT exposed by the
   connector — never claim it.
2. Diagnose: saves/views = save-worthiness, shares/views = shareability,
   follows = profile pull, comments = question quality. Compare cover
   variant, hook type, pillar, slide count against prior days (note age
   differences; older posts have had longer to accumulate).
3. Apply exactly ONE concrete improvement today (cover design/variant,
   hook wording, visual device variety, slide count, CTA wording, pillar
   rotation) and record hypothesis + change in the improvement log.
4. Alternate cover A/B across days when testing; change one variable at a
   time so the log stays interpretable.
Weekly (Sunday run): summarize the week to the user — best/worst carousel
per account, saves/shares trend, which improvements worked, next week's
test plan.

## Self-recheck + auto-publish (user instruction 2026-12-14 00:50 IST)
"Tum khud recheck karke approve kar diya karo" — this REPLACES the
user-approval gate for scheduled daily content (morning/evening reels +
1 PM carousel, both accounts). Muse self-rechecks and publishes without
waiting for user approval. Strict checklist, ALL must PASS before publish:
facts verified vs primary source, no invented claims; correct
account/style/language mapping (EN papercut @aionpaper.daily, Hinglish
paper-reel @kagazparai, carousel paper-brand); hook rule for reels
(payoff first 2s, pattern interrupt ~3s); voice correct (built-in TTS primary from 2026-12-16: Burnished Trophy avocado_v2:atlas both accounts via
voice.py --backend auto, or noted
Chatterbox/Kokoro fallback); QA lint pass
(dimensions, duration, audio levels, cover / carousel overflow+contrast);
caption SEO + no engagement bait/comment-keyword; contact
sheet/frames visually checked; topic not duplicate (30-day log).
Any check fails/uncertain: fix within slot and recheck, else HOLD publish
and message user with reason — never publish failing content. Uncertain
publish outcome: check profile before any retry, never blind-retry.
After publishing, report to user with live links, preview files, and what
was checked. Earlier approval-gate lines above are superseded by this.

## Creativity layer v3 (user feedback 2026-12-14: "carousels pasand nahi aa rahe, creative nahi hai, khatarnak level ke improve karo")
Gap vs references (@bitbyybit full-bleed AI hero art + mascot, @theromanknox dark
drama + poster type, @techwithnandini.ai avatar brand, @piyush.glitch minimal
poster): v2 was flat CSS text cards, no real imagery, repetitive layout, weak
cover. V3 fixes with ART-FIRST design. Additional design patterns adapted
(attribution): patrick-fu/frontend-harness-slides (MIT, style recipes/kinetic
type), nexu-io/openmotion (Apache-2.0, paper-collage composition 6-8 pieces),
agentara/skills torn-paper-collage-poster (MIT, style DNA), diaryofamademan/skills
mascot-system (MIT, mascot bible + drift gate), iifzx/design-garden (MIT,
anti-repeat ledger), ArnavPuri/designskills (MIT, contact-sheet critique loop).

V3 rules (renderer tokens v3, QA lint enforces plain cover ban):
1. **Cover = full-bleed AI art** (`coverArt` template): generated cut-paper hero
   illustration fills the slide, poster headline ≥118px Anton on top with red
   highlight word + yellow offset shadow, sub on paper pill, star-pill proof
   (stars/number), starburst badge. Plain text cover is BANNED (lint fails).
2. **Mascot every carousel**: Paper Robot (boxy cream paper robot, glowing
   yellow lightbulb antenna, ink outlines, yellow+red chest panels). Locked
   prompt block in tokens.json `mascot.promptBlock`; reuse approved art,
   generate fresh scene art per topic (Antigravity/media gen, textless art,
   HTML type on top). Drift check: bulb, boxy head, palette — regenerate
   failures, never patch.
3. **Art on ≥half the slides**: `hero` (art strip + giant number + poster
   name), `window` (browser/GitHub mockup + terminal), `ctaArt` (full-bleed
   celebration art). Alternate art crops/positions; never same crop twice.
4. **One dark-drama slide** (`darkStat`): ink-black bg, giant stat ($0/₹0),
   yellow poster headline, price-tag strikethrough — rhythm break like
   @theromanknox/@bitbyybit dark covers.
5. **Layout variety mandatory**: coverArt → darkStat → hero → window → hero →
   timeline → window → recap → ctaArt is the proven v3 rhythm; vary order by
   topic but never two identical layouts in a row, never all-card slides.
6. **Poster typography**: headlines ≥84px Anton uppercase with offset shadow,
   nickname line, star-pill proof on every list item, body ≥45px.
7. **Anti-repeat ledger**: log cover layout family + metaphor + dominant art
   in improvement log; do not repeat same cover family two days running.
8. Art generation: 3-4 textless images per carousel max (cover hero, scene,
   mascot poses, CTA), shared EN/HI. Prompt: topic metaphor + mascot bible +
   promptBlock, empty cream space where headline sits. Verify art visually
   (no garbled text/logos) before render; fallback to previous approved art
   bank, never publish plain cover.
Proof v3: goal files/carousel-proof-v3/ (EN+HI, QA PASS, user review pending
before first v3 publish; daily schedule uses v3 from 2026-12-15).

## Design system v4 (user feedback 2026-12-14: "fonts and colors mai aur improvement, creativity as professional Canva designer and poster designer")
Informed by MIT design skills ArnavPuri/designskills (poster-design/social-media-graphic: composition, type hierarchy, safe zones), yanliudesign/mono-color-skill (one/two-ink editorial, duotone, halftone, active negative space, 5-12x type scale jump, ≤3 type voices), howardz27/poster-generator-skill (visual grammar cards, hierarchy extraction, decorative restraint).

Typography (all OFL, google/fonts; setup.sh downloads):
- Display: Anton (condensed poster) + Archivo Black (giant numerals/names)
- Body/UI: Space Grotesk (tech grotesk) / Archivo alt; Label: Bebas Neue
- Script accent: Caveat via `^word^` (max 1 per slide, human marker note)
- Serif accent: Fraunces (editorial pull-quotes); Outline type: `^^word^^`
- Devanagari: Baloo 2 display (bold rounded, matches Anton energy) + Hind body
  (Indian Type Foundry), Noto Sans Devanagari fallback.
- Scale: cover 148 / poster 104 / headline 88 / body 46 / label 36;
  5-12x jump cover vs body; max 3 type voices per slide; tight leading
  (.98-1.03 display, 1.4 body), letter-spacing labels 2-3px.

Color: pillar palettes in tokens.json `palettes` (spec `palette` field),
never same cream/yellow daily, never same palette two days running:
paper-classic (brand), cobalt-pop (GitHub/repos: cobalt+signal red two-ink),
mint-money (money/jobs), aubergine-ai (AI concepts), terracotta-myth
(myth/history), safety-gadget (gadgets/news), rose-student (students/prompts).
Each: substrate, ink, accent, signal, accent2, gradient-mesh trio.
Contrast QA ≥4.5 enforced. Paper identity thread stays: torn edge, tape,
mascot, ink outlines, stamp badges.

Composition: double poster frame + grain + side index rail on every slide,
gradient-mesh background, duotone-tinted art strips, focal point top-third
on covers, sticker/badge at rule-of-thirds intersection, negative space
controlled (fill frame, no dead bottom), dark/light rhythm (one dark slide).
Proof v4: goal files/carousel-proof-v4/ (cobalt-pop, QA PASS both, user
review pending; daily uses v4 from next run).

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Supersedes same-topic/adapted-version instructions. Each account gets its OWN
carousel topic (different pillar where possible; EN global audience, HI desi
angles) and its OWN design: different pillar palette (never same palette both
accounts same day; never same palette two days running per account), different
cover composition/template variant, different mascot pose/art, different slide
order/template mix, EN Anton/Space Grotesk vs HI Baloo 2/Hind. EN and HI must
not look like translations. Anti-repeat ledger and improvement loop are
per-account. Dedupe across both accounts + today's reels + 30-day log, logged
per account.

## ANTI-SAMENESS v5 (user feedback 2026-12-14 14:14 IST: "ye tho same bana diya bus color change kiya hai aur topic creativity kaha hai")
Palette swap on the same template skeleton is BANNED. Different topic + different
color with identical layout grammar = FAIL, do not show/publish.
1. **Format family per account, rotating daily**: each carousel declares
   `spec.format` — `case-file` (dark editorial detective: caseCover/evidence/
   interrogation/verdict), `comic-strip` (bright panels + speech bubbles + diary:
   comicCover/comicDay/diary/comicCta), `poster-listicle` (coverArt/hero/window/
   darkStat/timeline/recap/ctaArt), plus visual-dictionary, split-screen, diary,
   before-after, timeline-story as built. Renderer lint enforces skeleton matches
   format family.
2. **The two accounts never share a format on the same day**, and neither account
   repeats yesterday's format. Log format + palette + cover concept per account in
   improvement log; rotation is per-account.
3. **Topic creativity gate**: no plain generic listicle titles. Every topic needs
   a twist + visual metaphor driving every slide (detective case, 7-day desi story,
   myth courtroom, time-machine diary...). If the concept could be swapped between
   accounts by recoloring, rewrite it.
4. **Art direction differs per account**: different scene, mascot role/costume,
   lighting/palette world (e.g. noir evidence board vs bright kitchen comic).
   Antigravity art per carousel; never reuse the other account's art crops.
5. **Creativity check in self-recheck** (all must pass): format differs from other
   account today AND from own yesterday; slide count or layout grammar differs;
   cover concept unrelated; side-by-side contact sheets do not look like recolors.
   Any fail = redesign before publish, hold if slot cannot fit.
Proof v2 test: goal files/carousel-test-v2/ (EN case-file "Your AI Is Lying To
You" 8 slides noir; HI comic-strip "Mummy Ko AI Sikhaya — 7 Din" 9 slides bright).

## ART WITHOUT ANTIGRAVITY (2026-12-14, quota exhausted)
Primary art = Muse native `media.generate_image` (verified poster quality,
mascot bible followed, textless, no watermark) + local SVG library
(`~/workspace/tools/reels-system/art/svg/`: mascot poses, props, scenes) +
CSS devices. Full workflow/verdicts: `~/workspace/tools/reels-system/art/README.md`.
Antigravity is OPTIONAL only when quota returns — never block, never wait.
Prompt: subject in lower half, empty cream top for headline; view every
image before use; Pillow-pad top if subject too high. Plain cover still banned.

## ANIMATED COVER (user idea 2026-12-14: "carousel ke first slide gif bana sakte hai")
Feasible: Instagram carousels accept MP4 video slides mixed with images (same
aspect/size 1080x1350; every video needs a --cover image). GIF files are NOT
uploadable — animated cover = short looping MP4. Tool:
`python3 ~/workspace/tools/reels-system/carousel/animate_cover.py --cover slide_01.png
--out cover_animated.mp4 [--gif preview.gif]` (~27s CPU, 4s/30fps/muted/H.264,
~3MB). Animation: first frame = exact static cover (grid thumbnail), breathing
zoom + parallax drift, SWIPE starburst sticker slap-in, sparkles, seamless loop.
Publish: post-feed --file cover_animated.mp4 --cover slide_01.png --file slide_02.png...
(cover order follows videos). Use as daily improvement option (alternate days /
A-B vs static, log in improvement log); fallback static cover if animation QA
fails — never block publish. QA: ffprobe 1080x1350/4s, frames contact check,
headline readable throughout, loop smooth.

## FORMAT FAMILIES v6 (2026-12-16 overnight wave 2A — dict + ledger implemented)
Renderer now has **5 implemented families** (lint `FAMILIES` is the authority;
tokens `formatsImplemented` mirrors it): `case-file`, `comic-strip`,
`poster-listicle`, `visual-dictionary`, `khata-bahi`. Names in tokens
`formats` without a FAMILIES entry (split-screen, diary, before-after,
timeline-story) are **planned only — lint now fails them loudly** instead of
passing then crashing. Never declare an unimplemented format in a spec.
- **visual-dictionary** (`dictCover/dictEntry/dictCheatSheet/dictCta`): A–Z
  side tabs auto-built from entry words (active letter highlighted), ruled
  entry card (word, pron/part-of-speech, Fraunces headline, definition,
  Caveat "paper picture", fact chip, example quote, auto NEXT ENTRY footer),
  dark cheat-sheet index (`items` as "Term = definition"), CTA checklist +
  question (no art needed). Entry `art` renders as a ≤175px strip — keep the
  subject centred; long words auto-shrink. Best for AI-concepts pillar,
  glossary/volumes, save-magnet cheat sheet.
- **khata-bahi** (`ledgerCover/ledgerPage/ledgerCta`): ruled ledger page,
  red margin line, torn bottom edge, blue-ink Caveat `inkNote`, `amountCol`
  side column (becomes a horizontal ink strip on art pages), PAID/CHECK
  `stamp`, `dark:true` page = the dark-drama slide, faint ₹ ghost fills
  short pages. Baloo 2 headlines. Best for money/dukaan/desi-practical
  topics, step-by-step hisaab stories.
- Lint v6: true **visible-word count** (string values only, not JSON keys;
  hard cap 55/slide incl. labels+chips — the ≤38-word body rule stays copy
  guidance), cover headline **≤9 words enforced on all cover types**,
  unknown template type / unimplemented format / skeleton mismatch /
  **missing art file** all fail fast before Chrome launches with the known
  lists printed. Art required: dictCover, ledgerCover, ledgerCta.
- Proof (test only, placeholder art from 2026-12-15, NOT publishable):
  goal `files/carousel-overnight-test/rendered/{en,hi}/` + `spec_*.test.json`
  — both 9 slides, QA PASS, contact sheets checked side by side (dictionary
  tabs vs ledger margin = genuinely different grammars). Noon run: generate
  fresh hero art, point spec `art` at it, re-render, then publish flow.

## FORMAT FAMILIES v7 (2026-12-16 overnight wave 6A — split-screen + ticket/receipt implemented)
Renderer now has **7 implemented families** (lint `FAMILIES` is the authority;
tokens v6 `formatsImplemented` mirrors it): case-file, comic-strip,
poster-listicle, visual-dictionary, khata-bahi, **split-screen**,
**ticket-receipt**. Still planned only (lint fails them loudly): diary,
before-after, timeline-story. Never declare an unimplemented format.
- **split-screen** (`splitCover/splitRound/splitScore/splitCta`): myth-vs-sach
  rounds. Cover = full-bleed art + MYTH ✗ / SACH ✓ mini-panels + VS medallion.
  Round = dark hatched myth panel over torn seam, cream sach panel below, VS
  medallion on the seam, tally pips (`rounds`, `mythWins`, `sachWins`) beside
  the round tab; fields `myth/mythBody/sach/body/note/stamp`, optional `art`
  thumb inside the sach panel, `mythLabel/sachLabel` override (e.g. BEFORE/
  AFTER, GALAT/SAHI). `splitScore` = dark-drama scoreboard, `items` as
  "claim = truth" (✗ claim → truth) — the screenshot/save slide. Best for
  myth-vs-sach pillar, misconception busting, Hinglish desi beliefs. Keep
  myth/sach heads short (≤6 words) — stamp sits bottom-right of sach panel
  and body auto-pads around it.
- **ticket-receipt** (`ticketCover/ticketReceipt/ticketTotal/ticketCta`):
  perforated ticket/receipt paper (side punch holes, serrated top/bottom).
  Cover = ticket card over full-bleed art with vertical ADMIT ONE stub
  (`stub`, `seat`, `serial`), barcode. Receipt = serial + meta line, scissors
  tear-line, dotted-leader rows (`items` as "Label = value"), double-rule
  `total`/`totalLabel`, body, blue-ink `note`, barcode + `footer`, optional
  PAID `stamp` and ≤140px `art` strip. `ticketTotal` = dark-drama giant
  total + cream receipt rows + stamp. Best for free-stack/bill/itemised-cost,
  "your AI bill", price-breakdown and admit-one event topics. Receipt copy
  budget is tight: ≤4 rows + short body + note, visible words ≤55 incl.
  serial/footer — trim footer/body first when lint flags density.
- Lint v7: cover-headline ≤9 words and art-required now also cover
  splitCover/splitCta/ticketCover/ticketCta; overflow check includes
  split-panel/ticket-paper/receipt-row/score-row; index rail suppressed for
  both new families (seam/perforation own the edges); alt text uses
  myth→sach / total where headline/body are absent.
- Proof (test only, placeholder art from 2026-12-15, NOT publishable):
  goal `files/carousel-wave6-test/` — `spec_split.test.json` (HI myth-vs-sach,
  terracotta-myth, 9 slides) + `spec_ticket.test.json` (EN free-stack receipt,
  mint-money, 8 slides), both QA PASS, contact sheets viewed (torn seam/VS/
  pips vs perforation/dotted leaders/barcode = genuinely different grammars,
  neither a recolor of dict/ledger), regression re-render of wave-2A
  visual-dictionary spec QA PASS. Noon run: fresh hero art before any publish.

## FORMAT FAMILIES v8 (2026-12-16 overnight wave 8A — diary + before-after implemented)
Renderer now has **9 implemented families** (lint `FAMILIES` is the authority;
tokens v7 `formatsImplemented` mirrors it): case-file, comic-strip,
poster-listicle, visual-dictionary, khata-bahi, split-screen, ticket-receipt,
**diary**, **before-after**. Only `timeline-story` remains planned (lint fails
it loudly). This supersedes the v6/v7 "diary, before-after planned" lines.
Never declare an unimplemented format.
- **diary** (`diaryCover/diaryEntry/diaryRecap/diaryCta`): personal journal —
  spiral binding rings down the left gutter, dotted-grid page, date header
  (`date` DIN 1, `dateSub` weekday/context, `mood` 1–5 dots + `moodLabel`),
  Caveat handwritten `body`, sticky-note `note`/`sub`, polaroid `art`+`caption`
  strip, handwritten ☑ `items`, circular date badge on cover
  (`dateDay`/`dateMon`). `diaryEntry dark:true` = night entry (ink page,
  yellow date) — use as the dark-drama slide; `diaryRecap` is always night:
  `items` as "Din 1 = lesson" + `moodTrail` [2,3,4,3,5] dot columns — the
  screenshot/save slide. Best for Hinglish desi journey/7-day story, student
  diary, "maine try kiya" first-person arcs. Entry copy budget: headline
  ≤2 lines + body ≤4 handwritten lines; pick ONE of art/items/sticky-note
  stack (art+items+note overflows). NOTE: legacy comic-strip template also
  named `diary` still exists inside comic-strip only — skeleton lint rejects
  it in diary format; new diary specs must use diaryEntry etc.
- **before-after** (`baCover/baPair/baDelta/baCta`): transformation slider —
  the SAME art both sides, left grey/sepia "before", right vivid "after",
  vertical slider line + ‹ › handle at `slider` % (18–82, default 50; vary
  per slide so the slider visibly moves). Cover/CTA = full-bleed split-filter
  art, BEFORE/AFTER chips + handle low (below text block). `baPair` = slider
  frame + before ✗ / after ✓ panels + `metricFrom → metricTo` delta bar
  (from struck through) + `progress`/`progressLabel` track + optional Caveat
  `note` (frame auto-shrinks when note present). `baDelta` = dark-drama giant
  `delta` + `items` as "Fix = before → after" — the screenshot slide. Art
  required on baCover/baPair/baCta. Best for prompt fixes, workflow/tool
  transformations, "same X, better Y" — metrics must be honest/qualitative
  unless sourced; never invent % improvements. Distinct from split-screen:
  split = two claims fighting (myth/sach panels, VS); before-after = one
  thing transforming (slider, grey→colour, delta bar).
- Lint v8: cover-headline ≤9 words + art-required cover diaryCover/baCover/
  diaryCta/baPair/baCta; missing-art is now FATAL pre-Chrome for every family
  (was render-then-fail); overflow check includes diary-page/ba-panel/ba-row/
  recap-row/sticky; index rail suppressed for both families (spiral/slider
  own the edges); alt text falls back to delta/after.
- Proof (test only, placeholder art from 2026-12-15, NOT publishable):
  goal `files/carousel-wave8-test/` — `spec_diary.test.json` (HI 5-din AI
  diary, rose-student, 8 slides incl. night entry + mood-trail recap) +
  `spec_beforeafter.test.json` (EN prompt fixes slider, aubergine-ai, 8
  slides), both QA PASS, contact sheets viewed side by side (spiral/dotted
  page/mood dots vs grey→colour slider/delta bar = genuinely different
  grammars, neither a recolor of ledger/split), regression re-render of
  wave-6A split-screen spec QA PASS, negative lint verified (timeline-story,
  skeleton mismatch, missing art all fail fast). Noon run: fresh hero art
  before any publish.

## FORMAT FAMILIES v9 (2026-12-16 overnight wave 9A — timeline-story implemented, 10/10)
Renderer now has **all 10 families implemented** (lint `FAMILIES` is the authority;
tokens v8 `formatsImplemented` mirrors it): case-file, comic-strip,
poster-listicle, visual-dictionary, khata-bahi, split-screen, ticket-receipt,
diary, before-after, **timeline-story**. No planned-only formats remain; an
unknown format still fails lint loudly. This supersedes the v6/v7/v8
"timeline-story planned" lines.
- **timeline-story** (`tlCover/tlStop/tlMap/tlCta`): route-line journey —
  thick ink route line with station nodes (done=red, current=yellow enlarged,
  upcoming=paper) down the left gutter (right edge on cover/CTA), station
  progress track on top of each stop, giant Archivo Black `year` badge +
  Bebas `era` label, tilted stop card, Caveat `note`, yellow NEXT STOP →
  pill (`next`), ghost year bottom-right. Fields: `stop`/`stops` (1-based,
  drive nodes+track), `yearFrom`/`yearTo` range badge on cover, optional
  `art` strip on a stop (≤225px, headline/body auto-shrink), `dark:true`
  stop = dark-drama slide. `tlMap` = always-dark route map, `items` as
  "Year = what happened" on a cream line with yellow nodes — the
  screenshot/save slide. `tlCta` = terminus sign (`kicker`) + all nodes done.
  Best for history/evolution arcs ("75 years, 5 stops"), year-by-year tool
  growth, roadmap stories. NOTE: legacy poster-listicle template `timeline`
  (events list) still exists inside poster-listicle only — skeleton lint
  rejects it in timeline-story; use tlStop. Dates/claims must be verified
  like any fact; never invent a year milestone.
- Lint v9: cover-headline ≤9 words + art-required cover tlCover/tlCta;
  overflow check includes tl-card/tl-row; index rail suppressed (route line
  owns the edge); alt text falls back to year.
- Proof (test only, placeholder art from 2026-12-15, NOT publishable):
  goal `files/carousel-wave9-test/` — `spec_timeline.test.json` (EN AI history
  1950→2022, terracotta-myth, 8 slides incl. dark 2017 stop + route map),
  QA PASS, contact sheet viewed (route line/station nodes/year badges =
  genuinely different grammar from diary spiral / BA slider / ledger margin),
  regression re-render of wave-8A diary spec QA PASS, negative lint verified
  (legacy `timeline` skeleton mismatch + missing tlCover art fail fast).
  Noon run: fresh hero art before any publish.
