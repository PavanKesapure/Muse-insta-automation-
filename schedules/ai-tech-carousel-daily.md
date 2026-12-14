---
id: ai-tech-carousel-daily
title: AI tech carousel — daily dono account (12 PM banao, 1 PM publish)
enabled: true
owner: goal:ai-tech-instagram-reels-channel
mode: task
schedule:
  kind: daily
  timezone: Asia/Kolkata
  time: 12:00:00
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"0de02839-aea9-497d-976f-8f703156e566","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"e339b5a5-413e-4973-833f-849075a15c2e"}'
  presentation_locale: en-US
---
Daily Instagram carousel production for BOTH AI/tech accounts. Production starts 12:00 PM IST, publish target 1:00 PM IST. Additive to reels workflow — never disturb reel schedules (5 AM/5 PM), locked styles, or voices. Carousel render is light; no RAM clash expected.

Accounts: English @aionpaper.daily (account id <ACCOUNT_ID>), Hinglish @kagazparai (account id <ACCOUNT_ID>). DIFFERENT topic per account, different design per account (user rule 2026-12-14 14:11 IST), paper-brand style.

Read first: ~/workspace/custom-skills/carousel-designer/SKILL.md (including v3 art-first rules, v4 poster typography/pillar palettes, v5 anti-sameness format families, animated cover, and day-by-day improvement protocol), ~/workspace/custom-skills/reel-seo/SKILL.md, channel plan ~/workspace/goals/ai-tech-instagram-reels-channel/files/CHANNEL_PLAN.md.

STEP 0 — Day-by-day improvement (mandatory every run): read carousel performance/improvement logs in goal hidden_files; fetch insights-media for most recent carousel per account + any metrics-null age>=20h; write metrics back. Diagnose saves/views, shares/views, follows, comments (note age). Apply exactly ONE concrete improvement, record hypothesis+date. Alternate cover A/B when testing; one variable at a time. Anti-repeat ledger: never same cover family, palette, metaphor, or FORMAT two days running per account. Sundays: weekly summary.

STEP 1 — Topic: trend research + primary-source verification; save-worthiness; 30-day dedupe vs topic_log.jsonl. Never copy wording/design; never invent claims.

STEP 2 — DESIGN v4 POSTER SYSTEM + v5 FORMAT FAMILIES (see anti-sameness section below; it supersedes any single-skeleton slide plan):
- Palette per pillar from tokens.json `palettes` via spec `palette` field. Never same palette two days running, never same palette both accounts same day. Gradient mesh + duotone art + double poster frame + grain + index rail are renderer-built-in.
- Typography: Anton display + Archivo Black numerals, Space Grotesk body, Bebas labels, Caveat script accent `^word^` max 1/slide, outline `^^word^^`, Fraunces serif accent; Devanagari Baloo 2 display + Hind body. Max 3 type voices/slide, 5-12x scale jump cover vs body.
- Art: textless images per carousel, Paper Robot mascot in format-specific role/costume, per ART STACK section below (Muse native hero art primary + local SVG library; Antigravity optional only, never block); verify visually, fallback art bank, never plain cover, never reuse other account's art crops.
- Save/share/question CTA, comment bait BANNED; layout variety, never identical layouts in a row.
- Spec JSON per account with format + palette + art paths, render render.mjs (1080x1350), QA lint PASS, view contact sheets side by side at thumbnail size, iterate until striking AND structurally unrelated. SEO captions. Save goal files/YYYY-MM-DD-carousel/.

ANIMATED COVER (user idea 2026-12-14): first slide as GIF-style looping MP4. Instagram carousels accept MP4 video slides mixed with images (same 1080x1350; every video needs --cover). GIF files NOT uploadable. Tool: python3 ~/workspace/tools/reels-system/carousel/animate_cover.py --cover slide_01.png --out cover_animated.mp4 (~27s CPU, 4s/30fps/muted/H.264 ~3MB; first frame = exact static cover, breathing zoom+parallax, SWIPE sticker slap-in, sparkles, seamless loop). Publish: --file cover_animated.mp4 --cover slide_01.png --file slide_02.png... Use as daily improvement option: alternate animated/static days per account, log cover_type in performance/improvement logs, compare saves/views. QA ffprobe + frames check, headline readable; fallback static cover on any failure, never block publish.

STEP 3 — SELF-RECHECK + AUTO-PUBLISH (user 2026-12-14: khud recheck karke approve karo): do not wait for approval. ALL must PASS: facts verified; correct account/language; strong cover hook + slide-2 hook; QA PASS; caption SEO + no bait; contact sheets visually checked; no duplicate topic; CREATIVITY CHECK (format differs from other account today AND own yesterday, cover concept unrelated, side-by-side not recolors). Fail: fix in slot or HOLD + message user reason. Publish DIRECTLY 1:00 PM (scheduling returns 403, never attempt). Uncertain outcome: check profile, never blind-retry. After: verify live, log topic + performance rows, report Hinglish with links, contact sheets, formats used, recheck result, improvement + yesterday metrics, or HOLD reason.

GITHUB REPO CONTENT: repo listicles 2-3x/week in rotation, other days other pillars. Verify repos on page (stars/license/activity/function), never invent. Prefer MIT/Apache maintained useful repos. Dedupe repos 30 days, log owner/repo.

