# proactive-self-improving-agent

语言：
[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md)

一个面向 OpenClaw agent 的、**主动但受约束**的自我改进技能。

## 它做什么
- 记录纠错、偏好、决策、working-state learnings
- 到复盘周期时提醒用户
- 仅在用户确认后执行结构化复盘
- 分层提出 memory / 长期规则 / `SOUL.md` 候选建议

## 安全模型
- 先提醒
- 确认后复盘
- 不自动改 `SOUL.md`
- 不擅自做外部动作

## 包含内容
- `SKILL.md` — 核心工作流
- `references/` — 模板与策略文档
- `scripts/` — 本地辅助脚本
