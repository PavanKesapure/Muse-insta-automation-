# AI Tech Instagram Reels Channel — Plan

Created 2026-12-13 at the user's request. Category: AI / tech, two
accounts (English + Hinglish). LOCKED styles (2026-12-13 17:21 IST):
@kagazparai = paper-reel, @aionpaper.daily = papercut-explainer.
Opus kinetic NOT used. See locked mapping at the end of this file;
earlier rotation/kinetic notes below are superseded.

## Account kit (pending user choice + signup details)

Recommended brand: **Kagaz Par AI** — paper + AI in one Hinglish name,
fits papercut visuals and is easy to say/remember.
Handle candidates to try in order at signup (availability only confirmed
inside Instagram's signup flow): @kagazparai, @kagaz.par.ai,
@kagazparai.tech, @cutpaper.ai.hindi
Avoid "KagazAI" alone: existing projects already use that name.

- Display name: Kagaz Par AI | AI Tech Reels
- Category: Creator / Digital creator
- Bio draft:
  Roz 2 AI tech reels, Hinglish mein ✂️
  Kagaz par samjhaya, 40 second mein
  Subah 7 • Shaam 7
- Profile picture concept: bold paper-cut "AI" letters on cream paper,
  one yellow accent, readable at tiny size.
- Highlights: AI Tools, Gadgets, Samjho AI, Trending

Account creation needs the user's own email or phone, a password they set
through secure entry (never in chat), and possibly an OTP/CAPTCHA only
they can complete. After signup: switch to Creator account, then link via
Meta Accounts Center so Muse can publish. Publishing always shows the
exact video + caption + cover for the user's approval first.

## Daily schedule (Asia/Kolkata)

Morning run 05:00 → publish target 07:00. Evening run 17:00 → 19:00.

| Time (slot +) | Step |
|---|---|
| 0:00 | Trend research: Instagram reels + X trends in AI/tech, plus web verification of claims against primary sources |
| 0:20 | Topic scoring + pick (see below), check 30-day topic log for duplicates |
| 0:30 | Hinglish script, 35–45s, hook in first 2 seconds |
| 0:40 | Storyboard v1, then improvement pass (checklist below) |
| 0:55 | Voice (Kokoro Hindi by default; approved deep voice when user supplies takes) |
| 1:05 | Render: papercut-explainer or opus kinetic per rotation |
| 1:40 | QA: frames, captions, audio levels, fact check, cover frame |
| 1:50 | Send exact video + caption + cover to user for approval |
| 2:00 | Publish on approval; if no approval, hold — never auto-post unseen |

Style rotation (recommended, pending user confirmation): one reel per
slot, two per day; morning/evening styles swap daily so both styles post
every day. Papercut renders ~27 min for ~27s; kinetic ~9 min of frames.
Making both styles in every slot (4/day) is possible but duplicates the
topic and doubles render load.

Kinetic note: opus kinetic is natively landscape; the demo used blurred
padding. Before it becomes a daily vertical format, adapt its template to
native 1080×1920. Until then, padded vertical only.

## Topic research rules

- Sources: Instagram trending reels (AI/tech), X trends/posts, then
  primary sources (company blogs, papers, product pages) to verify.
- Score each candidate: trend strength, Hinglish audience fit, visual
  potential in paper/kinetic style, fact confidence, evergreen value.
- Never copy another creator's script, visuals or hook wording; trend is
  a topic signal, not material to reuse.
- No unverified claims, fake prices/dates, or engagement bait
  ("comment X" style CTAs are out; ask a real question instead).
- Log every topic + angle + style + publish link in the topic log;
  no repeat topic within 30 days unless a genuinely new development.

Content pillars: new AI tools/features, AI samjho (concepts in simple
Hinglish), gadgets + chips, AI news that affects normal users,
myth vs sach.

## Storyboard improvement pass (every reel)

1. Hook: first frame + first line create a question in ≤2 seconds.
2. One idea per scene; visual change every 2–3 seconds.
3. On-screen text ≤5 words per beat, readable on mobile.
4. Captions word-timed; numbers shown as big counters/stamps.
5. Payoff before the last 3 seconds; ending loops back to the hook.
6. Cover frame = strongest single frame + 3-word title.

## Caption template

Line 1: hook question in Hinglish.
Line 2: one-line takeaway + real question for comments.
Hashtags: 3–5 fitting tags on one line (e.g. #AI #TechHindi #Hinglish).

## Weekly review

Every Sunday: compare views/saves/shares by style, slot and pillar;
double down on what works, retire what does not; report to user.

## Update 2026-12-13: two accounts + voice bar

User wants TWO accounts: one English, one Hinglish, same AI/tech category
and styles. Proposed brand pairs (user to select):
1. AI on Paper (@aionpaper.daily) + Kagaz Par AI (@kagazparai) — recommended, same concept both languages.
2. PaperTech Daily (@papertech.daily) + Kagaz Tech Hindi (@kagaz.tech.hindi)
3. CutPaper Tech (@cutpaper.tech) + AI Kagaz Wala (@aikagazwala)
Handle availability is only confirmed inside Instagram signup.

Email: no email is available to Muse (Gmail not connected, none on file).
Accounts must be created on the user's own email/phone for ownership and
recovery; password set by user via secure entry, OTP/CAPTCHA by user.
One email per Instagram account (Gmail +alias can separate the two).

Voice bar: ElevenLabs-level, deep/powerful. Kokoro Hindi (current) is
below that bar. Options: (a) user's ElevenLabs account/API via secure
vault — best quality, paid per character, English+Hindi voices;
(b) local upgrade (XTTS/F5/Chatterbox class) — free but CPU-slow on this
VM and quality varies by language; (c) Kokoro with heavy audio mastering
as interim. Pending user choice; produce A/B voice samples before locking.

Schedule implication: each slot then produces EN + Hinglish versions of
the same topic (shared research/storyboard, separate script/voice/render).
Morning papercut x2 renders is the tightest fit inside 05:00-07:00.

Selected 2026-12-13 by user: English = AI on Paper (@aionpaper.daily),
Hinglish = Kagaz Par AI (@kagazparai). Profile pictures prepared:
files/dp_ai_on_paper.jpg and files/dp_kagaz_par_ai.jpg (1080x1080,
paper cream + ink + yellow accent, circle-crop safe).
Bios: EN "AI & tech, explained on paper ✂️ 2 reels daily, 40 seconds each. 7 AM • 7 PM" /
HI "Roz 2 AI tech reels, Hinglish mein ✂️ Kagaz par samjhaya, 40 second mein. Subah 7 • Shaam 7"
Cross-link each account in the other's bio.

Voice stack LOCKED 2026-12-13 18:34 IST by user: Chatterbox is the
default voice (voice.py --backend auto = Chatterbox, Kokoro loud-WARN
fallback only on failure/timeout or publish-target risk). English frozen
exactly as approved sample (V3, exaggeration 0.7, cfg 0.5, temp 0.8) —
user: English mat change karna. Hindi upgraded to dedicated finetune
ResembleAI/Chatterbox-Multilingual-hi (MIT, t3_hi 2.14GB +
shared V3 s3gen decoder; s3gen_v3 downloaded but loader-incompatible) with slower pacing (exaggeration 0.65, cfg 0.3, temp 0.7),
Devanagari say-text. Locked order: script lock -> both voices
sequentially -> renders; never parallel with renders.
Samples (48kHz, ~-14.5 LUFS, TP -1.0): chatterbox_en_sample.wav 4.44s,
chatterbox_hi_sample.wav 5.28s, vs Kokoro baselines 6.21s/7.08s in
~/workspace/your_files/voice_samples/. Measured RTF ~29.5-29.8 on CPU,
peak RSS ~5.5GB: a 40s reel voice takes ~20min per language (~41min
both incl. model loads). Fits the 2h slot only if voices generate right
after script lock, before renders, nothing heavy in parallel; otherwise
Kokoro fallback (~1min). MIT license, PerTh watermark in output.
Chatterbox pace is notably faster than Kokoro on identical lines.

## LOCKED style mapping (user correction 2026-12-13 17:21 IST — supersedes all earlier style plans)

- Hindi/Hinglish account **@kagazparai** (Kagaz Par AI) = **paper-reel**
  style (haiderfarooq3/paper-reel: box mascot, screwed headline sign,
  rubber stamps, counters, word-by-word paper caption chips).
  Skill: `~/workspace/custom-skills/paper-reel/SKILL.md`
- English account **@aionpaper.daily** (AI on Paper) =
  **papercut-explainer** style (0xS4N4TG/papercut-explainer: layered
  cut-paper dioramas, Remotion; render `--concurrency=1
  --image-format=png`, short-path TMPDIR on disk).
  Skill: `~/workspace/custom-skills/papercut-explainer/SKILL.md`
- **Opus kinetic is NOT used for these accounts.** The 2026-12-13 evening
  kinetic reel was rejected by the user on style and must not be published.

Both accounts were created 2026-12-13 (Creator accounts, DP + bio set,
0 posts). Instagram linking for publishing still pending; nothing posts
without the user's approval of the exact video + caption + cover.

### Per-slot production (both slots, every day)

Each slot (05:00 → publish target 07:00; 17:00 → 19:00 IST) produces
BOTH versions of the same researched topic:
1. Shared: Instagram + X trend research, primary-source verification,
   topic scoring + 30-day dedupe, storyboard core + improvement pass.
2. Separate per account: script (English / Hinglish), voice, render,
   caption, cover, QA, and user approval.
   - EN papercut render is the long pole (~27 min for ~27s demo);
     start it first or budget accordingly. Paper-reel is faster (~6-9 min).
   - Renders sequential only (RAM-tight VM).
3. Files per run folder: `video_en_papercut.mp4`, `video_hi_paperreel.mp4`,
   `cover_en.jpg`, `cover_hi.jpg`, `caption_en.txt`, `caption_hi.txt`.

## Image generation workflow (user instruction 2026-12-13 17:25 IST)

User: image generation ke liye Antigravity CLI use kar sakte ho, aur
workflow GitHub research/setup ke hisaab se schedule karo. GitHub
research conclusions stand: local pipeline.py state machine, Muse
cron scheduling, official Instagram connector publishing; Postiz only
as a future multi-platform option, Mixpost skipped, scrapers and
unofficial uploaders avoided.

Antigravity CLI (`agy`) status: not installed on this VM yet, not
authenticated, no test image yet. Official install is Google's
installer script (antigravity.google/docs); running it and the
one-time Google OAuth sign-in need the user's explicit go-ahead /
the user themselves. Until then the image step runs on fallback
assets (papercut bundled backdrops, paper-reel paper assets, local
PIL/ffmpeg covers) and reels never block on it. Full verified notes,
quota guard (max 2 images/account/slot) and prompt rules:
~/workspace/tools/reels-system/README.md, "Image generation" section.

Locked per-slot workflow (05:00→07:00, 17:00→19:00 IST, both accounts):
trend research (IG+X) -> primary-source verification -> topic scoring
+ 30-day dedupe -> scripts EN+HI -> storyboard + improvement pass ->
validate-storyboard PASS -> image assets (Antigravity CLI if
installed+authenticated, else fallback) -> voice per account ->
render sequential (EN papercut concurrency=1 PNG, HI paper-reel) ->
QA + contact sheet -> captions -> user approval of exact reels ->
publish via Instagram connector (never auto-post, never retry an
uncertain publish) -> log topic.

## Agent skills: script / storyboard / SEO (user instruction 2026-12-13 18:26 IST)

Existing GitHub agent skills customized (not built from scratch):
source repo https://github.com/social-media-skills/skills (MIT,
Frank Heijdenrijk) + https://github.com/iart-ai/explainer-video-skills
(MIT, iart.ai) for storyboard scene rules. Attribution kept in each
skill file.

- Script agent: `~/workspace/custom-skills/reel-script-writer/SKILL.md`
  (from short-form-video-script / WATCH) — EN+Hinglish scripts,
  3 hook variants, fact map, muted-first.
- Storyboard agent: `~/workspace/custom-skills/reel-storyboard/SKILL.md`
  (from scripting-and-storyboarding / SCENE + explainer-video) —
  storyboard.json, improvement pass, validator PASS before render.
- SEO agent: `~/workspace/custom-skills/reel-seo/SKILL.md`
  (from instagram-seo / MATCH) — keyword cluster, search-first
  captions, 3-5 hashtag labels, alt-text/cover specs, seo_notes.md.

Per-slot order: research -> scoring/dedupe -> reel-script-writer ->
reel-storyboard (+validate) -> image assets -> voice -> renders ->
QA -> reel-seo captions -> user approval -> publish -> log topic.

Hindi voice v2 (dedicated Chatterbox-Multilingual-hi, tuned slower pacing,
demo chatterbox_hi_sample_v2.wav) approved and LOCKED by user 2026-12-13
19:15 IST. English Chatterbox V3 voice unchanged per user instruction.

## Hook rule (user-approved 2026-12-13 21:03 IST)
Reason: first reels (2026-12-13) — Hindi 121 views, English 15 views/5 shares/1 follow, but ~half of viewers left within the first 3 seconds on both accounts. From 2026-12-14 05:00, both languages/accounts:
- First 2 seconds: direct payoff visual + large hook text; no intro, no brand/logo opening, no slow build-up.
- ~Second 3: pattern interrupt (visual change / stamp / counter / unexpected element).
- Visual change every 3-4 seconds throughout.
- End with real question or loop back to hook.
- Script: payoff-first hook line, spoken keyword still in first 5s. Storyboard: scene 1 = payoff visual + big hook text, ~3s scene = pattern interrupt; validation/QA checks both before render.

## Carousel workflow (user-approved 2026-12-13 22:26 IST, additive)
Paper-brand carousels for BOTH accounts, 1/day proposed (slot TBD by user;
proposed produce 12:00 PM, publish 1:00 PM IST — outside reel RAM windows).
System: ~/workspace/tools/reels-system/carousel/ (tokens.json + render.mjs,
1080x1350, QA lint, cover A/B, contact sheet). Skill:
~/workspace/custom-skills/carousel-designer/SKILL.md. Research:
~/workspace/your_files/carousel_research/RESEARCH.md. Proof (2026-12-13,
"5 prompt tricks", EN+HI 9 slides each, QA PASS):
files/carousel-proof/. Rules: save/share/question CTA only, no
fake comment bait (genuine comment CTA required, see rule); approval gate same as reels; topic dedupe shared.
Daily schedule NOT created yet — awaiting user proof review + slot choice.

Carousel update 2026-12-13 22:36 IST (user): proof v2 PUBLISHED both
accounts — EN https://www.instagram.com/p/Dg5YPPtExd1/ (@aionpaper.daily),
HI https://www.instagram.com/p/Dg5YXN3E6SM/ (@kagazparai), 9 slides each,
verified live/public. Daily schedule LOCKED 1 PM publish (produce 12:00 PM
IST, cron ai-tech-carousel-daily), approval gate stays for every future
carousel. Day-by-day improvement loop: each run checks previous carousel
insights, logs metrics (hidden_files/carousel_performance_log.jsonl),
applies one concrete improvement recorded in
hidden_files/carousel_improvement_log.md; Sunday weekly summary to user.

## Self-recheck + auto-publish (user instruction 2026-12-14 00:50 IST)
"Tum khud recheck karke approve kar diya karo" — this REPLACES the
user-approval gate for scheduled daily content (morning/evening reels +
1 PM carousel, both accounts). Muse self-rechecks and publishes without
waiting for user approval. Strict checklist, ALL must PASS before publish:
facts verified vs primary source, no invented claims; correct
account/style/language mapping (EN papercut @aionpaper.daily, Hinglish
paper-reel @kagazparai, carousel paper-brand); hook rule for reels
(payoff first 2s, pattern interrupt ~3s); voice correct (Chatterbox EN
unchanged / Hindi v2, or noted Kokoro fallback); QA lint pass
(dimensions, duration, audio levels, cover / carousel overflow+contrast);
caption SEO + comment CTA present, no fake bait; contact
sheet/frames visually checked; topic not duplicate (30-day log).
Any check fails/uncertain: fix within slot and recheck, else HOLD publish
and message user with reason — never publish failing content. Uncertain
publish outcome: check profile before any retry, never blind-retry.
After publishing, report to user with live links, preview files, and what
was checked. Earlier approval-gate lines above are superseded by this.

System approval card note (checked 2026-12-14 15:14 IST, user asked why
approval is asked during upload): cron bodies never ask chat approval —
publish is direct after self-recheck. The card is the Muse platform's
connector permission for instagram publish (content.publish), not Muse
asking. It cannot be pre-approved (preapprove returns not_preapprovable).
Each scheduled job needs ONE tap on "Allow for this scheduled task" the
first time it publishes; after that the grant is durable and uploads go
direct with no card. Morning reels + carousel already have the durable
grant (2026-12-14); evening reels gets its first card at its first
publish — user taps "Allow for this scheduled task" once, then direct
forever. Never instruct a run to wait for chat approval; if a card is
pending, the run waits on the platform card only.

## Reels upgrade (user feedback 2026-12-14 09:10 IST)
Videos good, but: varied topics, script scoring, reference-based
scripts, more assets, daily improvement. Implemented:
1. TOPIC DIVERSITY: pillars rotate across slots/days — new AI
   tools, AI concepts explained, gadgets/chips, AI news affecting
   normal users, myth vs sach, free tools/repos, prompt tricks,
   AI for students/jobs/money. Morning and evening pillars MUST
   differ; no same-company/model-news back-to-back; 30-day dedupe
   stays; topic scoring adds diversity bonus/penalty vs last 7
   days' pillars; pillar logged in topic_log.jsonl every run.
2. SCRIPT SCORING GATE: ~/workspace/tools/reels-system/SCRIPT_SCORING.md
   (/100; >=80 proceed, 65-79 revise+rescore, <65 rewrite), both
   languages scored before voice, scores in run script_score.md +
   report; one-revision time guard inside 25-min checkpoint.
3. REFERENCE PATTERNS: ~/workspace/tools/reels-system/reference_patterns.md
   — hook formulas/structures/pacing from performing niche reels +
   own data; patterns only, never copy; script cites its pattern;
   file updated from performance data.
4. ASSET DENSITY: every scene >=1 visual asset beyond text/bg
   (icon/chart/UI mockup/counter/stamp/photo/prop); cover+payoff
   richest; Antigravity image gen when authenticated (verified
   signed in 2026-12-14, headless attempt produced no file that
   morning — fallback local assets, max 2/account/slot); asset
   density checked in storyboard improvement pass + self-recheck.
5. DAILY IMPROVEMENT LOOP (reels, formal from 2026-12-14; carousel
   already had it): each run checks previous reels' insights,
   logs hidden_files/reels_performance_log.jsonl, applies ONE
   concrete improvement with hypothesis in
   hidden_files/reels_improvement_log.md, Sunday weekly summary.
   Honest metrics only from connector.

GitHub-repo content (user 2026-12-14): roz kam se kam ek reel slot
GitHub-repo pillar ka (morning default repo, strong breaking topic ho to
evening mandatory repo; dusra slot alag pillar). Carousel mein repo
listicles rotation mein hafte mein 2-3 baar. Repo discovery GitHub
trending/search se, har claim repo page se verify (stars, license, last
activity), MIT/Apache + maintained prefer, scraper/ban-risk tools banned.
Same repo 30 din repeat nahi, owner/repo topic log mein. Script pattern
reference_patterns.md mein hai.

## Evening reel = GitHub trending repos format (user 2026-12-14 13:27 IST)
Evening slot (17:00 production, 19:00 publish) is a GitHub TRENDING repos reel,
made like viral creators make them: pick live from GitHub trending (today/this
week), verified on repo pages; either one trending repo deep-dive or 3-5
trending repos rapid listicle, whichever fits 35-45s and scores higher. Each
repo: nickname + verified star count + one-line result + visual proof card
(repo-card mockup, star counter, UI/terminal visual). Hook = number/FREE/
trending angle in first 2s, honesty catch, comment CTA (genuine question/useful keyword with delivery), no fake bait.
Never invent stars/license/activity. Dedupe vs same-day carousel repos and
30-day topic log. Script scoring gate, asset density, hook rule, locked
styles/voices and self-recheck auto-publish all still apply.

## Repo sync — standing rule (user 2026-12-14 13:43 IST)
"Jese jese improvement karte ho vase vase GitHub par bhi improvement karte
raha na." After every run's daily improvement and after ANY system change
(skill, rule, schedule, pipeline, design), sync the changed files + state
logs (topic/performance/improvement) to the GitHub repo
https://github.com/PavanKesapure/Muse-insta-automation- (local copy
~/workspace/projects/claude-insta-automation/): copy into repo layout,
secret-scan (no passwords/tokens/OTP/email/DOB/account IDs, no media or
models), commit with a clear message, push via GitHub connector snapshot
push, verify remote. Repo sync happens AFTER publishing and must never
block or delay a publish; if push fails, note it in the run report and
retry next run. Include the repo-sync result (commit SHA or failure) in
every run report.

