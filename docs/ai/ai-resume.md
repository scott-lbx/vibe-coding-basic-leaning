---
slug: ai-resume
type: problem
title: 想接著昨天的對話
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A9, A10]
priority: P2
related: [ai-rules-ignored, ai-usage]
---

# 想接著昨天的對話

## 你會看到

<div class="shot-todo"><b>①</b>claude --resume 清單｜剛輸入指令｜框對話</div>

隔天輸入 `claude`，開出來的是空白的新對話，昨天講過的事它都不記得。

## 原因

每次輸入 `claude` 都會開一個新對話，但舊對話其實都存在你的電腦裡，可以接回去 [A9]。

## 解法

1. 先在終端機用 `cd`（切換資料夾的指令）到昨天那個專案資料夾（VS Code 就開同一個資料夾）。
2. 輸入 `claude --continue`，接回這個資料夾最近一次的對話 [A9]。
3. 要挑別的對話，輸入 `claude --resume`，從清單選一個；已經在對話裡的話，輸入 `/resume` 也會開出清單 [A9][A10]。
4. 下一件工作跟昨天不相干，就直接開新對話，不必硬接 [A10]。

```powershell
claude --continue
claude --resume
```

## 預防

收工前請 AI 把進度寫進專案裡的一個檔（例如 `docs/log.md`），隔天開新對話先叫它讀。

## 來源

- [A9] Claude Code Docs：Sessions — <https://code.claude.com/docs/en/sessions>（官方）
- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
