# Review cadence and reminder policy

## Principle

Use scheduled reminders to create a learning rhythm, but require human confirmation before starting the review itself.

**Rule:** force the reminder, not the review.

## Default phases

### Phase 1 — calibration
- Duration: first 6 weeks from activation
- Default schedule: weekly
- Goal: build high-quality learnings, discover recurring patterns, avoid noise

### Phase 2 — stabilization
- Duration: week 7 through month 12
- Default schedule: monthly
- Goal: deduplicate, consolidate, and start producing mature promotion candidates

### Phase 3 — mature mode
- Duration: after month 12
- Default schedule: user chooses; quarterly is a reasonable default suggestion
- Goal: maintain sharpness without wasting attention

## User override modes
- weekly
- biweekly
- monthly
- quarterly
- major-events-only
- manual
- off

Mark `off` as discouraged in user-facing copy.

## Cron behavior

Cron should only do one thing: raise a review prompt.

It must not:
- run a full review automatically
- modify memory files automatically
- modify `SOUL.md`
- message external channels without the normal approval boundary

## Reminder interaction model

Suggested reminder copy:

> It’s time for your reflection cycle. Want me to start a review of recent learnings, errors, preferences, and promotion candidates?

Suggested options:
- Start review
- Remind me later
- Skip this cycle
- Change frequency

## Snooze / skip handling

Store outcomes in `data/review-history.jsonl`.

Example:

```json
{
  "timestamp": "2026-04-02T10:00:00+08:00",
  "scheduled_for": "2026-04-02T10:00:00+08:00",
  "action": "snoozed",
  "next_attempt_at": "2026-04-03T10:00:00+08:00",
  "phase": "calibration"
}
```

## Review start conditions

A review may start only when one of these is true:

1. the human explicitly confirms in chat,
2. the human has enabled a future opt-in mode that allows unattended local review generation.

v1 should support only condition 1.

## `SOUL.md` review checkpoint

Do not even consider `SOUL.md` candidates until the system has at least 6 weeks of history.

Even after that, a candidate should require:
- explicit human review,
- high confidence,
- recurrence across multiple review cycles,
- a genuine behavioral-principle fit.
