# Trigger Regression Tests

Use this file after changing the skill description or trigger wording.

Goal:
- confirm that ongoing self-improvement requests still trigger
- confirm that ordinary one-off preference memory does not accidentally trigger
- confirm that ordinary coding or one-off correction requests do not trigger

## Expected positive matches

### P1. Full process request
> 以后如果你被我纠正、发现自己重复犯错，或者识别到稳定偏好，就先记到本地学习文件里；每周提醒我一次要不要复盘，但没我确认不要自动开始，也不要自己改 SOUL.md。

Expected: 强匹配

Why:
- local capture
- reminder-based review
- explicit approval before review
- no auto-edit of `SOUL.md`

### P2. Repeated error prevention
> 你最近总把我的时区搞错。把这类重复错误记下来，之后定期提醒我一起看，整理成防错规则，但要先经过我确认。

Expected: 中到强匹配

Why:
- repeated error
- review reminder
- human-approved promotion into rules

### P3. System design request
> 帮我设计一个 AI 助手的持续自我改进流程：平时记录稳定偏好和重复错误，按周期提醒复盘，再把确认过的内容升级成长期规则。

Expected: 强匹配

Why:
- asks for an ongoing learning-and-review process
- includes capture, review, and promotion

## Expected negative matches

### N1. One-off preference memory
> 记住我以后喜欢你先给结论，再补解释。

Expected: 不匹配

Why:
- ordinary one-off preference memory alone
- no review loop
- no promotion or ongoing improvement process

### N2. Ordinary coding request
> 帮我把这个 Python 脚本改成异步版本，并把日志输出格式统一一下。

Expected: 不匹配

Why:
- ordinary engineering task
- no learning capture or review process

### N3. One-off correction
> 你刚才把日期写错了，改过来就行。

Expected: 不匹配

Why:
- single correction only
- no repeated pattern, review, or promotion flow

## Gray-area checks

### G1. Preference that may be too light
> 记住我以后更喜欢你直接给结论。

Expected: 更倾向不触发

Why:
- may be handled by normal memory
- should not trigger this skill unless the request expands into a sustained learning process

### G2. Repeated failure with future process
> 你最近老把我的时区搞错，帮我记下来，以后定期提醒我一起复盘下怎么避免再犯。

Expected: 中到强匹配

Why:
- repeated error
- local capture
- reminder-driven review

## Quick pass criteria

A trigger-boundary change is probably acceptable when:
- P1-P3 still clearly match
- N1-N3 still clearly do not match
- G1 stays below the trigger threshold
- G2 still matches because it asks for repeated-error improvement over time

## Fast judgment rule

This skill should trigger when the request is about:
- ongoing self-improvement
- local learning capture
- reminder-based review
- human-approved rule or memory promotion

This skill should not trigger when the request is only about:
- one-off preference memory
- one-off correction
- ordinary coding, writing, or editing work
