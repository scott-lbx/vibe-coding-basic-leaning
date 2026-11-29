---
slug: git-undo
type: problem
title: 改壞了想回到之前（自己改的、AI 改的）
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, V4, G28, A2, L4]
priority: P1
related: [git-commit, git-branch, git-publish]
---

# 改壞了想回到之前（自己改的、AI 改的）

## 你會看到

<div class="shot-todo"><b>①</b>Discard Changes 確認框｜框「無法復原」</div>

<div class="shot-todo"><b>②</b>Graph 右鍵｜框 Revert</div>

<div class="shot-todo"><b>③</b>Claude Code /rewind 選單｜框還原範圍</div>

程式跑不動了，或 AI 改了一堆檔，你想回到改之前的樣子。先問自己一題：**改壞的東西 commit（存成一個版本）了沒？**

## 原因

改動已經寫進檔案裡。有 commit 過的版本都救得回來；從來沒 commit 過的內容，Git 沒有存，回不去。

## 解法

1. **還沒 commit**：在 Source Control 的 Changes 清單，滑鼠移到檔名上，按出現的 **Discard Changes** 圖示；會跳確認框，按下去改動就消失、救不回，看清楚檔名再按。
2. **已經 commit**：在 Source Control Graph（歷史圖）對那個壞掉的 commit 按右鍵找 **Revert**（選單名稱未驗證），或在終端機先用 `git log --oneline` 找它的代號（一串 7 碼英數字），再打下面的 `git revert`；Git 會多加一筆「反向」commit 把它抵銷，舊歷史不會被刪，已經 push 過也安全。
3. 再打一次 `git log --oneline`，最上面一行出現 `Revert "…"` 就表示成功，再按 **Sync Changes** 送上 GitHub。
4. 想把 commit 整個刪掉、或上面兩招都不對：不要自己動歷史，找人或請 AI 協助，並把 `git log --oneline` 的輸出貼給對方看。

```powershell
git log --oneline
git revert --no-edit <代號>
```

實測輸出（revert 最後一個 commit）：

```text
$ git revert --no-edit HEAD
[main 76ee3ed] Revert "壞掉的改動"

$ git log --oneline -3
76ee3ed Revert "壞掉的改動"
62583bc 壞掉的改動
63da4a2 merge: 採用 b2 的 site.gh
```

**AI 工具的 checkpoint、/rewind 不是 Git**：它們只在那個對話裡有效，用終端機指令改的檔不會還原，大約 30 天後會被清掉 [A2]。真正能回去的只有 commit。

## 預防

叫 AI 動手之前先 commit 一次，或開一條 [branch](git-branch.md) 讓它在支線上改。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [V4] VS Code：Source Control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [G28] Happy Git and GitHub for the useR — <https://happygitwithr.com/>（課程）
- [A2] Claude Code：Checkpointing — <https://code.claude.com/docs/en/checkpointing>（官方）
- [L4] 1117 AI 協作實戰教學大綱 — 本機草稿
