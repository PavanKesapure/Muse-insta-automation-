#!/usr/bin/env bash
# Muse Insta Automation — bootstrap installer (idempotent).
# Inspect before running. Installs files + clones style engines.
# Does NOT download voice models, sign in anywhere, or create schedules —
# those steps are in README.md (models ~7GB, logins are user-only).
set -euo pipefail
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
WS="$HOME/workspace"

echo "== Skills -> $WS/custom-skills/"
mkdir -p "$WS/custom-skills"
for s in paper-reel papercut-explainer reel-script-writer reel-storyboard reel-seo carousel-designer; do
  mkdir -p "$WS/custom-skills/$s"
  cp "$REPO_DIR/skills/$s/SKILL.md" "$WS/custom-skills/$s/SKILL.md"
done

echo "== Reels system -> $WS/tools/reels-system/"
mkdir -p "$WS/tools/reels-system/carousel" "$WS/tools/reels-system/templates" "$WS/tools/voice"
cp "$REPO_DIR/reels-system/pipeline.py" "$REPO_DIR/reels-system/voice.py" \
   "$REPO_DIR/reels-system/README.md" "$REPO_DIR/reels-system/SCRIPT_SCORING.md" \
   "$REPO_DIR/reels-system/reference_patterns.md" "$WS/tools/reels-system/"
cp "$REPO_DIR/reels-system/carousel/render.mjs" "$REPO_DIR/reels-system/carousel/tokens.json" \
   "$WS/tools/reels-system/carousel/"
cp "$REPO_DIR/reels-system/templates/storyboard.example.json" "$WS/tools/reels-system/templates/"
cp "$REPO_DIR/reels-system/voice/gen_sample.py" "$WS/tools/voice/gen_sample.py"

echo "== Style engines -> $WS/tools/video-studio/repos/"
mkdir -p "$WS/tools/video-studio/repos"
[ -d "$WS/tools/video-studio/repos/paper-reel" ] || \
  git clone --depth 1 https://github.com/haiderfarooq3/paper-reel "$WS/tools/video-studio/repos/paper-reel"
[ -d "$WS/tools/video-studio/repos/papercut-explainer" ] || \
  git clone --depth 1 https://github.com/0xS4N4TG/papercut-explainer "$WS/tools/video-studio/repos/papercut-explainer"

echo "== Goal workspace + state continuity"
GOAL="$WS/goals/ai-tech-instagram-reels-channel"
mkdir -p "$GOAL/files" "$GOAL/hidden_files"
cp "$REPO_DIR/channel/CHANNEL_PLAN.md" "$GOAL/files/CHANNEL_PLAN.md"
for f in topic_log.jsonl reels_performance_log.jsonl carousel_performance_log.jsonl \
         reels_improvement_log.md carousel_improvement_log.md; do
  [ -f "$GOAL/hidden_files/$f" ] || cp "$REPO_DIR/state/$f" "$GOAL/hidden_files/$f"
done

cat <<'NEXT'

Files installed. Remaining manual steps (see README.md):
1. npm install in both engine repos; Chromium for paper-reel.
2. Kokoro + Chatterbox models download (sources/sizes in README).
3. Antigravity CLI install + Google sign-in (user, secure flow).
4. Link Instagram accounts via Muse connector (user login).
5. Recreate the 3 cron jobs from schedules/ and read them back.
NEXT