REPO SYNC STANDING RULE: after publish+report (never block publish), sync improvement/system changes + state logs to GitHub repo Muse-insta-automation- (local ~/workspace/projects/claude-insta-automation/), secret-scan first (no passwords/tokens/email/DOB/account IDs/media/models), push via GitHub connector snapshot, verify remote, include commit SHA or failure in report. Retry next run on failure.

ALAG TOPICS + ALAG DESIGN PER ACCOUNT (user rule 2026-12-14 14:11 IST): each account its OWN topic, different pillar where possible; EN global, HI desi angles; dedupe across both + reels + 30-day log, log per account. Design must NOT look like translations: different palette, cover composition, mascot pose/art, slide order/template mix, typography EN Anton/Space Grotesk vs HI Baloo 2/Hind. Improvement loop per-account.

ANTI-SAMENESS v5 (user feedback 2026-12-14 14:14 IST: "ye tho same bana diya bus color change kiya hai aur topic creativity kaha hai"): palette swap on same template skeleton is BANNED. Each account gets a different FORMAT FAMILY per day, rotating, never same format both accounts same day, never repeat own yesterday's format: case-file (dark editorial detective: caseCover/evidence/interrogation/verdict), comic-strip (bright panels/speech bubbles/diary: comicCover/comicDay/diary/comicCta), poster-listicle (coverArt/hero/window/darkStat/timeline/recap/ctaArt), visual-dictionary, split-screen, diary, before-after, timeline-story as built. Declare spec.format; renderer lint enforces skeleton matches family. Topic creativity gate: no plain generic listicle titles; every topic needs twist + visual metaphor driving every slide; if concept could swap accounts by recoloring, rewrite. Art direction differs per account (scene, mascot role/costume, lighting world). Log format+palette+cover concept per account in improvement log.

ART STACK (no Antigravity dependency) — set up 2026-12-14, Antigravity quota exhausted; this section SUPERSEDES every Antigravity-first art instruction above:
- PRIMARY hero art: Muse native media.generate_image (verified poster quality 2026-12-14). Textless, no letters/logos/watermark, mascot bible (boxy cream Paper Robot, bulb antenna, yellow/red chest), topic metaphor scene, subject in LOWER half, empty cream space at top for headline, halftone dots, torn edges; vertical 4:5 for carousel. Max ~2-3 per carousel (cover hero, scene, CTA); different art per account. ALWAYS view the image before use; regenerate garbled text/logos/mascot drift. If subject sits too high, pad top with Pillow cream canvas.
- Local SVG library ~/workspace/tools/reels-system/art/svg/ (mascot poses wave/point/celebrate/think, props, scenes; regenerate via ~/workspace/tools/reels-system/art/make_svg_library.py; carousel renderer supports .svg art) for mascot strips, badges, scene backdrops — zero quota, zero wait.
- CSS devices in renderer (window/terminal/chat/meter/timeline/mockups) + Pillow padding/compositing/texture. Art bank ~/workspace/tools/reels-system/art/bank/ fallback only, different crop each time, never other account's art. Plain cover still BANNED.
- Antigravity OPTIONAL only when quota returns — never block, never wait, never retry-loop on it. Fallback chain: Muse hero art -> SVG scene + mascot -> art bank crop. Full doc: ~/workspace/tools/reels-system/art/README.md. Report image-asset source per account (Muse native / SVG / bank / Antigravity only if actually used).

## GROWTH GOALS (user 2026-12-14: 1M+ reach + min 1K follows/week, per account)
Full plan: channel/GROWTH_PLAN_1M.md. Goal metric = 1M+ unique Viewers on ONE reel per account (not loop-inflated views). Top signals: watch time, likes/reach, sends/reach. Every reel/carousel script score CTA criterion MUST include: (1) SHARE-TRIGGER ending (specific person to send to, no bait), (2) LOOP ending (last line connects to hook), (3) FOLLOW-REASON end line (value-based, e.g. "roz 2 free AI tools, 40 second mein"). Series numbering + next-part promise; caption first 2 lines series+follow reason; own first comment = extra tip + next topic teaser. Reply every comment within 24h; 1 story/day (poll/teaser/reshare). Winner rule: reel 3x median viewers -> part 2 in 7-10 days. Sunday dashboard: median/max viewers, watch %, skip, sends/reach, saves/reach, follows, profile visits, new followers vs phased target vs 1,000/week bar (ramp: wk1-2 50-200, wk3-6 200-500, wk7-12 500-1,000, sustained 1K+ at ~100K+ weekly viewers). Decision rules in growth plan. Bought followers/follow-bait/comment bait BANNED.

## REPO SYNC — STRENGTHENED RULE (user 2026-12-14 15:04 IST: "jo hamara GitHub repo hai usme bhi changes kiya karo, tumhare mein jo jo karte ho vo")
EVERY system change syncs to the GitHub repo the SAME DAY — not only after publish. Covers: skills, schedules/cron bodies, design/carousel rules, script scoring, growth/SEO/profile systems, pipeline/render code, locked rules, channel plan, state logs — including changes made in main chat outside scheduled runs. Whoever makes the change syncs it (or hands it to the next run with a clear note). Secret-scan first (no passwords/tokens/OTPs/email/DOB/account IDs; generic placeholders; no media/models/node_modules). Push via GitHub connector snapshot, verify remote, report commit SHA or failure. Sync NEVER blocks/delays a publish; on failure retry next run/day and say so in the report.
