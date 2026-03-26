#!/usr/bin/env python3
"""Conservative MVP CLI for proactive-self-improving-agent.

This MVP supports:
- initializing / using a local `.learnings/` workspace
- logging structured entries into markdown buckets
- generating a lightweight review draft from recent learnings
- previewing promotion candidates without applying them
- generating a human-readable report summary
- showing current review policy, working-state scaffold, and bucket stats
"""

from __future__ import annotations

import argparse
import json
from collections import OrderedDict
from datetime import datetime
from pathlib import Path
from typing import Iterable

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
DEFAULT_ROOT = Path(".").resolve()

LEARNING_FILES = OrderedDict(
    {
        "inbox": "inbox.md",
        "errors": "errors.md",
        "preferences": "preferences.md",
        "decisions": "decisions.md",
        "working-state": "working-state.md",
        "review-candidates": "review-candidates.md",
    }
)

TYPE_TO_BUCKET = {
    "learning": "inbox",
    "error": "errors",
    "preference": "preferences",
    "decision": "decisions",
    "working-state": "working-state",
    "reflection": "review-candidates",
}

SOUL_KEYWORDS = {
    "soul",
    "identity",
    "persona",
    "boundary",
    "boundaries",
    "principle",
    "principles",
    "external action",
    "autonomy",
    "style",
}
RULE_KEYWORDS = {
    "always",
    "never",
    "must",
    "should",
    "default",
    "rule",
    "policy",
    "remind first",
    "wait for confirmation",
}
MEMORY_KEYWORDS = {
    "prefer",
    "preference",
    "decision",
    "agreement",
    "memory",
    "recall",
    "important",
    "long-term",
}


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def ensure_learnings(root: Path) -> Path:
    learn = root / ".learnings"
    (learn / "review-history").mkdir(parents=True, exist_ok=True)
    for filename in LEARNING_FILES.values():
        (learn / filename).touch(exist_ok=True)
    return learn


def append_markdown(path: Path, lines: Iterable[str]) -> None:
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    prefix = "\n" if existing and not existing.endswith("\n") else ""
    block = "\n".join(lines).rstrip() + "\n"
    path.write_text(existing + prefix + block, encoding="utf-8")


def normalize_type(value: str) -> str:
    value = value.strip().lower()
    aliases = {
        "pref": "preference",
        "prefs": "preference",
        "err": "error",
        "state": "working-state",
        "working_state": "working-state",
        "workingstate": "working-state",
    }
    return aliases.get(value, value)


def bucket_for(entry_type: str, bucket: str | None) -> str:
    if bucket:
        if bucket not in LEARNING_FILES:
            raise SystemExit(f"Unknown bucket: {bucket}. Valid buckets: {', '.join(LEARNING_FILES)}")
        return bucket
    return TYPE_TO_BUCKET.get(entry_type, "inbox")


def markdown_entry(args: argparse.Namespace) -> list[str]:
    lines = [f"## {now_iso()}", f"- type: {args.type}"]
    if args.summary:
        lines.append(f"- summary: {args.summary}")
    if args.tags:
        lines.append(f"- tags: {', '.join(args.tags)}")
    if args.source:
        lines.append(f"- source: {args.source}")
    if args.content:
        lines.append("- content:")
        for line in args.content.strip().splitlines():
            lines.append(f"  - {line}")
    return lines


