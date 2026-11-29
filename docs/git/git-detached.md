---
slug: git-detached
type: problem
title: VS Code 左下只剩一串代號
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V2, L1]
priority: P2
related: [git-branch, git-commit, git-undo]
---

# VS Code 左下只剩一串代號

## 你會看到

<div class="shot-todo"><b>①</b>狀態列｜切到舊 commit 後｜框代號</div>

VS Code 左下角原本顯示 `main`，現在變成一串像 `76ee3ed` 的代號；終端機可能出現 detached HEAD（沒有接在任何 branch 上）字樣（確切字樣未驗證）。

## 原因

你切到了某個舊 commit 本身，例如在 Source Control Graph（歷史圖）對 commit 按右鍵選了 **Checkout (Detached)** [V2]，或打了 `git checkout <代號>`。這時你不在任何 branch 上，在這裡做的 commit 切走之後很難找回（未驗證）。

## 解法

1. **只是想看舊版**：看完打下面第一行，左下角變回 `main` 就恢復了。
2. **想從這個舊版開始改**：先打第二行，把現在的位置變成一條新 branch（名字自己取），左下角會顯示新名字，再開始改。
3. **已經在這個狀態下 commit 了**：一樣先打第二行把它們接到新 branch，再切回 main，不要直接切走。

```powershell
git switch main
git switch -c <新名字>
```

## 預防

想看舊版的某個檔，不必切過去；想回到舊版改，先看 [改壞了想回到之前](git-undo.md)。

## 來源

- [V2] VS Code：Source Control history（Graph） — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
- [L1] Git 章草稿實測紀錄（`git switch` 的用法）— 本機草稿
