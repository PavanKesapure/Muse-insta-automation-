# Schedules — recreate these four cron jobs

> **PAUSED 2026-12-20 22:00 IST (Pavan):** morning + evening reel jobs
> (`ai-tech-reels-morning`, `ai-tech-reels-evening`) are PAUSED and
> `enabled: false` — stop making the current type of videos; new
> reference @letsdecode.shivam. Do not produce/publish old-type reels
> (incl. held Test2 cinetic, Test3) until Pavan approves the new
> format and explicitly says resume. Original instructions are
> preserved below the pause note in each schedule file. Carousel
> (Mon/Wed/Fri) and nightly research are NOT paused.

Updated 2026-12-16 (schedule update 22:08 IST, English-only mode:
only @aionpaper.daily; @kagazparai permanently disabled). Each
`.md` file is the saved job definition (frontmatter + body; the
nightly file is a sanitized purpose/rules summary). Recreate with
Muse cron tools: same `id`, `title`, schedule, timezone
`Asia/Kolkata`, `mode: task`, owner
`goal:ai-tech-instagram-reels-channel`, body = everything below
the frontmatter. Replace `<your-main-chat-id>` in delivery with
the chat that should receive reports. Read back each job after
creating and verify next runs. IMPORTANT ORDER: create the
goal/tracked item `ai-tech-instagram-reels-channel` FIRST (cron
owner must exist), then the four jobs. Carousel publishes
DIRECTLY at its rotating target — Instagram scheduling returns
HTTP 403 via the connector, never schedule the post itself.
Account safety guardrails + EN-only override sections at the end
of each job file are part of the job; do not drop them.

Publish times rotate by weekday (security + viral-time trial);
log slot + weekday + target vs actual publish time + live link
per publish. Full tables: channel/CHANNEL_PLAN.md
"Schedule update 2026-12-16".

- ai-tech-reels-morning.md — production daily 05:00 IST; publish
  Mon 07:00, Tue 06:30, Wed 07:30, Thu 07:00, Fri 08:00,
  Sat 09:00, Sun 10:00
- ai-tech-carousel-daily.md — production Mon/Wed/Fri ONLY 12:00
  IST (weekly cron, dow [Mon, Wed, Fri]); publish Mon 13:00,
  Wed 12:30, Fri 13:30
- ai-tech-reels-evening.md — production daily 17:00 IST (GitHub
  trending); publish Mon 19:00, Tue 19:30, Wed 18:30, Thu 20:00,
  Fri 19:00, Sat 18:00, Sun 19:30
- ai-tech-nightly-improvement-research.md — daily 22:00 IST;
  videos/engine/views research + GitHub improvement hunt, max
  one tested low-risk improvement/night, nightly report
