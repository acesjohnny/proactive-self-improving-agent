# proactive-self-improving-agent

語言：
[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md)

一個面向 OpenClaw agent 的、**主動但受約束**的自我改進技能。

## 它做什麼
- 記錄糾錯、偏好、決策、working-state learnings
- 到複盤週期時提醒使用者
- 僅在使用者確認後執行結構化複盤
- 分層提出 memory / 長期規則 / `SOUL.md` 候選建議

## 安全模型
- 先提醒
- 確認後複盤
- 不自動改 `SOUL.md`
- 不擅自做外部動作
