#!/usr/bin/env python3
"""Metrics v2 for the AI/tech Instagram channel (stdlib only).

One row per (url, checkpoint), checkpoint in {24h, 72h, 7d} checked at
fixed ages after publish (+-2h window; off-window rows are flagged, never
silently relabelled). A "pending" row registers a published post that has
no checkpoint metrics yet; the first real checkpoint upsert removes it.

Why v2 (overnight wave-1 pipeline audit, 2026-12-16): the v1 logs appended
a null placeholder row and later a second metrics row for the same post,
had no publish timestamp (so check ages varied ~2-24h and views were not
comparable), stored no derived rates, and carried no script_score / hook /
CTA join fields, so no lever could be credited or blamed.

Schema (one JSON object per line):
  schema_version, kind (reel|carousel), date, slot, account, lang, url,
  topic, pillar, repo, published_at, published_at_source, checkpoint,
  checkpoint_source (fixed_age|legacy_bucket|pending), checked_at,
  age_hours, off_window,
  hook_type, hook_text, cta_type (question|keyword|save_share|none|unknown),
  cta_keyword, script_score, voice_backend, cover_type, format, palette,
  slides, duration_s, strong_motion_pct (QA >=5%-pixels tier, 2026-12-18;
  joins pipeline qa motion so strong-motion vs skip/watch is measurable),
  metrics{views,viewers,likes,comments,shares,saves,reposts,follows,
          profile_visits,avg_watch_s,skip_3s_pct},
  derived{reach, sends_per_reach, saves_per_reach, likes_per_reach,
          comments_per_reach, follows_per_reach, profile_visits_per_reach,
          watch_ratio, views_per_viewer},
  source (where the row came from), notes

"Reach" = viewers (unique). Instagram "sends" == shares in the connector
payload; the derived rate is named sends_per_reach to match CHANNEL_PLAN
decision rules. watch_ratio = avg_watch_s / duration_s.

Commands:
  migrate    v1 reels+carousel logs -> v2 file (originals untouched,
             duplicate placeholder/metrics rows merged, nothing dropped;
             re-running preserves rows already in the v2 file)
  upsert     insert/replace one (url, checkpoint) row; unspecified fields
             keep their previous values, so a metrics-only update never
             wipes topic/script fields recorded at publish time
  register   shorthand: upsert a pending row at publish time
  due        checkpoints that are due/overdue right now
  dashboard  Sunday markdown dashboard (per-account medians, decision-rule
             flags, min-n noise guard, previous-week comparison)
  validate   schema/consistency check, non-zero exit on problems

Minimum-n noise guard (wave-1): no format decision on <4 measured posts
per account or median viewers <100. Flags still print, marked suppressed.
"""

import argparse
import json
import os
import re
import statistics
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
CHECKPOINTS = {"24h": 24.0, "72h": 72.0, "7d": 168.0}
WINDOW_H = 2.0  # fixed-age tolerance
METRIC_FIELDS = ["views", "viewers", "likes", "comments", "shares", "saves",
                 "reposts", "follows", "profile_visits", "avg_watch_s",
                 "skip_3s_pct"]
META_FIELDS = ["kind", "date", "slot", "account", "lang", "topic", "pillar",
               "repo", "published_at", "published_at_source", "hook_type",
               "hook_text", "cta_type", "cta_keyword", "script_score",
               "voice_backend", "cover_type", "format", "palette", "slides",
               "duration_s", "strong_motion_pct", "notes"]
MIN_POSTS = 4
MIN_MEDIAN_VIEWERS = 100

DEFAULT_DIR = Path.home() / "workspace/goals/ai-tech-instagram-reels-channel"
DEFAULT_FILE = DEFAULT_DIR / "hidden_files/reels_performance_v2.jsonl"


# ---------------------------------------------------------------- helpers
def parse_ts(s):
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=IST)


def fmt_ts(dt):
    return dt.astimezone(IST).isoformat(timespec="minutes") if dt else None


def norm_url(u):
    return (u or "").strip().rstrip("/") + "/" if u else u


def load_rows(path):
    rows = []
    p = Path(path)
    if not p.exists():
        return rows
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as e:
            raise SystemExit(f"{path}:{i}: invalid JSON: {e}")
    return rows