def read_bucket(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8").strip()


def parse_sections(text: str) -> list[dict[str, object]]:
    sections = [s.strip() for s in text.split("## ") if s.strip()]
    parsed: list[dict[str, object]] = []
    for section in sections:
        lines = [ln.rstrip() for ln in section.splitlines() if ln.strip()]
        if not lines:
            continue
        entry = {"timestamp": lines[0].strip(), "fields": {}}
        i = 1
        while i < len(lines):
            line = lines[i].strip()
            if line.startswith("- ") and ":" in line:
                key, value = line[2:].split(":", 1)
                key = key.strip()
                value = value.strip()
                if value:
                    entry["fields"][key] = value
                    i += 1
                    continue
                if key == "content":
                    content_lines = []
                    i += 1
                    while i < len(lines) and lines[i].lstrip().startswith("- "):
                        content_lines.append(lines[i].split("- ", 1)[1].strip())
                        i += 1
                    entry["fields"][key] = "\n".join(content_lines)
                    continue
            i += 1
        parsed.append(entry)
    return parsed


def summarize_bucket(name: str, text: str) -> list[str]:
    entries = parse_sections(text)
    if not entries:
        return [f"## {name}", "(empty)", ""]

    recent = entries[-3:]
    lines = [f"## {name}"]
    for entry in recent:
        fields = entry["fields"]
        lines.append(f"- entry: {entry['timestamp']}")
        if fields.get("type"):
            lines.append(f"  - type: {fields['type']}")
        if fields.get("summary"):
            lines.append(f"  - summary: {fields['summary']}")
        if fields.get("source"):
            lines.append(f"  - source: {fields['source']}")
    lines.append("")
    return lines


def classify_level(item_type: str, text: str) -> tuple[str, dict[str, str], str]:
    lowered = text.lower()
    scores = {
        "repetition": "medium" if any(k in lowered for k in ["again", "recurring", "repeat", "long-term", "以后"]) else "low",
        "stability": "high" if any(k in lowered for k in ["always", "never", "default", "固定", "长期"]) else "medium",
        "behavioral_scope": "high" if any(k in lowered for k in RULE_KEYWORDS) else "medium",
        "reuse_value": "high" if any(k in lowered for k in MEMORY_KEYWORDS | RULE_KEYWORDS) else "medium",
        "cost_of_forgetting": "high" if any(k in lowered for k in ["must", "never", "boundary", "重要", "不要", "确认"]) else "medium",
    }

    recommendation = "keep in `.learnings/`"
    why = "Useful locally, but not yet strong enough for promotion."

    if any(k in lowered for k in SOUL_KEYWORDS):
        recommendation = "candidate for `SOUL.md`"
        why = "Touches identity, principles, style, or boundaries and requires explicit human approval."
    elif item_type in {"preference", "decision"} and any(k in lowered for k in RULE_KEYWORDS):
        recommendation = "promote to long-term rule"
        why = "Looks like a reusable default behavior with meaningful forgetting cost."
    elif item_type in {"preference", "decision", "error"} or any(k in lowered for k in MEMORY_KEYWORDS):
        recommendation = "promote to long-term memory"
        why = "Stable and reusable enough to be worth recall later."

    return recommendation, scores, why


def format_candidate(entry: dict[str, object]) -> list[str]:
    fields = entry.get("fields", {})
    item_type = str(fields.get("type", "learning"))
    summary = str(fields.get("summary", "")).strip()
    content = str(fields.get("content", "")).strip()
    text = " ".join(part for part in [summary, content] if part).strip() or "(no content)"
    recommendation, scores, why = classify_level(item_type, text)

    return [
        "## Candidate",
        f"- timestamp: {entry.get('timestamp', '')}",
        f"- type: {item_type}",
        f"- content: {text}",
        "",
        "## Rule Promotion Check",
        f"- repetition: {scores['repetition']}",
        f"- stability: {scores['stability']}",
        f"- behavioral scope: {scores['behavioral_scope']}",
        f"- reuse value: {scores['reuse_value']}",
        f"- cost of forgetting: {scores['cost_of_forgetting']}",
        "",
        "## Recommendation",
        f"- {recommendation}",
        "",
        "## Why",
        f"- {why}",
        "",
    ]


def collect_candidates(learn: Path, source: str, limit: int) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    if source == "review-candidates":
        buckets = ["review-candidates"]
    elif source == "all":
        buckets = list(LEARNING_FILES.keys())
    else:
        buckets = [source]

    for bucket in buckets:
        if bucket not in LEARNING_FILES:
            raise SystemExit(f"Unknown source bucket: {bucket}. Valid: all, {', '.join(LEARNING_FILES)}")
        parsed = parse_sections(read_bucket(learn / LEARNING_FILES[bucket]))
        entries.extend(parsed)

    return entries[-limit:]


def bucket_stats(learn: Path) -> dict[str, dict[str, object]]:
    result: dict[str, dict[str, object]] = {}
    for bucket, filename in LEARNING_FILES.items():
        path = learn / filename
        entries = parse_sections(read_bucket(path))
        last_ts = entries[-1]["timestamp"] if entries else None
        result[bucket] = {
            "entries": len(entries),
            "empty": len(entries) == 0,
            "last_timestamp": last_ts,
            "file": str(path),
        }
    return result


def cmd_schedule(_: argparse.Namespace) -> int:
    policy = json.loads((DATA / "review-policy.json").read_text())
    print(json.dumps(policy, ensure_ascii=False, indent=2))
    return 0


def cmd_recover(_: argparse.Namespace) -> int:
    state = json.loads((DATA / "working_state.json").read_text())
    print(json.dumps({"recovered_at": now_iso(), "working_state": state}, ensure_ascii=False, indent=2))
    return 0


def cmd_log(args: argparse.Namespace) -> int:
    args.type = normalize_type(args.type)
    learn = ensure_learnings(Path(args.root).resolve())
    bucket = bucket_for(args.type, args.bucket)
    target = learn / LEARNING_FILES[bucket]
    append_markdown(target, markdown_entry(args))
    print(json.dumps({"logged_at": now_iso(), "root": str(Path(args.root).resolve()), "bucket": bucket, "file": str(target), "type": args.type, "summary": args.summary or ""}, ensure_ascii=False, indent=2))
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    learn = ensure_learnings(root)
    lines = [
        "# Review Summary",
        "",
        "## Review window",
        f"- period: {args.period}",
        f"- initiated by: {args.initiated_by}",
        f"- user confirmed: {'yes' if args.confirmed else 'no'}",
        "",
        "## New stable learnings",
        "- Review this draft and promote only stable, reusable items.",
        "",
    ]

    for bucket, filename in LEARNING_FILES.items():
        lines.extend(summarize_bucket(bucket, read_bucket(learn / filename)))

    lines.extend([
        "## Suggested promotions",
        "- long-term memory:",
        "- long-term rule:",
        "- `SOUL.md` candidates:",
        "",
        "## Needs approval",
        "- [ ] promote selected items to memory",
        "- [ ] elevate selected items to long-term rules",
        "- [ ] prepare / apply `SOUL.md` proposal",
        "",
    ])

    output = "\n".join(lines)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output, encoding="utf-8")
        print(str(output_path))
    else:
        print(output)
    return 0


