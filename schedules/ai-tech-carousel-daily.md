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
  presentation_locale: en-US
---
Daily Instagram carousel production for BOTH AI/tech accounts. Production starts 12:00 PM IST, publish target 1:00 PM IST. Additive to reels workflow — never disturb reel schedules (5 AM/5 PM), locked styles, or voices. Carousel render is light; no RAM clash expected.

Accounts: English @aionpaper.daily, Hinglish @kagazparai. One topic per day, both language versions, paper-brand style.

Read first: ~/workspace/custom-skills/carousel-designer/SKILL.md (including creativity layer v2 rules and day-by-day improvement protocol), ~/workspace/custom-skills/reel-seo/SKILL.md, channel plan ~/workspace/goals/ai-tech-instagram-reels-channel/files/CHANNEL_PLAN.md.

STEP 0 — Day-by-day improvement (user instruction 2026-12-13, mandatory every run):
- Read hidden_files/carousel_performance_log.jsonl and hidden_files/carousel_improvement_log.md in the goal workspace.
- Fetch insights-media via instagram-cli for the most recent carousel on each account, plus any logged carousel with metrics null and age >= 20h; write metrics back into the performance log. Available: views, viewers (estimated), likes, comments, shares, saves, reposts, follows, profile visits. Per-slide retention is NOT exposed — never claim it.
- Diagnose saves/views, shares/views, follows, comments vs prior days (note post age differences). Apply exactly ONE concrete improvement today (cover variant/design, hook wording, visual device variety, slide count, CTA, pillar) and record hypothesis + change with date in the improvement log. Alternate cover A/B when testing; one variable at a time.
- On Sundays, include a weekly summary for the user: best/worst carousel per account, saves/shares trend, which improvements worked, next week's test plan.

STEP 1 — Topic: trend research (Instagram/X) + primary-source fact verification; score for save-worthiness; dedupe 30 days against hidden_files/topic_log.jsonl (reels + carousels share the log). Never copy another creator's wording/design; never invent claims/stats.

STEP 2 — Design + render: slide plan per carousel-designer skill (cover visual-metaphor hook with number, slide-2 second hook, one idea + one visual device per slide, recap save-slide, save/share/question CTA — comment-keyword bait BANNED). Spec JSON EN + HI, render with ~/workspace/tools/reels-system/carousel/render.mjs (1080x1350), QA lint must PASS (overflow, contrast, rhythm, bait check), view both contact sheets yourself and fix plain/repetitive slides. SEO captions per reel-seo skill (keyword first line, 3-5 hashtags, real question CTA). Save run under goal files/YYYY-MM-DD-carousel/ (specs, slides, contact sheets, captions, alt text).

STEP 3 — SELF-RECHECK + AUTO-PUBLISH (user instruction 2026-12-14 00:50 IST: "Tum khud recheck karke approve kar diya karo" — replaces the user-approval gate for scheduled daily content). Do NOT wait for user approval. Before publishing EACH carousel, run the strict self-recheck checklist; ALL must PASS: (a) every fact/claim verified against a primary source, no invented claims/stats; (b) correct account/language mapping (English @aionpaper.daily, Hinglish @kagazparai) and paper-brand style; (c) cover hook strong (visual metaphor + number/big hook text, slide-2 second hook); (d) QA lint PASS (1080x1350 slides, no text overflow, contrast ok, rhythm/device variety, correct slide order); (e) caption SEO ok, save/share/question CTA, no engagement bait / comment-keyword; (f) both contact sheets visually checked slide by slide, no garbled text/overlap/plain repetitive slides; (g) topic not a duplicate (30-day topic log). If ANY check fails or is uncertain: fix it if possible within the slot and recheck; if it cannot be fixed, HOLD that publish and message the user with the exact reason — never publish failing or uncertain content. If all checks pass, publish via instagram-cli post-feed multi-file in slide order to each account DIRECTLY at/around 1:00 PM without waiting for the user — never use Instagram post scheduling (connector scheduled-post returned HTTP 403 on 2026-12-14 and delayed publish ~23 min; produce by ~12:45, self-recheck, publish immediately); if outcome uncertain, check profile first, never retry blindly. After publish: verify live/public, log topic in topic_log.jsonl, append performance-log rows (metrics null), report to user in Hinglish with live links, preview contact sheets shared in the report, self-recheck result (what was checked), today's improvement + yesterday's metrics, or HOLD reason if held.

GITHUB REPO CONTENT (user 2026-12-14: "GitHub repos ke videos bhi viral hote hai, vo daal sakte ho"): Repo listicles are a regular carousel format in rotation — at least 2-3 carousels per week should be GitHub-repo listicles (e.g. "5 free repos jo X kaam karte hain"), other days rotate other pillars. Repo discovery: GitHub trending + search, verify every repo on its page — exists, stars, license, last activity, what it does, who it is for, free/self-hosted angle. Never invent stars/features. Prefer MIT/Apache, actively maintained, useful to normal users/students/creators; avoid sketchy/scraper/ban-risk tools. One repo per slide with nickname, star count, one-line use case; cover = number + result + FREE. Dedupe: same repo not repeated within 30 days across reels+carousels; log repo names (owner/repo) in topic log. All existing rules still apply: paper-brand design, creativity rules, QA lint, improvement loop, self-recheck auto-publish, no comment bait.
