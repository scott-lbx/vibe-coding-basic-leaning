---
slug: ai-auto-acted
type: problem
title: 它沒問就動手，或每一步都要我按允許
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A1, A2, A4, A6, A7, A16]
priority: P1
related: [ai-permissions, git-undo, ai-rules-ignored]
---

# 它沒問就動手，或每一步都要我按允許

## 你會看到

<div class="shot-todo"><b>①</b>模式列｜顯示 auto｜框 <code>auto mode on</code></div>

<div class="shot-todo"><b>②</b>核准提示｜AI 要刪檔或跑指令｜框「以後都允許」（<b>Yes, and don't ask again</b>）與刪檔路徑</div>

兩種相反的情況：AI 沒問你就改檔、跑指令；或每個動作都跳出 **Do you want to proceed?** 要你按 **Yes** [A7]。

## 原因

Claude Code v2.1.283 起預設就是 auto，由審查模型（代你把關的 AI）先看過動作，所以多數時候不問你 [A1]。每一步都要按允許，多半是在用 Copilot、Codex，或自己切到了 default（輸入框下方顯示 `manual mode on`）[A1][A16]。

## 解法

1. 先看輸入框下方那一行字，確認現在是哪個模式（對照 [權限模式](ai-permissions.md)）。
2. 想每一步自己核准：按 Shift+Tab 切到 `manual mode on`，或用下面的指令從 Manual 開始 [A1]。
3. 嫌每一步都問：常用又安全的指令，在提示裡選 **Yes, and don't ask again**；不要為了省事開 bypassPermissions [A7][A6]。
4. AI 要刪檔時，先看清提示裡的路徑，不確定就選 **No**，請它先說明為什麼要刪；刪家目錄、工作目錄這類關鍵路徑一定會問你 [A4]。

```powershell
claude --permission-mode default
```

## 預防

讓 AI 做大改動前先 commit：`/rewind` 救不回 Bash 指令改的檔，也不能取代 Git [A2]，改壞了照 [改壞了想回到之前](../git/git-undo.md) 退回。

## 來源

- [A1] Claude Code Docs：Permission modes — <https://code.claude.com/docs/en/permission-modes>（官方）
- [A2] Claude Code Docs：Checkpointing — <https://code.claude.com/docs/en/checkpointing>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A6] Claude Code Docs：Security — <https://code.claude.com/docs/en/security>（官方）
- [A7] Claude Code Docs：Configure permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [A16] VS Code：Agent approvals — <https://code.visualstudio.com/docs/agents/run/approvals>（官方）