def cmd_promote(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    learn = ensure_learnings(root)
    candidates = collect_candidates(learn, args.source, args.limit)

    lines = [
        "# Promotion Preview",
        "",
        f"- generated_at: {now_iso()}",
        f"- source: {args.source}",
        f"- limit: {args.limit}",
        "- apply_mode: preview-only",
        "",
    ]

    if not candidates:
        lines.extend(["No candidates found.", ""])
    else:
        for entry in candidates:
            lines.extend(format_candidate(entry))

    lines.extend([
        "## Approval reminder",
        "- This preview suggests promotion levels only.",
        "- It does not modify memory, rules, or `SOUL.md`.",
        "- Explicit human approval is required before any high-level promotion.",
        "",
    ])

    output = "\n".join(lines)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output, encoding="utf-8")
        print(str(output_path))
    else:
        print(output)
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    learn = ensure_learnings(root)
    stats = bucket_stats(learn)
    nonempty = [name for name, meta in stats.items() if not meta["empty"]]

    lines = [
        "# Reflection Report",
        "",
        f"- generated_at: {now_iso()}",
        f"- period: {args.period}",
        f"- root: {root}",
        "",
        "## Overview",
        f"- non-empty buckets: {', '.join(nonempty) if nonempty else '(none)'}",
        f"- total entries: {sum(meta['entries'] for meta in stats.values())}",
        "",
        "## Bucket summary",
    ]

    for name, meta in stats.items():
        lines.append(f"- {name}: {meta['entries']} entries; last={meta['last_timestamp'] or 'n/a'}")

    lines.extend(["", "## Notable recent items"])
    for bucket, filename in LEARNING_FILES.items():
        entries = parse_sections(read_bucket(learn / filename))[-2:]
        if not entries:
            continue
        lines.append(f"### {bucket}")
        for entry in entries:
            fields = entry['fields']
            summary = fields.get('summary') or fields.get('content') or '(no summary)'
            lines.append(f"- {entry['timestamp']}: {summary}")
        lines.append("")

    lines.extend([
        "## Suggested next actions",
        "- review non-empty buckets for stable, reusable items",
        "- run `promote --source review-candidates` for candidate preview",
        "- request human approval before any high-level promotion",
        "",
    ])

    output = "\n".join(lines)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output, encoding="utf-8")
        print(str(output_path))
    else:
        print(output)
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    learn = ensure_learnings(Path(args.root).resolve())
    stats = bucket_stats(learn)
    payload = {
        "root": str(Path(args.root).resolve()),
        "generated_at": now_iso(),
        "buckets": stats,
        "total_entries": sum(meta["entries"] for meta in stats.values()),
        "non_empty_buckets": [name for name, meta in stats.items() if not meta["empty"]],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="proactive-self-improving-agent scaffold")
    sub = parser.add_subparsers(dest="command", required=True)

    p_schedule = sub.add_parser("schedule", help="Show current review policy")
    p_schedule.set_defaults(func=cmd_schedule)

    p_recover = sub.add_parser("recover", help="Show current working-state scaffold")
    p_recover.set_defaults(func=cmd_recover)

    p_log = sub.add_parser("log", help="Append a structured learning entry")
    p_log.add_argument("--root", default=str(DEFAULT_ROOT), help="Workspace root where .learnings lives")
    p_log.add_argument("--type", required=True, help="learning | error | preference | decision | working-state | reflection")
    p_log.add_argument("--bucket", help="Override bucket: inbox | errors | preferences | decisions | working-state | review-candidates")
    p_log.add_argument("--summary", help="Short summary")
    p_log.add_argument("--content", help="Main content / details")
    p_log.add_argument("--source", help="Where this came from")
    p_log.add_argument("--tags", nargs="*", default=[], help="Optional tags")
    p_log.set_defaults(func=cmd_log)

    p_review = sub.add_parser("review", help="Generate a lightweight review draft from .learnings")
    p_review.add_argument("--root", default=str(DEFAULT_ROOT), help="Workspace root where .learnings lives")
    p_review.add_argument("--period", default="recent", help="Human-readable review window label")
    p_review.add_argument("--initiated-by", default="user", help="user | cron-reminder | manual")
    p_review.add_argument("--confirmed", action="store_true", help="Mark whether the user confirmed starting review")
    p_review.add_argument("--output", help="Optional output path for the draft")
    p_review.set_defaults(func=cmd_review)

    p_promote = sub.add_parser("promote", help="Generate a preview-only promotion recommendation")
    p_promote.add_argument("--root", default=str(DEFAULT_ROOT), help="Workspace root where .learnings lives")
    p_promote.add_argument("--source", default="review-candidates", help="review-candidates | inbox | errors | preferences | decisions | working-state | all")
    p_promote.add_argument("--limit", type=int, default=5, help="Max number of recent candidates to inspect")
    p_promote.add_argument("--output", help="Optional output path for the preview")
    p_promote.set_defaults(func=cmd_promote)

    p_report = sub.add_parser("report", help="Generate a human-readable reflection report")
    p_report.add_argument("--root", default=str(DEFAULT_ROOT), help="Workspace root where .learnings lives")
    p_report.add_argument("--period", default="recent", help="Human-readable report window label")
    p_report.add_argument("--output", help="Optional output path for the report")
    p_report.set_defaults(func=cmd_report)

    p_stats = sub.add_parser("stats", help="Show enriched .learnings stats")
    p_stats.add_argument("--root", default=str(DEFAULT_ROOT), help="Workspace root where .learnings lives")
    p_stats.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