Carousel v3 upgrade 2026-12-14 13:50 IST (user: carousels not creative enough,
"khatarnak level" improve): art-first design — full-bleed AI cover art
(coverArt, plain cover banned by lint), Paper Robot mascot every carousel,
art on >=half slides (hero/window/ctaArt), one dark-drama darkStat slide,
poster typography >=84px, anti-repeat cover ledger. Renderer/tokens v3,
skill carousel-designer v3 section. Proof: files/carousel-proof-v3/ EN+HI
QA PASS, NOT published — user review first. Daily carousel uses v3 from
2026-12-15 run. Art: 3-4 textless generated images/carousel shared EN/HI,
mascot prompt block in tokens.json, fallback approved art bank.

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Supersedes same-topic/two-versions model everywhere above. Every slot
(morning reel, carousel, evening reel) each account gets its OWN topic and
OWN design. EN @aionpaper.daily: global AI/tech audience, papercut, Anton
display. HI @kagazparai: Indian/desi angles (students/jobs/paisa), paper-reel,
Baloo 2. Evening GitHub trending both accounts, different repos. Different
pillar + palette per account per day; covers never look like translations.
Shared trend scan, separate selection/scoring/scripts/storyboards/SEO.
Dedupe across both accounts + 30-day log, per-account logging, per-account
improvement loops. Scoring gate, hook rule, locked voices, timing
checkpoints, self-recheck (incl. topics/design differ checks) and repo-sync
standing rule unchanged.

