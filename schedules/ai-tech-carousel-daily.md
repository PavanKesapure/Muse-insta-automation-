Daily Instagram carousel production for BOTH AI/tech accounts. Production starts 12:00 PM IST, publish target 1:00 PM IST. Additive to reels workflow — never disturb reel schedules (5 AM/5 PM), locked styles, or voices. Carousel render is light; no RAM clash expected.

Accounts: English @aionpaper.daily, Hinglish @kagazparai. One topic per day, both language versions, paper-brand style.

Read first: ~/workspace/custom-skills/carousel-designer/SKILL.md (including v3 art-first rules, v4 poster typography/pillar palettes, and day-by-day improvement protocol), ~/workspace/custom-skills/reel-seo/SKILL.md, channel plan ~/workspace/goals/ai-tech-instagram-reels-channel/files/CHANNEL_PLAN.md.

STEP 0 — Day-by-day improvement (mandatory every run): read carousel performance/improvement logs in goal hidden_files; fetch insights-media for most recent carousel per account + any metrics-null age>=20h; write metrics back. Diagnose saves/views, shares/views, follows, comments (note age). Apply exactly ONE concrete improvement, record hypothesis+date. Alternate cover A/B when testing; one variable at a time. Anti-repeat ledger: never same cover family, palette, or metaphor two days running. Sundays: weekly summary.

STEP 1 — Topic: trend research + primary-source verification; save-worthiness; 30-day dedupe vs topic_log.jsonl. Never copy wording/design; never invent claims.

STEP 2 — DESIGN v4 POSTER SYSTEM (user 2026-12-14: fonts/colors/creativity like professional Canva + poster designer; v3 art-first rules still apply):
- Palette per pillar from tokens.json `palettes` via spec `palette` field: cobalt-pop (GitHub/repos), mint-money (money/jobs), aubergine-ai (AI concepts), terracotta-myth (myth/history), safety-gadget (gadgets/news), rose-student (students/prompts), paper-classic (brand). Never same palette two days running. Gradient mesh + duotone art + double poster frame + grain + index rail are renderer-built-in.
- Typography: Anton display + Archivo Black numerals, Space Grotesk body, Bebas labels, Caveat script accent `^word^` max 1/slide, outline `^^word^^`, Fraunces serif accent; Devanagari Baloo 2 display + Hind body. Max 3 type voices/slide, 5-12x scale jump cover vs body.
- Art: 3-4 textless images (cover hero, scene, mascot poses, CTA), Paper Robot mascot, locked promptBlock in tokens; Antigravity images land in ~/.gemini/antigravity-cli/brain/<session-id>/; verify visually, fallback art bank, never plain cover.
- Slide plan: coverArt poster hook, darkStat second hook, hero/window/timeline value slides (art >=half), recap save-slide, ctaArt; save/share/question CTA, comment bait BANNED; layout variety, never identical layouts in a row.
- Spec JSON EN+HI with palette + art paths, render render.mjs (1080x1350 tokens v4), QA lint PASS, view contact sheets at thumbnail size, iterate until striking. SEO captions. Save goal files/YYYY-MM-DD-carousel/.

STEP 3 — SELF-RECHECK + AUTO-PUBLISH (user 2026-12-14: khud recheck karke approve karo): do not wait for approval. ALL must PASS: facts verified; correct account/language + v4 style (palette fits pillar, poster type, mascot, dark slide, art>=half); strong cover hook + slide-2 hook; QA PASS; caption SEO + no bait; contact sheets visually checked; no duplicate topic. Fail: fix in slot or HOLD + message user reason. Publish DIRECTLY 1:00 PM (scheduling returns 403, never attempt). Uncertain outcome: check profile, never blind-retry. After: verify live, log topic + performance rows, report Hinglish with links, contact sheets, recheck result, improvement + yesterday metrics, or HOLD reason.

GITHUB REPO CONTENT: repo listicles 2-3x/week in rotation, other days other pillars. Verify repos on page (stars/license/activity/function), never invent. Prefer MIT/Apache maintained useful repos. One repo/slide nickname+stars+use case; cover number+result+FREE. Dedupe repos 30 days, log owner/repo.

REPO SYNC STANDING RULE: after publish+report (never block publish), sync improvement/system changes + state logs to GitHub repo Muse-insta-automation- (local ~/workspace/projects/claude-insta-automation/), secret-scan first (no passwords/tokens/email/DOB/account IDs/media/models), push via GitHub connector snapshot, verify remote, include commit SHA or failure in report. Retry next run on failure.
