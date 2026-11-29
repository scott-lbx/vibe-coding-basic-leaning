---
slug: ai-verify
type: problem
title: AI 說測過了，GH 跑出來不對
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A4]
priority: P2
related: [gh-script-errors, gh-unchanged, ai-rhino-version]
---

# AI 說測過了，GH 跑出來不對

## 你會看到

<div class="shot-todo"><b>①</b>AI 回覆「已通過」卻沒附輸出｜對話畫面｜標「缺證據」</div>

AI 回你「都測過了」「已通過」，可是在 GH 裡，Script 元件跑出來的結果不對或變紅。

## 原因

AI 只是「說」它測過，沒附證據；只說「全部通過」幾乎什麼都沒證明 [A4]。它通常也不能在 GH 裡實際跑你的定義（未驗證）。

## 解法

1. 請 AI 動手前，先講好一個預期值，例如點的數量、曲線長度，或一張正確結果的截圖 [A4]。
2. 請它附上證據：跑了什麼指令、輸出是什麼；沒有證據就不算通過 [A4]。
3. 自己在 GH 用 Panel 接上輸出，核對預期值。
4. 對不上就把 Script 元件的錯誤原文和實際數值貼回給 AI，見 [元件變紅](../gh/gh-script-errors.md)。

## 預防

在規則檔寫一行「說通過時，要附上跑了什麼和輸出」，見 [規則檔](ai-rules.md)。

## 來源

- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