## 1M REACH GOAL (user 2026-12-14 15:00 IST — "dono accounts ke reels
## ki reach 1M plus honi chahiye, kese lane hai tum dekho")
Full plan: ~/workspace/goals/1m-reel-reach-on-both-instagram-accounts/files/GROWTH_PLAN_1M.md
Goal = 1M+ Viewers (unique, estimated) ek single reel par, dono
accounts par alag-alag. Views (loops samet) goal metric NAHI hai.
Top ranking signals (Mosseri): watch time, likes/reach, sends/reach
(sends non-followers ke liye zyada). Baseline 14 Dec: 2-2 followers,
shares/saves ~0 — sabse bada gap sends hai.
Har reel mein ab ye do cheezein mandatory (script score CTA criterion
ke andar check karo):
1. SHARE-TRIGGER ENDING: last beat mein specific person ko bhejne ki
   wajah ("ye us dost ko bhejo jo..."), bina engagement bait ke.
2. LOOP ENDING: last line hook se jude taaki replay natural ho.
Series: EN evening GitHub trending = "Free Repo" series; HI hafte
mein 1 "Myth vs Sach" + free-tool angle. Winner rule: reel median se
3x viewers kare to 7-10 din mein usi format ka part 2 (fresh topic).
Sunday weekly summary mein dashboard table dono accounts: reels,
median/max viewers, median avg-watch %, skip rate, sends/reach,
saves/reach, likes/reach, follows, profile visits, followers —
pichle hafte se compare. Decision rules: format 2x median ya
sends/reach >1.5% = double-down; pillar 4 reels median ke 50% se
neeche + sends ~0 = 2 hafte pause; skip >40% x2 = hook formula badlo;
avg-watch <35% = script chhota/mid open-loop; sends/reach <0.3% =
share-trigger revise. Hafte mein ek bada variable hi badlo.
Trial Reels 200 followers par unlock honge (abhi nahi). Cross-post
(Shorts/X) Phase 2 mein, abhi Instagram focus. Schedule/styles/
voices locked waise hi — ye section unhe nahi badalta.

