# proactive-self-improving-agent

Languages / 语言：
[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md)

A guarded self-improvement skill for OpenClaw agents.

## What it does
- capture corrections, preferences, decisions, and working-state learnings
- remind the user when review is due
- run structured reviews only after confirmation
- propose layered promotion into memory, rules, and `SOUL.md` candidates

## Safety model
- reminder first
- confirmation before review
- no automatic `SOUL.md` edits
- no unauthorized external actions

## Output language
The skill should answer in the user's language by default, unless the user explicitly requests another language.

## Included files
- `SKILL.md` — core behavior
- `references/` — templates and policy docs
- `scripts/` — local helper scripts

## MVP CLI
Current MVP commands:
- `log` — append a structured learning entry
- `review` — generate a lightweight review draft
- `promote` — generate a preview-only promotion suggestion
- `report` — generate a human-readable reflection report
- `stats` — show bucket counts and last timestamps
- `schedule` — show review policy
- `recover` — show current working-state scaffold

## Intended workflow
1. record learnings locally
2. remind at review time
3. review after explicit confirmation
4. suggest promotions
5. wait for approval before high-level changes
