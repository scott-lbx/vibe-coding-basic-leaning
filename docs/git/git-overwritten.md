---
slug: git-overwritten
type: problem
title: pull 說 local changes would be overwritten
area: git
rhino: []
errors:
  - "error: Your local changes to the following files would be overwritten by merge:"
  - "Please commit your changes or stash them before you merge."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-rejected, git-conflict, git-publish]
---

# pull 說 local changes would be overwritten

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜pull 失敗｜框檔名與建議</div>

```text
error: Your local changes to the following files would be overwritten by merge:
	f.txt
Please commit your changes or stash them before you merge.
Aborting
```

第二行是你改過、還沒 commit 的檔名。

## 原因

你手上有還沒 commit 的改動，而 GitHub 上的新版本也改了同一個檔，直接 pull 進來會蓋掉你的改動，所以 Git 停下來（`Aborting`），什麼都沒動。

## 解法

1. **改動要留**：在 Source Control 寫好訊息按 **Commit**（或打下面第一組指令），再 pull 一次。
2. **還沒想好要不要留**：用 `git stash`（先把改動收到一旁）收起來，pull 完再 `git stash pop` 拿回來。
3. 看到 `Already up to date.` 或 `Fast-forward` 就是 pull 成功；`git stash pop` 之後 `git status` 會再列出你的改動。
4. pull 之後出現 `CONFLICT`，照 [文字檔衝突](git-conflict.md) 處理。

```powershell
# 改動要留：先 commit
git add f.txt
git commit -m "說明改了什麼"
git pull

# 還沒想好：先收起來
git stash
git pull
git stash pop
```

## 預防

開工第一件事先按 **Sync Changes**（或 `git pull`），再開始改。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