## FOLLOWERS GOAL (user 2026-12-14 15:02 IST — "goal mein min 1k
## plus follows a week", per account)
Full detail: GROWTH_PLAN_1M.md "Followers goal" section.
Bar = 1,000+ naye followers/week/account, lekin ramp phased hai
(2 followers se shuru): wk1-2 target 50-200/wk, wk3-6 200-500,
wk7-12 500-1,000, sustained 1K+/wk jab weekly viewers ~100K+
stable (math: 0.3-1% follows/viewers par 1K follows = 100K-330K
weekly viewers). Bought followers/follow-bait BANNED.
Har reel script score CTA criterion mein ab teesri cheez bhi
mandatory: FOLLOW-REASON end line (value-based, e.g. "roz 2 free
AI tools, 40 second mein — kal phir milega"), share-trigger +
loop ke saath. Series reels par number ("Free Repo #N") + agle
part ka specific vaada. Caption first 2 lines: series + follow
reason. Apna first comment: extra tip + agla topic teaser.
Har comment ka reply 24h mein; roz 1 story (poll/teaser/best
reel reshare). Profile funnel: pinned intro + best reel + best
carousel, 5 highlights logo-palette covers (pin/highlight app se
manual, checklist user ko).
Sunday dashboard followers block mandatory: naye followers vs
phased target vs 1,000 bar, follows/viewers % median+best,
profile visits, visits→follows conversion %. Diagnosis:
follows/viewers <0.3% = conversion fix (funnel/end-card);
conversion >0.5% lekin viewers kam = reach fix (hook/sends).

## DM HANDLING — FOLLOW-FIRST RULE (user 2026-12-14 15:23 IST: "Koi bhi DM kare to pehle follow karo aise bolna")
Har DM reply (dono accounts) ki PEHLI line mein politely follow ask,
value-based: roz 2 reels 7 AM / 7 PM, follow karoge to miss nahi hoga.
Phir unke sawal ka pura jawab usi message mein — gatekeeping/rude
nahi, jawab follow par atka nahi; follow ask + jawab saath-saath,
ask pehle. Message requests accept karke reply; bada/sensitive/
collab/paid DM ho to pehle user ko batao. Spam/scam DM: reply nahi,
decline/report. Examples:
- EN: "Hey! First, hit follow so you don't miss our 2 daily AI reels
  (7 AM & 7 PM IST) ✂️ Now your question — ..."
- HI: "Hii! Pehle follow kar lo, roz subah 7 aur shaam 7 baje AI
  reels aati hain, miss ho jayengi warna 🙏 Ab tumhare sawal par — ..."

## REPO SYNC — STRENGTHENED RULE (user 2026-12-14 15:04 IST: "jo hamara GitHub repo hai usme bhi changes kiya karo, tumhare mein jo jo karte ho vo")
EVERY system change syncs to the GitHub repo the SAME DAY — not only after publish. Covers: skills, schedules/cron bodies, design/carousel rules, script scoring, growth/SEO/profile systems, pipeline/render code, locked rules, channel plan, state logs — including changes made in main chat outside scheduled runs. Whoever makes the change syncs it (or hands it to the next run with a clear note). Secret-scan first (no passwords/tokens/OTPs/email/DOB/account IDs; generic placeholders; no media/models/node_modules). Push via GitHub connector snapshot, verify remote, report commit SHA or failure. Sync NEVER blocks/delays a publish; on failure retry next run/day and say so in the report.

## Comment CTA rule
COMMENT CTA (user rule 2026-12-14 18:52 IST, applies from 2026-12-15 morning run; do not disturb 2026-12-14 evening run): every reel ends with a comment CTA — end-card visual + spoken line. Two allowed forms, pick per topic: (A) genuine question viewers can actually answer (EN: 'Tell me in the comments — would you use this?' HI: 'Comment mein batao — tum ye use karoge?'); (B) useful keyword tied to real value (e.g. 'Comment REPO' / 'Comment mein REPO likho') ONLY when we actually deliver: repo/tool link in caption + own first comment, and keyword comments get a reply with the link (DM follow-first rule still applies if they DM). No fake promises, no bait-and-switch, no 'comment X for part 2', keyword must match the promised resource. Caption repeats the same comment CTA. Script CTA score (/10) now requires: share-trigger + loop + follow-reason + comment CTA; missing comment CTA caps CTA at 5/10.

CORRECTION (2026-12-14 late, connector-verified): instagram-cli cannot create
top-level comments, so "own first comment" is NOT possible — ignore that part
wherever it appears in schedules/plan. Keyword delivery = link/resource in
the CAPTION itself (mandatory). Do not promise a DM/comment reply in the
spoken line, end-card or caption unless Pavan has approved the comment-reply
system + exact template (decision pending as of 2026-12-14 19:09 IST offer);
until then prefer genuine-question CTA, or keyword CTA whose caption already
contains the full link/resource with no reply promise.

## VOICE — BUILT-IN TTS PRIMARY (user instruction 2026-12-16 00:19 IST: "tumhara built-in text to speech use karo kal se"; supersedes the Chatterbox lock of 2026-12-13 everywhere above)
- PRIMARY voice from the 2026-12-16 morning run: Muse built-in TTS via `voice.py --backend auto` (auto now = builtin; /opt/hatch/bin/tts under the hood, no account needed). ONE voice for BOTH accounts (user-chosen 2026-12-16, second male voice sample): Burnished Trophy (avocado_v2:atlas, masculine British enthusiastic) for EN @aionpaper.daily and HI @kagazparai alike; speed 110. Tested 2026-12-16 on real reel scripts: EN 84 words -> 28.7s in 12.5s generation, HI script -> 30.2s in 14.5s; transcribe-back verified (tech terms GPT-SoVITS/GPU/voiceover/clone clear). Samples: ~/workspace/your_files/voice_samples/builtin_male2_en.mp3 + builtin_male2_hi.mp3 (atlas, user-approved). Mastering unchanged (48kHz mono, ~-14 LUFS via voice.py).
- TEXT PREP: numbers as spoken words ("nineteen thousand", "चौंसठ हज़ार"); Hindi say-text in Devanagari with English tech terms Roman (GPT-SoVITS, GitHub, stars, voiceover, GPU, clone, follow); spell tricky names phonetically if needed. One voice.py call per full script (not per line).
- FALLBACK chain (voice.py handles, loud WARN): builtin fails -> Chatterbox (old locked settings) -> Kokoro. Report backend actually used per account; a fallback is noted, never hidden. If TTS substitutes a different voice ID, voice.py warns — check stderr and note it.
- TIMING: voice is now ~15s per language, negligible RAM. Revised checkpoints: script+scoring+storyboard locked by +25min; both voices done by +30min; papercut render starts immediately after (long pole ~27min), paper-reel next (~6min); QA+SEO+self-recheck done 15min before publish. The old "voice eats the slot / Kokoro if first voice not done by +55min" rule is retired — use the saved ~40min for better research, art and QA, never for delaying publish. Renders still sequential.
- Self-recheck voice item now reads: built-in TTS atlas voice both accounts (or named fallback + reason). All other rules unchanged.