def save_rows(path, rows):
    """Atomic write (tmp + rename): a restart mid-write never truncates."""
    order = {"pending": 0, "24h": 1, "72h": 2, "7d": 3}
    rows = sorted(rows, key=lambda r: (r.get("date") or "", r.get("account") or "",
                                       r.get("url") or "",
                                       order.get(r.get("checkpoint"), 9)))
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                   encoding="utf-8")
    os.replace(tmp, p)
    return rows


def derive(row):
    m = row.get("metrics") or {}
    reach = m.get("viewers")
    dur = row.get("duration_s") or m.get("duration_s")

    def rate(num):
        if num is None or not reach:
            return None
        return round(num / reach, 6)

    watch = None
    if m.get("avg_watch_s") is not None and dur:
        watch = round(m["avg_watch_s"] / dur, 6)
    vpv = None
    if m.get("views") is not None and reach:
        vpv = round(m["views"] / reach, 6)
    return {
        "reach": reach,
        "sends_per_reach": rate(m.get("shares")),
        "saves_per_reach": rate(m.get("saves")),
        "likes_per_reach": rate(m.get("likes")),
        "comments_per_reach": rate(m.get("comments")),
        "follows_per_reach": rate(m.get("follows")),
        "profile_visits_per_reach": rate(m.get("profile_visits")),
        "watch_ratio": watch,
        "views_per_viewer": vpv,
    }


def finalise(row):
    """Recompute age/off-window/derived so they can never drift from inputs."""
    row["schema_version"] = 2
    row["url"] = norm_url(row.get("url"))
    if row.get("duration_s") is None and (row.get("metrics") or {}).get("duration_s"):
        row["duration_s"] = row["metrics"]["duration_s"]
    pub, chk = parse_ts(row.get("published_at")), parse_ts(row.get("checked_at"))
    if pub and chk:
        row["age_hours"] = round((chk - pub).total_seconds() / 3600, 2)
    else:
        row.setdefault("age_hours", None)
    cp = row.get("checkpoint")
    if cp in CHECKPOINTS and row.get("age_hours") is not None:
        row["off_window"] = abs(row["age_hours"] - CHECKPOINTS[cp]) > WINDOW_H
    else:
        row["off_window"] = None
    row["derived"] = derive(row)
    return row


def upsert(rows, new):
    """Insert/replace by (url, checkpoint). Returns (rows, action).

    Merge rule: fields present (non-None) in `new` win; absent fields keep
    the stored value. Metrics merge per-field the same way. A real
    checkpoint supersedes the post's pending row.
    """
    key = (norm_url(new.get("url")), new.get("checkpoint"))
    action = "inserted"
    out = []
    for r in rows:
        rk = (norm_url(r.get("url")), r.get("checkpoint"))
        if rk == key:
            merged = dict(r)
            for k, v in new.items():
                if k == "metrics":
                    mm = dict(r.get("metrics") or {})
                    mm.update({a: b for a, b in (v or {}).items() if b is not None})
                    merged["metrics"] = mm or None
                elif v is not None:
                    merged[k] = v
            new = merged
            action = "updated"
        elif key[1] in CHECKPOINTS and rk == (key[0], "pending"):
            action = "inserted (pending superseded)"
            # carry publish-time fields (repo/topic/score...) forward;
            # the metrics row wins where it has a value
            carried = {k: v for k, v in r.items()
                       if v is not None and k not in
                       ("checkpoint", "checkpoint_source", "checked_at",
                        "age_hours", "off_window", "derived", "metrics")}
            carried.update({k: v for k, v in new.items() if v is not None})
            new = carried
            continue  # drop pending placeholder
        else:
            out.append(r)
    out.append(finalise(new))
    return out, action


