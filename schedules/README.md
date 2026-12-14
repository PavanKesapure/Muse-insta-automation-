# Schedules — recreate these three cron jobs

Each `.md` file is the exact saved job definition (frontmatter + body).
Recreate with Muse cron tools: same `id`, `title`, daily `time`,
timezone `Asia/Kolkata`, `mode: task`, owner
`goal:ai-tech-instagram-reels-channel`, timeout 7200s, body = everything
below the frontmatter. Replace `<your-main-chat-id>` in delivery with the
chat that should receive reports. Read back each job after creating and
verify next run times: 05:00, 12:00, 17:00 IST daily.

- ai-tech-reels-morning.md — 05:00 production, 07:00 publish
- ai-tech-carousel-daily.md — 12:00 production, 13:00 publish
- ai-tech-reels-evening.md — 17:00 production, 19:00 publish (GitHub trending)
