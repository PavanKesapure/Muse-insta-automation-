# Locked rules — do not change without user approval

## PAUSED — reel production (Pavan, 2026-12-20 22:00 IST)
- Morning + evening Instagram reel production/publishing for
  @aionpaper.daily PAUSED immediately: stop making the current
  (papercut / hybrid proof-demo) type; new reference
  @letsdecode.shivam.
- Held Test2 cinetic reel stays unpublished; Test3 must not happen
  in the old type. Resume only after Pavan approves the new
  @letsdecode.shivam-style format and explicitly says resume.
- Cron jobs `ai-tech-reels-morning` (05:00) and
  `ai-tech-reels-evening` (17:00) carry the PAUSED hold and are
  `enabled: false`; schedules/original instructions preserved
  (schedules/*.md). Carousel + nightly research not paused.

## Accounts & styles (locked 2026-12-13)
- English **@aionpaper.daily** (AI on Paper) = **papercut-explainer** style
- Hinglish **@kagazparai** (Kagaz Par AI) = **paper-reel** style
- Opus kinetic must NOT be used on these accounts.
- Each slot: one topic, both language versions, separate script/voice/render/
  caption/cover/QA per account.
- Bios: EN "AI & tech, explained on paper ✂️ 2 reels daily, 40 seconds each.
  7 AM • 7 PM"; HI "Roz 2 AI tech reels, Hinglish mein ✂️ Kagaz par samjhaya,
  40 second mein. Subah 7 • Shaam 7". Creator accounts, category Education.

## Schedule (Asia/Kolkata)
- 05:00 production → 07:00 publish (morning reel, varied pillar)
- 12:00 production → 13:00 publish (carousel, paper-brand, both accounts)
- 17:00 production → 19:00 publish (evening reel, GitHub trending repos format)
- Timing checkpoints: script locked ≤25 min; both voices done ~30 min
  (built-in TTS, ~15 s/language); renders start right after;
  QA+SEO+self-recheck ready 15 min before publish. Renders sequential.

## Voices (built-in TTS primary from 2026-12-16; user instruction
2026-12-16 00:19 IST supersedes the Chatterbox lock of 2026-12-13)
- Default: Muse built-in TTS via `reels-system/voice.py --backend auto`
  (auto = builtin, /opt/hatch/bin/tts, no account needed), speed 110.
- BOTH accounts, one voice (user-chosen 2026-12-16): Burnished Trophy
  `avocado_v2:atlas` (masculine British enthusiastic),
  Devanagari say-text, English tech terms Roman, numbers as spoken words.
- Fallback chain with loud warning: builtin → Chatterbox (former lock:
  EN Multilingual V3 exagg 0.7/cfg 0.5/temp 0.8; HI dedicated finetune
  `ResembleAI/Chatterbox-Multilingual-hi` exagg 0.65/cfg 0.3/temp 0.7)
  → Kokoro (EN `am_onyx`, HI `hm_omega`). Report backend actually used.

## Hook rule (approved 2026-12-13, from first-reel skip data)
First 2 s: payoff visual + large hook text, no intro/brand opening.
~Second 3: pattern interrupt. Visual change every 3–4 s. End: real question
or loop. Spoken search keyword in first 5 s.

## Script scoring gate (2026-12-14)
Score both scripts before voice (reels-system/SCRIPT_SCORING.md):
hook 20, structure 15, clarity 15, proof 15, audience pain 15, CTA 10,
pace 5, caption-ability 5. ≥80 proceed, 65–79 revise+rescore, <65 rewrite.
Max one revision if slot at risk; record scores in run folder + report.
Scripts follow reference patterns (reels-system/reference_patterns.md) —
patterns only, never copy another creator's wording/visuals.

## Topics
- 8 pillars rotate: new AI tools, AI concepts, gadgets/chips, AI news for
  normal users, myth vs sach, free tools/repos, prompt tricks,
  AI for students/jobs/money. Morning ≠ evening pillar; no same-company
  model-news back-to-back; 30-day dedupe via topic log.
- Evening reel = GitHub trending repos format (viral creator style):
  live trending pick, verified stars/license/activity, nickname per repo,
  star counter + repo-card visuals, FREE/trending hook, honesty catch.
  At least one repo reel per day; repo listicles also rotate in carousel.
- Every claim verified against primary sources. Never invent stats/stars.

## Assets
Every scene ≥1 named visual asset beyond text/background (icon, chart,
UI mockup, counter, stamp, illustration, prop); cover + payoff richest.
ART STACK (no Antigravity dependency, 2026-12-14 quota exhausted):
PRIMARY hero art = Muse native media.generate_image (verified poster
quality, textless, mascot bible, subject lower half, empty cream top,
view before use, max ~2-3 per carousel/reel) + local SVG library
reels-system/art/svg/ (mascot poses/props/scenes; renderer supports .svg)
+ CSS devices + Pillow padding. Antigravity OPTIONAL only when quota
returns — never block/wait. Full doc: reels-system/art/README.md.

## Carousel (daily 13:00)
Publish DIRECTLY at 13:00; Instagram scheduling via connector returns
HTTP 403 (learned 2026-12-14) — never schedule the post itself.
Paper-brand (cream/ink/yellow, torn-edge), 1080×1350, 8–11 slides,
numbered poster cover, one idea per slide, recap save-slide,
save/share + comment CTA (genuine question/useful keyword with delivery). Fake comment bait banned everywhere.

## Self-recheck + auto-publish (user instruction 2026-12-14)
Muse rechecks and approves itself; do not wait for user. ALL must pass:
facts verified, correct account/style/language, hook rule, correct voice,
QA lint (dimensions/duration/audio/cover; carousel overflow/contrast),
caption SEO + no engagement bait, contact-sheet visual check, asset density,
topic not duplicate. Any fail/uncertain: fix within slot or HOLD + report
reason. Never publish failing content. Uncertain publish: check profile
before retry, never blind-retry. After publish: report with live links.

## Daily improvement loops
Reels + carousel: each run checks previous posts' insights (views, watch,
saves, shares, follows — only metrics the connector actually exposes),
logs to performance log, applies ONE concrete improvement with hypothesis
in improvement log, Sunday weekly summary. One variable at a time.

## Safety
No passwords/OTP/API keys in chat or repo; secure entry flow only.
Avoid scrapers/unofficial uploaders (ban risk). Publish via Instagram
connector only.

## Repo sync (standing rule, user 2026-12-14)
As improvements happen, the GitHub repo is updated too. After each run's
daily improvement and after any system change (skill, rule, schedule,
pipeline, design), sync changed files + state logs
(topic/performance/improvement) into this repo: secret-scan first (no
passwords/tokens/OTP/email/DOB/account IDs; no media/models), clear commit
message, push, verify remote. Sync AFTER publishing; never block or delay
a publish for repo sync. Push failure: note in run report, retry next run.
Report the commit SHA (or failure) in every run report.

## Carousel v3 art-first (2026-12-14)
Full-bleed AI cover art mandatory (plain cover banned by lint), Paper Robot
mascot every carousel, art on >=half slides, one dark-drama slide, poster
typography, anti-repeat cover ledger. See skills/carousel-designer v3 section.

## ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST)
Supersedes one-topic/both-versions above. Every slot each account gets its
OWN topic and OWN design: EN @aionpaper.daily global audience, papercut,
Anton; HI @kagazparai desi angles (students/jobs/paisa), paper-reel, Baloo 2.
Evening GitHub trending both accounts, different repos. Different pillar and
palette per account per day; covers/carousels never look like translations.
Shared trend scan, separate selection/scoring/scripts/storyboards/SEO;
dedupe across both accounts + 30-day log, per-account logging and
improvement loops. Scoring gate, hook rule, voices, timing, self-recheck
(incl. differ checks), repo-sync unchanged.


## ANTI-SAMENESS v5 (2026-12-14)
Palette swap on same skeleton banned. Different FORMAT FAMILY per account per day, rotating (case-file, comic-strip, poster-listicle, visual-dictionary, split-screen, diary, before-after, timeline-story), never same format both accounts same day, never repeat own yesterday. Topic needs twist + visual metaphor; generic listicle titles banned. Creativity check in self-recheck: side-by-side must not look like recolors.

## GROWTH GOALS (user 2026-12-14: 1M+ reach + min 1K follows/week, per account)
Full plan: channel/GROWTH_PLAN_1M.md. Goal metric = 1M+ unique Viewers on ONE reel per account (not loop-inflated views). Top signals: watch time, likes/reach, sends/reach. Every reel/carousel script score CTA criterion MUST include: (1) SHARE-TRIGGER ending (specific person to send to, no bait), (2) LOOP ending (last line connects to hook), (3) FOLLOW-REASON end line (value-based, e.g. "roz 2 free AI tools, 40 second mein"), (4) COMMENT CTA end-card + spoken line (genuine question, or useful keyword like REPO only when link is in caption + own first comment and keyword comments get a link reply; no fake promises). Series numbering + next-part promise; caption first 2 lines series+follow reason; own first comment = extra tip + next topic teaser. Reply every comment within 24h; 1 story/day (poll/teaser/reshare). Winner rule: reel 3x median viewers -> part 2 in 7-10 days. Sunday dashboard: median/max viewers, watch %, skip, sends/reach, saves/reach, follows, profile visits, new followers vs phased target vs 1,000/week bar (ramp: wk1-2 50-200, wk3-6 200-500, wk7-12 500-1,000, sustained 1K+ at ~100K+ weekly viewers). Decision rules in growth plan. Bought followers/follow-bait/fake comment bait BANNED; genuine comment CTA required.

## REPO SYNC — STRENGTHENED RULE (user 2026-12-14 15:04 IST: "jo hamara GitHub repo hai usme bhi changes kiya karo, tumhare mein jo jo karte ho vo")
EVERY system change syncs to the GitHub repo the SAME DAY — not only after publish. Covers: skills, schedules/cron bodies, design/carousel rules, script scoring, growth/SEO/profile systems, pipeline/render code, locked rules, channel plan, state logs — including changes made in main chat outside scheduled runs. Whoever makes the change syncs it (or hands it to the next run with a clear note). Secret-scan first (no passwords/tokens/OTPs/email/DOB/account IDs; generic placeholders; no media/models/node_modules). Push via GitHub connector snapshot, verify remote, report commit SHA or failure. Sync NEVER blocks/delays a publish; on failure retry next run/day and say so in the report.

## Comment CTA rule
COMMENT CTA (user rule 2026-12-14 18:52 IST, applies from 2026-12-15 morning run; do not disturb 2026-12-14 evening run): every reel ends with a comment CTA — end-card visual + spoken line. Two allowed forms, pick per topic: (A) genuine question viewers can actually answer (EN: 'Tell me in the comments — would you use this?' HI: 'Comment mein batao — tum ye use karoge?'); (B) useful keyword tied to real value (e.g. 'Comment REPO' / 'Comment mein REPO likho') ONLY when we actually deliver: repo/tool link in caption + own first comment, and keyword comments get a reply with the link (DM follow-first rule still applies if they DM). No fake promises, no bait-and-switch, no 'comment X for part 2', keyword must match the promised resource. Caption repeats the same comment CTA. Script CTA score (/10) now requires: share-trigger + loop + follow-reason + comment CTA; missing comment CTA caps CTA at 5/10.

## TOPIC ASSETS RULE (Pavan 2026-12-20)
"Jis topic ka videos hai aus topic ke assets bhi add karo videos missing hai" (Test 1 receipt reel had grey placeholder lines). Every scene: topic-specific named asset beyond text/background/mascot (actual object/UI/data — receipt/table/phone/prompt card/spreadsheet, repo UI/terminal/output), named per scene in storyboard. Proof = readable real-looking example data (items/quantities/prices/totals/code/output rows) readable muted on phone, labelled EXAMPLE if illustration, never fake real-result/live-screenshot claim. Grey placeholder lines / blank document cards / lorem bars banned. Frame-0 before/after readable at frame 0, no fade-in hiding proof. Self-recheck: contact sheet scene-by-scene, asset present+readable every scene, fail = fix/hold never publish. Applies hybrid test reels 2/3 + all future reels until Pavan changes it.

## TOPIC ASSETS INTEGRATION AMENDMENT (Pavan 2026-12-20 09:17 IST)
Pavan 2026-12-20 09:17 IST: "Ye aupar se add mat karo video mai assetss hai ause mai add karo" — after the Test 1 hybrid reel fix pasted big white UI cards ON TOP of the papercut video. This amends/strengthens the TOPIC ASSETS RULE above; applies to hybrid test reels and ALL future reels until Pavan changes it.
- Topic assets must be INTEGRATED INTO the video's existing scene assets/composition — paper-cutout style elements inside the papercut scene (e.g. a pinned/taped paper sheet on the scene wall/desk, mascot visible and interacting with it, shadows/tape/pins, same illustration style as the scene).
- Floating UI cards / big white panels pasted OVER the video (overlay) covering the mascot or scene are BANNED. Do not add assets "aupar se" (on top) — build them into the scene assets themselves.
- Everything else in the TOPIC ASSETS RULE stays: readable rows/totals/proof data, EXAMPLE label on illustrations, grey placeholder lines banned, frame-0 readable.
- Self-recheck adds: contact sheet must show topic assets IN-SCENE (integrated, paper-cutout style), not as overlay cards, and the mascot must not be covered by the asset in any scene; fail = fix/hold, never publish.

## HINGLISH DECODE-STYLE @aionpaper.daily (Pavan, 2026-12-21 00:28 IST)
Hinglish videos @aionpaper.daily par hi chalengi, decode-style
(@letsdecode.shivam grammar study), character Aarav+Piku locked, voice
ElevenLabs Viraj Energetic v4 emotion tags locked. English-only lock
superseded for this account. @kagazparai disabled, no new account.
Production PAUSED until Pavan approves proof/first publish + explicit
resume. Safety locks unchanged. Plan: channel/LAUNCH_PLAN.md.
