# proactive-self-improving-agent

言語:
[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Français](README.fr.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Italiano](README.it.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md)

OpenClaw エージェント向けの、**積極的だがガード付き**の自己改善スキルです。

## 機能
- 修正、好み、判断、working-state learnings を記録する
- レビュー時期にユーザーへ通知する
- ユーザー確認後のみ構造化レビューを実行する
- memory / 長期ルール / `SOUL.md` 候補を段階的に提案する

## 安全モデル
- まず通知
- 確認後にレビュー
- `SOUL.md` を自動変更しない
- 無断で外部操作しない