# ------------------------------------------------- run-folder join fields
def scan_runs(runs_dir):
    """url -> {script_score, voice_backend, hook_text, cta_type, ...}
    from run folders' state.json / script_score.md / storyboard / caption.
    Best-effort and honest: unknown stays absent, never invented."""
    joined = {}
    base = Path(runs_dir)
    if not base.exists():
        return joined
    for run in sorted(base.glob("2026-*")):
        if not run.is_dir():
            continue
        scores = {}
        sf = run / "script_score.md"
        if sf.exists():
            text = sf.read_text(encoding="utf-8", errors="ignore")
            for lang, pat in (("en", r"\bEN\b[^\d]{0,12}(\d{1,3})\s*/\s*100"),
                              ("hi", r"\bHI\b[^\d]{0,12}(\d{1,3})\s*/\s*100")):
                mm = re.search(pat, text)
                if mm:
                    scores[lang] = int(mm.group(1))
        state_f = run / "state.json"
        if not state_f.exists():
            continue
        try:
            state = json.loads(state_f.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        for v in state.get("versions", []):
            url = norm_url(v.get("url"))
            if not url:
                continue
            lang = "en" if "aionpaper" in (v.get("account") or "") else "hi"
            info = {"script_score": v.get("script_score") or scores.get(lang),
                    "voice_backend": v.get("voice"),
                    "duration_s": v.get("duration_s"),
                    "topic": v.get("topic"), "pillar": v.get("pillar")}
            sb = run / f"storyboard_{lang}.json"
            if sb.exists():
                try:
                    s = json.loads(sb.read_text(encoding="utf-8"))
                    info["hook_text"] = s.get("hook") or (
                        (s.get("scenes") or [{}])[0].get("on_screen"))
                    if s.get("cta_keyword"):
                        info["cta_type"], info["cta_keyword"] = "keyword", s["cta_keyword"]
                    elif s.get("cta_question"):
                        info["cta_type"] = "question"
                except (json.JSONDecodeError, OSError):
                    pass
            qa = run / f"qa_{lang}.json"
            if qa.exists():
                try:
                    q = json.loads(qa.read_text(encoding="utf-8"))
                    info["strong_motion_pct"] = (
                        q.get("motion") or {}).get("strong_motion_pct")
                    if info.get("duration_s") is None:
                        info["duration_s"] = q.get("duration_s")
                except (json.JSONDecodeError, OSError):
                    pass
            cap = run / f"caption_{lang}.txt"
            if cap.exists() and not info.get("cta_type"):
                text = cap.read_text(encoding="utf-8", errors="ignore")
                kw = re.search(r"[Cc]omment\s+([A-Z]{3,})\b", text)
                if kw:
                    info["cta_type"], info["cta_keyword"] = "keyword", kw.group(1)
                elif re.search(r"comment", text, re.I) and "?" in text:
                    info["cta_type"] = "question"
            joined[url] = {k: val for k, val in info.items() if val is not None}
    return joined


# ---------------------------------------------------------------- migrate
# Actual publish times where the wave-1 audit / state.json recorded them;
# otherwise the slot target is used and labelled an estimate.
KNOWN_PUBLISHED = {
    ("2026-12-14", "morning"): "2026-12-14T09:01+05:30",
    ("2026-12-14", "evening"): "2026-12-14T18:44+05:30",
    ("2026-12-14", "carousel"): "2026-12-14T13:23+05:30",
    ("2026-12-15", "morning"): "2026-12-15T07:18+05:30",
    ("2026-12-15", "evening"): "2026-12-15T18:20+05:30",
    ("2026-12-15", "carousel"): "2026-12-15T13:01+05:30",
}
SLOT_TARGET = {"morning": "07:00", "evening": "19:00", "carousel": "13:00"}


def legacy_checkpoint(age_h):
    """Bucket a legacy check into the nearest checkpoint. The row keeps its
    real age_hours + checkpoint_source=legacy_bucket + off_window flag, so
    bucketed rows are never mistaken for fixed-age checks."""
    if age_h is None:
        return "pending"
    if age_h <= 48:
        return "24h"
    if age_h <= 120:
        return "72h"
    return "7d"


def migrate_one(old, kind, joined):
    slot = old.get("slot") or ("carousel" if kind == "carousel" else None)
    date = old.get("date")
    known = KNOWN_PUBLISHED.get((date, slot))
    if known:
        published, pub_src = known, "recorded_actual_approx"
    elif date and slot in SLOT_TARGET:
        published = f"{date}T{SLOT_TARGET[slot]}+05:30"
        pub_src = "slot_target_estimate"
    else:
        published, pub_src = None, None
    checked = old.get("metrics_checked_at")
    metrics = old.get("metrics")
    age = None
    if published and checked:
        age = (parse_ts(checked) - parse_ts(published)).total_seconds() / 3600
    cp = legacy_checkpoint(age) if metrics else "pending"
    row = {
        "kind": kind, "date": date, "slot": slot,
        "account": old.get("account"), "lang": old.get("lang"),
        "url": old.get("url"), "topic": old.get("topic"),
        "pillar": old.get("pillar"), "repo": old.get("repo"),
        "published_at": published, "published_at_source": pub_src,
        "checkpoint": cp,
        "checkpoint_source": "legacy_bucket" if metrics else "pending",
        "checked_at": checked,
        "hook_type": old.get("hook_type"), "hook_text": None,
        "cta_type": None, "cta_keyword": None, "script_score": None,
        "voice_backend": None, "cover_type": old.get("cover_type"),
        "format": old.get("format"), "palette": old.get("palette"),
        "slides": old.get("slides"),
        "duration_s": (metrics or {}).get("duration_s"),
        "metrics": ({k: metrics.get(k) for k in METRIC_FIELDS
                     if metrics.get(k) is not None} or None) if metrics else None,
        "source": f"migrated_v1_{kind}_log",
        "notes": None,
    }
    # join script/hook/CTA fields from run folders; log values win
    for k, v in joined.get(norm_url(old.get("url")), {}).items():
        if row.get(k) is None:
            row[k] = v
    if kind == "carousel" and not row.get("cta_type"):
        row["cta_type"] = "save_share"  # locked carousel CTA style
    return finalise(row)


def cmd_migrate(args):
    joined = scan_runs(args.runs_dir)
    rows = load_rows(args.out)  # preserve anything already in v2
    before = len(rows)
    stats = {"read": 0, "inserted": 0, "updated": 0}
    for path, kind in ((args.reels, "reel"), (args.carousel, "carousel")):
        for old in load_rows(path):
            stats["read"] += 1
            row = migrate_one(old, kind, joined)
            # never overwrite a fixed-age v2 checkpoint with a legacy bucket
            existing = [r for r in rows
                        if norm_url(r.get("url")) == row["url"]
                        and r.get("checkpoint") == row["checkpoint"]]
            if existing and existing[0].get("checkpoint_source") == "fixed_age":
                continue
            rows, action = upsert(rows, row)
            stats["updated" if action == "updated" else "inserted"] += 1
    rows = save_rows(args.out, rows)
    posts = {r["url"] for r in rows}
    measured = [r for r in rows if r.get("metrics")]
    print(f"migrate: read {stats['read']} v1 rows -> {len(rows)} v2 rows "
          f"({len(posts)} posts, {len(measured)} measured checkpoint rows, "
          f"{len(rows) - len(measured)} pending); "
          f"{stats['inserted']} inserted, {stats['updated']} merged into "
          f"existing (v2 had {before} rows before). Originals untouched.")
    return 0


# ----------------------------------------------------------------- upsert
def cmd_upsert(args):
    rows = load_rows(args.file)
    metrics = {f: getattr(args, f) for f in METRIC_FIELDS
               if getattr(args, f) is not None}
    new = {f: getattr(args, f) for f in META_FIELDS if getattr(args, f) is not None}
    new.update({
        "url": args.url,
        "checkpoint": args.checkpoint,
        "checkpoint_source": "pending" if args.checkpoint == "pending" else "fixed_age",
        "checked_at": args.checked_at or (fmt_ts(datetime.now(IST))
                                          if metrics else None),
        "metrics": metrics or None,
        "source": args.source or "manual_upsert",
    })
    if args.from_runs:
        for k, v in scan_runs(args.from_runs).get(norm_url(args.url), {}).items():
            new.setdefault(k, v)
    if args.checkpoint != "pending" and not metrics:
        print("warning: checkpoint row with no metrics", file=sys.stderr)
    rows, action = upsert(rows, new)
    save_rows(args.file, rows)
    saved = [r for r in rows if r["url"] == norm_url(args.url)
             and r["checkpoint"] == args.checkpoint][0]
    print(f"{action}: {saved['url']} [{args.checkpoint}] "
          f"age={saved.get('age_hours')}h off_window={saved.get('off_window')} "
          f"derived={json.dumps(saved['derived'])}")
    return 0


def cmd_due(args):
    rows = load_rows(args.file)
    now = parse_ts(args.now) or datetime.now(IST)
    by_url = {}
    for r in rows:
        by_url.setdefault(r["url"], []).append(r)
    due = []
    for url, rs in sorted(by_url.items()):
        pub = parse_ts(rs[0].get("published_at"))
        if not pub:
            continue
        # a legacy-bucketed row does not satisfy the fixed-age checkpoint;
        # a late fixed-age check upserts over it (off_window flags the age)
        have = {r["checkpoint"] for r in rs
                if r.get("metrics") and r.get("checkpoint_source") == "fixed_age"}
        for cp, hours in CHECKPOINTS.items():
            when = pub + timedelta(hours=hours)
            if cp not in have and now >= when - timedelta(hours=WINDOW_H):
                due.append((when, rs[0], cp, now > when + timedelta(hours=WINDOW_H)))
    if not due:
        print(f"due: nothing due at {fmt_ts(now)}")
    for when, r, cp, overdue in sorted(due, key=lambda x: (x[0], x[1]["url"], x[2])):
        print(f"{'OVERDUE' if overdue else 'DUE    '} {cp:>4}  {r.get('account')} "
              f"{r.get('kind')} {r.get('date')} {r.get('slot')}  "
              f"target {fmt_ts(when)}  {r['url']}  {r.get('topic') or ''}")
    return 0


# -------------------------------------------------------------- dashboard
def latest_per_post(rows):
    order = {"pending": 0, "24h": 1, "72h": 2, "7d": 3}
    best = {}
    for r in rows:
        if not r.get("metrics"):
            continue
        cur = best.get(r["url"])
        if cur is None or order.get(r["checkpoint"], 9) >= order.get(cur["checkpoint"], 9):
            best[r["url"]] = r
    return list(best.values())


def med(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def pct(v, digits=2):
    return "—" if v is None else f"{v * 100:.{digits}f}%"


def num(v, digits=0):
    return "—" if v is None else f"{v:,.{digits}f}"


def account_block(rows, kind):
    """rows: latest-per-post measured rows for one account+kind."""
    m = [r["metrics"] for r in rows]
    d = [r["derived"] for r in rows]
    return {
        "n": len(rows),
        "median_viewers": med([x.get("viewers") for x in m]),
        "max_viewers": max([x["viewers"] for x in m if x.get("viewers") is not None],
                           default=None),
        "median_watch": med([x.get("watch_ratio") for x in d]),
        "median_skip": med([x.get("skip_3s_pct") for x in m]),
        "median_sends": med([x.get("sends_per_reach") for x in d]),
        "median_saves": med([x.get("saves_per_reach") for x in d]),
        "median_likes": med([x.get("likes_per_reach") for x in d]),
        "median_follows_rate": med([x.get("follows_per_reach") for x in d]),
        "follows_total": sum(x.get("follows") or 0 for x in m),
        "profile_visits_total": sum(x.get("profile_visits") or 0 for x in m),
        "median_score": med([r.get("script_score") for r in rows]),
    }


def decision_flags(acct_rows, block):
    """CHANNEL_PLAN decision rules. Returns list of (flag, detail)."""
    flags = []
    skips = [r["metrics"].get("skip_3s_pct") for r in acct_rows
             if r["metrics"].get("skip_3s_pct") is not None]
    if len([s for s in skips if s > 40]) >= 2:
        flags.append(("HOOK", f"skip>40% on {len([s for s in skips if s > 40])} reels "
                              f"(median {block['median_skip']:.1f}%) -> hook formula badlo"))
    if block["median_watch"] is not None and block["median_watch"] < 0.35:
        flags.append(("WATCH", f"median avg-watch {pct(block['median_watch'], 1)} <35% "
                               f"-> script chhota / mid open-loop"))
    if block["median_sends"] is not None and block["median_sends"] < 0.003:
        flags.append(("SENDS", f"median sends/reach {pct(block['median_sends'])} <0.3% "
                               f"-> share-trigger revise"))
    if block["median_sends"] is not None and block["median_sends"] > 0.015:
        flags.append(("DOUBLE-DOWN", f"median sends/reach {pct(block['median_sends'])} "
                                     f">1.5% -> is format ko double-down"))
    if block["median_viewers"] and block["max_viewers"] \
            and block["max_viewers"] >= 2 * block["median_viewers"] \
            and block["max_viewers"] >= MIN_MEDIAN_VIEWERS:
        flags.append(("DOUBLE-DOWN", f"best reel {num(block['max_viewers'])} viewers "
                                     f">=2x median -> winner format part-2 in 7-10d"))
    if block["median_follows_rate"] is not None and block["median_follows_rate"] < 0.003:
        flags.append(("FOLLOWS", f"median follows/viewers "
                                 f"{pct(block['median_follows_rate'])} <0.3% "
                                 f"-> conversion fix (funnel/end-card)"))
    elif block["median_follows_rate"] is not None \
            and block["median_follows_rate"] > 0.005 \
            and (block["median_viewers"] or 0) < MIN_MEDIAN_VIEWERS:
        flags.append(("REACH", f"follows/viewers {pct(block['median_follows_rate'])} "
                               f">0.5% but viewers kam -> reach fix (hook/sends)"))
    # pillar pause: >=4 reels in a pillar, median viewers <50% of account
    # median, sends ~0
    by_pillar = {}
    for r in acct_rows:
        by_pillar.setdefault(r.get("pillar") or "?", []).append(r)
    for pillar, prs in sorted(by_pillar.items()):
        if len(prs) >= 4 and block["median_viewers"]:
            pm = med([r["metrics"].get("viewers") for r in prs])
            ps = med([r["derived"].get("sends_per_reach") for r in prs])
            if pm is not None and pm < 0.5 * block["median_viewers"] \
                    and (ps is None or ps < 0.001):
                flags.append(("PILLAR-PAUSE", f"'{pillar}' {len(prs)} reels, median "
                                              f"viewers {num(pm)} <50% account median, "
                                              f"sends ~0 -> 2 hafte pause"))
    return flags


def dashboard(rows, end_date):
    start = end_date - timedelta(days=6)
    prev_start, prev_end = start - timedelta(days=7), start - timedelta(days=1)

    def row_date(r):
        # Legacy rows may lack "date"; fall back to published_at's IST date part.
        return r.get("date") or (r.get("published_at") or "")[:10] or None

    def in_window(r, a, b):
        d = row_date(r)
        return d and a.isoformat() <= d <= b.isoformat()

    latest = latest_per_post(rows)
    week = [r for r in latest if in_window(r, start, end_date)]
    prev = [r for r in latest if in_window(r, prev_start, prev_end)]
    accounts = sorted({r.get("account") for r in rows if r.get("account")})
    legacy = [r for r in rows if r.get("checkpoint_source") == "legacy_bucket"]
    pending = [r for r in rows if r.get("checkpoint") == "pending"]

    out = [f"# Sunday dashboard — week {start.isoformat()} to {end_date.isoformat()} (IST)",
           "",
           f"Measured posts this week: {len(week)} "
           f"(previous week {len(prev)}). Rates use reach = viewers; "
           f"sends = shares. One row per post = its latest checkpoint.",
           ""]
    for kind, title in (("reel", "Reels"), ("carousel", "Carousels")):
        out += [f"## {title}", "",
                "| Account | n | Median viewers | Max viewers | Median watch | "
                "Median skip | Sends/reach | Saves/reach | Likes/reach | Follows | "
                "Profile visits | Median script score |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for acct in accounts:
            cur = [r for r in week if r["kind"] == kind and r["account"] == acct]
            b = account_block(cur, kind)
            out.append(
                f"| @{acct} | {b['n']} | {num(b['median_viewers'])} | "
                f"{num(b['max_viewers'])} | {pct(b['median_watch'], 1)} | "
                f"{'—' if b['median_skip'] is None else format(b['median_skip'], '.1f') + '%'} | "
                f"{pct(b['median_sends'])} | {pct(b['median_saves'])} | "
                f"{pct(b['median_likes'])} | {b['follows_total']} | "
                f"{b['profile_visits_total']} | {num(b['median_score'])} |")
        out.append("")
        # previous-week comparison (median viewers / sends)
        out.append("Previous week (median viewers / sends/reach): " + "; ".join(
            f"@{a} {num(account_block([r for r in prev if r['kind'] == kind and r['account'] == a], kind)['median_viewers'])}"
            f" / {pct(account_block([r for r in prev if r['kind'] == kind and r['account'] == a], kind)['median_sends'])}"
            for a in accounts) + ".")
        out.append("")

    out += ["## Decision flags (CHANNEL_PLAN rules, reels)", ""]
    for acct in accounts:
        cur = [r for r in week if r["kind"] == "reel" and r["account"] == acct]
        b = account_block(cur, "reel")
        noise = b["n"] < MIN_POSTS or (b["median_viewers"] or 0) < MIN_MEDIAN_VIEWERS
        out.append(f"### @{acct} — n={b['n']}, median viewers {num(b['median_viewers'])}"
                   + (" — **NOISE: min-n guard active** "
                      f"(need >={MIN_POSTS} posts and median viewers "
                      f">={MIN_MEDIAN_VIEWERS}); no format decision on this data."
                      if noise else " — min-n guard passed."))
        flags = decision_flags(cur, b)
        if not flags:
            out.append("- No decision rule triggered.")
        for name, detail in flags:
            prefix = "would-flag (suppressed: noise)" if noise else "FLAG"
            out.append(f"- {prefix} [{name}] {detail}")
        out.append("")

    out += ["## Followers block", "",
            "Follows attributed to this week's measured posts: " + "; ".join(
                f"@{a} {account_block([r for r in week if r['account'] == a], 'reel')['follows_total']}"
                for a in accounts) +
            ". Account follower total / phased target (wk1-2: 50-200/wk, "
            "bar 1,000/wk) is not in the metrics log — read it from the "
            "profile at dashboard time, do not estimate it here.", ""]

    out += ["## Per-post (latest checkpoint)", "",
            "| Date | Account | Kind | Topic | Score | Hook | CTA | CP | Age h | "
            "Viewers | Watch | Skip | Sends/r | Saves/r | Follows |",
            "|---|---|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in sorted(week, key=lambda x: (row_date(x) or '', x.get('account') or '', x.get('kind') or '')):
        m, d = r["metrics"], r["derived"]
        topic = (r.get("topic") or "").replace("|", "/")[:48]
        out.append(
            f"| {row_date(r)} | @{r.get('account')} | {r.get('kind')} | [{topic}]({r['url']}) | "
            f"{num(r.get('script_score'))} | {r.get('hook_type') or r.get('hook_text') or '—'} | "
            f"{r.get('cta_type') or '—'} | {r['checkpoint']} | {num(r.get('age_hours'), 1)} | "
            f"{num(m.get('viewers'))} | {pct(d.get('watch_ratio'), 1)} | "
            f"{'—' if m.get('skip_3s_pct') is None else format(m['skip_3s_pct'], '.1f') + '%'} | "
            f"{pct(d.get('sends_per_reach'))} | {pct(d.get('saves_per_reach'))} | "
            f"{num(m.get('follows'))} |")
    out.append("")

    out += ["## Checkpoint coverage / data quality", "",
            f"- Rows total {len(rows)}; posts {len({r['url'] for r in rows})}; "
            f"pending (published, no metrics yet) {len(pending)}"
            + (": " + ", ".join(f"{row_date(r) or '?'} @{r.get('account') or '?'} "
                                f"{r.get('kind') or '?'}"
                                for r in pending) if pending else "") + ".",
            f"- Legacy-bucketed rows {len(legacy)}: migrated v1 checks taken at "
            "varying ages, bucketed to nearest checkpoint with real age_hours "
            "kept — compare with care; fixed-age 24h/72h/7d checks replace "
            "them going forward.",
            f"- Off-window rows {len([r for r in rows if r.get('off_window')])} "
            f"(checked outside +-{WINDOW_H:.0f}h of checkpoint target).",
            "- Missing join fields (score/hook/CTA) show as —; they are filled "
            "at register/upsert time from the run folder, never back-invented.",
            ""]
    return "\n".join(out)


def cmd_dashboard(args):
    rows = load_rows(args.file)
    if not rows:
        raise SystemExit(f"no rows in {args.file} — run migrate first")
    end = (datetime.fromisoformat(args.week_end).date() if args.week_end
           else datetime.now(IST).date())
    md = dashboard(rows, end)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"dashboard written: {args.out} ({len(md)} chars)")
    else:
        print(md)
    return 0


def cmd_validate(args):
    rows = load_rows(args.file)
    problems, seen = [], set()
    for r in rows:
        key = (r.get("url"), r.get("checkpoint"))
        if key in seen:
            problems.append(f"duplicate (url,checkpoint): {key}")
        seen.add(key)
        if r.get("checkpoint") not in list(CHECKPOINTS) + ["pending"]:
            problems.append(f"bad checkpoint {r.get('checkpoint')}: {r.get('url')}")
        if r.get("metrics") and not r.get("checked_at"):
            problems.append(f"metrics without checked_at: {r.get('url')}")
        if r.get("metrics") and derive(r) != r.get("derived"):
            problems.append(f"stale derived rates: {r.get('url')} {r.get('checkpoint')}")
        if not r.get("published_at"):
            problems.append(f"missing published_at: {r.get('url')}")
    print(f"validate: {len(rows)} rows, {len({r['url'] for r in rows})} posts, "
          f"{len(problems)} problems")
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


# -------------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("migrate", help="v1 logs -> v2 (originals untouched)")
    p.add_argument("--reels", default=str(DEFAULT_DIR / "hidden_files/reels_performance_log.jsonl"))
    p.add_argument("--carousel", default=str(DEFAULT_DIR / "hidden_files/carousel_performance_log.jsonl"))
    p.add_argument("--out", default=str(DEFAULT_FILE))
    p.add_argument("--runs-dir", default=str(DEFAULT_DIR / "files"))
    p.set_defaults(fn=cmd_migrate)

    for name, help_ in (("upsert", "insert/replace one (url, checkpoint) row"),
                        ("register", "register a published post (pending row)")):
        p = sub.add_parser(name, help=help_)
        p.add_argument("--file", default=str(DEFAULT_FILE))
        p.add_argument("--url", required=True)
        p.add_argument("--checkpoint", choices=list(CHECKPOINTS) + ["pending"],
                       default="pending" if name == "register" else None,
                       required=(name == "upsert"))
        p.add_argument("--checked-at", help="ISO ts; default now (IST) if metrics given")
        p.add_argument("--from-runs", nargs="?", const=str(DEFAULT_DIR / "files"),
                       help="join script_score/hook/CTA/voice from run folders")
        p.add_argument("--source")
        for f in META_FIELDS:
            p.add_argument("--" + f.replace("_", "-"),
                           type=float if f in ("script_score", "duration_s",
                                               "strong_motion_pct")
                           else int if f == "slides" else str)
        for f in METRIC_FIELDS:
            p.add_argument("--" + f.replace("_", "-"), type=float)
        p.set_defaults(fn=cmd_upsert)

    p = sub.add_parser("due", help="checkpoints due/overdue now")
    p.add_argument("--file", default=str(DEFAULT_FILE))
    p.add_argument("--now", help="ISO ts; default now (IST)")
    p.set_defaults(fn=cmd_due)

    p = sub.add_parser("dashboard", help="Sunday markdown dashboard")
    p.add_argument("--file", default=str(DEFAULT_FILE))
    p.add_argument("--week-end", help="YYYY-MM-DD (the Sunday); default today IST")
    p.add_argument("--out", help="write markdown here instead of stdout")
    p.set_defaults(fn=cmd_dashboard)

    p = sub.add_parser("validate", help="schema/consistency check")
    p.add_argument("--file", default=str(DEFAULT_FILE))
    p.set_defaults(fn=cmd_validate)

    args = ap.parse_args(argv)
    # metric counts should stay ints when whole
    for f in METRIC_FIELDS:
        v = getattr(args, f, None)
        if isinstance(v, float) and v.is_integer() and f not in ("avg_watch_s", "skip_3s_pct"):
            setattr(args, f, int(v))
    if isinstance(getattr(args, "script_score", None), float) \
            and args.script_score.is_integer():
        args.script_score = int(args.script_score)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
