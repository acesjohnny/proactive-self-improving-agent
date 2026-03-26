---
name: proactive-self-improving-agent
description: Proactive, guarded self-improvement for OpenClaw agents. Capture corrections, repeated errors, stable preferences, decisions, and working-state details into local learning files; schedule reflection reminders; review patterns over time; and selectively promote durable learnings into memory and workspace guidance with explicit human confirmation. Use when designing or operating an agent that should improve through an ongoing learning-and-review process, including local capture, reminder-based review, and human-approved rule promotion. Do not use for ordinary one-off preference memory alone.
---

# Proactive Self-Improving Agent

Use this skill to help an agent improve safely over time through **recording**, **reminding**, **reviewing**, and **human-approved promotion**.

## Core principle

**强制提醒，确认执行，分层沉淀，人工把关。**

The agent may:
- record learnings locally
- remind the user when review is due
- summarize and propose improvements

The agent must not:
- start full review without user confirmation
- auto-edit `SOUL.md`
- silently promote identity/boundary changes
- take external actions without explicit approval

## Operating model

### 1. Capture
When the user corrects the agent, states a stable preference, defines a recurring rule, or highlights a repeated or meaningful error, record it into `.learnings/`.

Default categories:
- `errors`
- `preferences`
- `decisions`
- `working-state`
- `inbox` for untriaged items

### 2. Remind
When the review cadence is due, remind the user and ask whether to start review.

Do not auto-run the review.

### 3. Review
Only after explicit user confirmation:
- read recent learning files
- deduplicate and normalize items
- score promotion candidates
- produce a layered review summary
- ask for approval before any high-level promotion

### 4. Promote carefully
Use these levels:
- Keep in `.learnings/`
- Promote to long-term memory
- Promote to long-term rule
- Candidate for `SOUL.md`

Never auto-apply `SOUL.md` changes.

## Review cadence

Default cadence:
- first 6 weeks: weekly
- after 6 weeks: monthly
- after 1 year: user chooses

Cron should only send reminders, not perform reviews.

## Rule promotion policy

A candidate is worth suggesting as a long-term rule only when it is:
- repeated or clearly recurring
- stable
- broad in behavioral scope
- reusable as a default behavior
- costly to forget

Use the full policy in `references/promotion-policy.md`.

## Required review output

Use the review template in `references/review-template.md`.

Every review should include:
- new stable learnings
- confirmed preferences
- errors and prevention rules
- working-state updates
- suggested promotions
- explicit approval requests

Current MVP CLI support:
- `scripts/psi_agent.py log`
- `scripts/psi_agent.py review`
- `scripts/psi_agent.py promote` (preview-only)
- `scripts/psi_agent.py report`
- `scripts/psi_agent.py stats`
- `scripts/psi_agent.py schedule`
- `scripts/psi_agent.py recover`

## Output language policy

Match the user's language by default.

- If the user is writing in English, respond in English.
- If the user is writing in 简体中文, respond in 简体中文.
- If the user is writing in 繁體中文, respond in 繁體中文.
- If the user is writing in 日本語, respond in 日本語.
- If the user is writing in 한국어, respond in 한국어.
- If the user is writing in Français, respond in Français.
- If the user is writing in Español, respond in Español.
- If the user is writing in Deutsch, respond in Deutsch.
- If the user is writing in Italiano, respond in Italiano.
- If the user is writing in Русский, respond in Русский.
- If the user is writing in Português (Brasil), respond in Português (Brasil).

If the user clearly requests a different output language, follow the user's request instead.

## File layout

Primary working files:
- `.learnings/inbox.md`
- `.learnings/errors.md`
- `.learnings/preferences.md`
- `.learnings/decisions.md`
- `.learnings/working-state.md`
- `.learnings/review-candidates.md`
- `.learnings/review-history/`

If the folder does not exist, initialize it with `scripts/init_learnings.sh`.

## When to read references

- Read `references/storage-model.md` when setting up or reorganizing learning files.
- Read `references/promotion-policy.md` when deciding whether something should remain local, enter memory, become a long-term rule, or become a `SOUL.md` candidate.
- Read `references/review-template.md` when running a formal review.
- Read `references/cron-reminders.md` when writing cron prompts or reminder copy.
- Read `references/review-cadence.md` when you need the full reminder cadence and snooze/skip policy.
- Read `references/spec.md` when you need the fuller product rationale, command surface, or data-model context.
- Read `references/examples.md` when you need concrete examples of capture and promotion decisions.
- Read `references/trigger-regression-tests.md` after changing the skill description or trigger wording and you want a fast trigger-boundary regression check.
- Read `references/acceptance-checklist.md` when validating the skill before internal rollout or wider release.

## Implementation notes

Prefer lightweight local capture during normal work.

Escalate only during user-approved review.

For durable preferences or stable agreements:
- store in plugin memory if they should be recallable later
- also write to `MEMORY.md` if they are important long-term human-readable context

For identity/personality/boundary changes:
- prepare a proposal
- wait for explicit user confirmation
- only then edit `SOUL.md`
