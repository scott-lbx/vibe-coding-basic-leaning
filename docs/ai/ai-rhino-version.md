---
slug: ai-rhino-version
type: problem
title: AI 不知道我用哪版 Rhino
area: ai
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH1]
priority: P1
related: [ai-rules, gh-runtime, gh-script-errors]
---

# AI 不知道我用哪版 Rhino

## 你會看到

<div class="shot-todo"><b>①</b>Rhino 關於視窗｜剛開啟｜框版本號</div>

AI 給的寫法在你的 Rhino 跑不動，或把 Rhino 8、Rhino 9、不同 Grasshopper 版本的做法混在一起。

## 原因

AI 不會自己知道你用哪一版 Rhino、哪一版 Grasshopper、Script 元件用哪種語言，只能猜；Rhino 9 和 8 本來就有不少差異 [RH1]。AI 也可能編出不存在的 API（程式提供的功能名稱）。

## 解法

1. 在 Rhino 點 **Help** > **About Rhinoceros**，跳出關於視窗（選單位置未驗證），抄下版本號（截圖 ①）。
2. 在規則檔（[AGENTS.md](ai-rules.md)）第一段寫上 Rhino 版本、GH1、Script 元件用的語言（範例如下）。
3. 照 AI 的寫法跑出錯誤時，把錯誤原文和 Rhino 版本一起貼回給它。
4. 錯誤原文怎麼複製，見 [元件變紅：錯誤在哪看、怎麼複製給 AI](../gh/gh-script-errors.md)。

```markdown
## 環境
- Rhino 9（版本號照關於視窗抄）、Grasshopper 1（GH1）
- Script 元件用 Python 3
- 回答一律用繁體中文
```

## 預防

升級 Rhino 後，順手改規則檔第一段的版本號。

## 來源

- [RH1] Rhino Developer Docs：What's new in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
