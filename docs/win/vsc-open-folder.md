---
slug: vsc-open-folder
type: problem
title: 開錯資料夾：not a git repository、AI 找不到檔
area: win
rhino: []
errors:
  - "fatal: not a git repository (or any of the parent directories): .git"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V9, L1, A25]
priority: P1
related: [git-what, vsc-trust, proj-layout, proj-path]
---

# 開錯資料夾：not a git repository、AI 找不到檔

## 你會看到

<div class="shot-todo"><b>①</b>File 選單｜開啟中｜框 Open Folder</div>

<div class="shot-todo"><b>②</b>Explorer｜只開檔 vs 開資料夾｜①② 標差別</div>

在終端機打 Git 指令時：

```text
fatal: not a git repository (or any of the parent directories): .git
```

其他跡象：VS Code 的 Source Control 出現 **Initialize Repository** 與 **Publish to GitHub** 按鈕，而不是檔案清單；AI 說找不到你的檔案，或改到別的地方去。

## 原因

VS Code 以「資料夾」當專案單位，終端機、Git、AI 都以開著的那個資料夾為準；只開了單一檔案，或開到上一層、下一層，它們就看不到整個專案。Claude Code 也一樣，是以你啟動它時所在的資料夾為工作範圍。

## 解法

1. 在 VS Code 點 **File > Open Folder**，選專案最外層的資料夾（有隱藏 `.git` 資料夾的那一層），不要選檔案。
2. 開好後，Source Control 列出檔案變更、不再出現 **Initialize Repository**，就是開對了；開錯位置時不要按 **Initialize Repository**。
3. 在終端機先 `cd` 進專案資料夾，再打 `git status`，不再出現 `not a git repository` 就對了。
4. Claude Code 也要先 `cd` 到專案資料夾再打 `claude`；真的需要別的資料夾，再用 `/add-dir` 加進來。

```powershell
cd C:\gh-projects\my-project
git status
claude
```

## 預防

每次都用 **File > Open Folder** 開整個專案資料夾，不要直接雙擊單一檔案開。

## 來源

- [V9] VS Code：Python tutorial — <https://code.visualstudio.com/docs/python/python-tutorial>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [A25] Claude Code cheatsheet — <https://support.claude.com/en/articles/14553413-claude-code-cheatsheet>（官方）
