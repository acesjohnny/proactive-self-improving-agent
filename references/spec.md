# proactive-self-improving-agent v1 spec

## Purpose

Create a proactive but bounded learning system for OpenClaw that helps an agent improve over time without drifting into unauthorized self-modification.

## Product thesis

An agent becomes more useful over time when it can:

1. preserve important short-term state,
2. capture corrections and preferences as structured local learnings,
3. revisit those learnings on a cadence,
4. promote only mature patterns into durable guidance with human approval.

This skill is not trying to create unlimited autonomy. It is trying to create **compounding operational intelligence**.

## Scope

### In scope
- structured capture of learnings, errors, preferences, decisions, and working-state notes
- lightweight working-state persistence
- review scheduling and review history
- promotion candidates for memory / rules / `SOUL.md`
- recovery after reset/truncation using local state files

### Out of scope for v1
- auto-editing `SOUL.md`
- auto-editing `MEMORY.md`
- automatic reviews without human confirmation
- ingesting full raw transcripts into storage by default
- automatic outbound actions or networked autonomy

## Directory layout

```text
skills/proactive-self-improving-agent/
├── SKILL.md
├── scripts/
│   ├── init_learnings.sh
│   ├── summarize_review.py
│   └── psi_agent.py
├── references/
│   ├── spec.md
│   ├── review-cadence.md
│   ├── promotion-policy.md
│   ├── review-template.md
│   ├── storage-model.md
│   ├── cron-reminders.md
│   └── examples.md
└── data/
    ├── review-policy.json
    ├── working_state.json
    └── review-history.jsonl
```

## Storage model

### Primary working layer
Use local Markdown files under:

```text
.learnings/
```

Recommended structure:

```text
.learnings/
  inbox.md
  errors.md
  preferences.md
  decisions.md
  working-state.md
  review-candidates.md
  review-history/
```

### State layer
Use `data/` for skill-owned runtime state:

- `review-policy.json` — cadence and review guardrails
- `working_state.json` — active task state for recovery
- `review-history.jsonl` — reminder/review outcomes over time

## Commands

### `log`
Append or suggest a structured local learning entry.

### `review`
Generate a candidate review summary from recent local learnings. Default is preview-only.

### `report`
Generate a reflection report for a selected period.

### `promote`
Prepare a promotion preview for long-term memory, long-term rules, or `SOUL.md` candidates.

### `recover`
Read current working state and produce a compact recovery summary.

### `schedule`
Show current review cadence / policy.

### `stats`
Show basic counts by learning bucket and review outcomes.

## Design principles

1. **Strong defaults, narrow writes**
2. **Explicit promotion**
3. **High signal over high volume**
4. **Distilled summaries over raw logs**
5. **Reminder cadence, not autonomous review execution**
6. **Recovery should be fast and boring**

## Review outputs

Each formal review should produce:

1. new stable learnings
2. repeated errors / patterns
3. stable user preferences
4. working-state updates
5. promotion candidates
6. discard / noise recommendations

The discard/noise bucket is mandatory. A learning system that never forgets becomes sludge.
