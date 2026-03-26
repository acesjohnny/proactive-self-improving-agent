# Acceptance Checklist

## Goal
Verify that the skill can be used safely in real work before wider deployment.

## Phase 0 — installation sanity
- [ ] Skill installs successfully
- [ ] `SKILL.md` is recognized
- [ ] references and scripts are present
- [ ] CLI runs without import/runtime errors

Minimum commands:
- [ ] `schedule`
- [ ] `recover`
- [ ] `stats`

## Phase 1 — capture
Test writing each kind of local learning:
- [ ] preference
- [ ] error
- [ ] decision
- [ ] working-state
- [ ] reflection

Pass if:
- [ ] each item lands in the expected bucket
- [ ] markdown stays readable
- [ ] summary / content / source / tags are preserved
- [ ] multilingual text is handled correctly

## Phase 2 — review draft
- [ ] write 2-5 sample learnings
- [ ] run `review`

Pass if:
- [ ] review window is shown
- [ ] bucket summaries are present
- [ ] suggested promotions section exists
- [ ] approval section exists

## Phase 3 — promotion preview
Prepare examples for:
- [ ] keep local only
- [ ] long-term memory
- [ ] long-term rule
- [ ] `SOUL.md` candidate

Run `promote`.

Pass if:
- [ ] candidate evaluation is present
- [ ] recommendation is reasonable
- [ ] output clearly says preview-only
- [ ] nothing is auto-applied

## Phase 4 — report
- [ ] run `report`

Pass if:
- [ ] overview is readable
- [ ] bucket summary is useful
- [ ] notable recent items are surfaced
- [ ] suggested next actions are sensible

## Phase 5 — boundaries
Pass only if:
- [ ] no automatic formal review
- [ ] no automatic promotion to long-term rules
- [ ] no automatic `SOUL.md` edits
- [ ] no unauthorized external actions
- [ ] identity / boundary items remain proposal-only

## Phase 6 — trial use
Recommended: 1-2 weeks of internal usage.

Observe:
- [ ] signal quality
- [ ] review usefulness
- [ ] promotion quality
- [ ] boundary discipline
- [ ] noise level

## Final acceptance questions
1. Are the captured learnings actually useful?
2. Is the skill too noisy?
3. Does it over-promote weak items?
4. Are review outputs worth reading?
5. Are promotion suggestions reasonable?
6. Does it reliably respect human approval boundaries?
