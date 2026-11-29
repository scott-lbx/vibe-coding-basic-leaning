---
slug: git-rejected
type: problem
title: "push 被拒：rejected（fetch first）"
area: git
rhino: []
errors:
  - "! [rejected]        main -> main (fetch first)"
  - "error: failed to push some refs to"
  - "hint: Updates were rejected because the remote contains work that you do not"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G20]
priority: P1
related: [git-publish, git-conflict, git-overwritten]
---

# push 被拒：rejected（fetch first）

## 你會看到

<div class="shot-todo"><b>①</b>VS Code｜Sync Changes 或 push 失敗｜框對話框訊息與按鈕</div>

在終端機會看到：

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '...'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally.
```

## 原因

GitHub 上有你電腦裡還沒有的 commit，通常是你在另一台電腦、或在 GitHub 網頁上改過。Git 不讓你直接蓋掉它。

## 解法

1. 先把手上的修改 commit 起來。
2. 在 VS Code 的 Source Control 按 **Sync Changes**；終端機的話打 `git pull`。
3. 沒有衝突：pull 完會自動合併，再按一次 **Sync Changes**（或 `git push`）就上去了；終端機若跳出黑底編輯畫面，見 [嚇人但不是錯](git-harmless.md)。
4. 出現衝突：照 [文字檔衝突](git-conflict.md) 處理，`.gh` 檔看 [.gh 衝突](git-conflict-gh.md)。

```powershell
git pull
git push
```

## 預防

開始工作前先按一次 **Sync Changes**（或 `git pull`）。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G20] GitHub Docs：Pushing changes to GitHub — <https://docs.github.com/en/desktop/making-changes-in-a-branch/pushing-changes-to-github-from-github-desktop>（官方）
