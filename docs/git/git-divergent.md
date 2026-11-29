---
slug: git-divergent
type: problem
title: You have divergent branches
area: git
rhino: []
errors:
  - "You have divergent branches"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo，略過系統 gitconfig、未設 pull.rebase；紀錄 test-logs/git_repro_2026-11-29；照 Git for Windows 安裝預設 pull.rebase=false 時不會出現）"
verified_date: 2026-11-29
sources: [L1]
priority: P2
related: [git-rejected, git-conflict, git-setup]
---

# You have divergent branches

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜pull 失敗｜框 hint 那幾行</div>

`git pull` 失敗，印出一段 `hint:`，關鍵字是 divergent branches（實測，節錄）：

```text
hint: You have divergent branches and need to specify how to reconcile them.
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
fatal: Need to specify how to reconcile divergent branches.
```

## 原因

你的電腦和 GitHub 各有一些對方沒有的 commit，兩邊分岔了，而這台電腦的 Git 沒設定 pull 時要用哪種方式合在一起。Git for Windows 裝好時預設是 `pull.rebase=false`（自動合併）[L1]，所以這個訊息比較常出在設定被改過、或用別的方式裝的 Git（未驗證）。

## 解法

1. 打下面第一行，設成「pull 時自動做一個合併 commit」，和 Git for Windows 的預設相同。
2. 再打 `git pull`；看到 `Merge made by the 'ort' strategy.` 就是合併好了（實測）；終端機若跳出黑底編輯畫面，見 [嚇人但不是錯](git-harmless.md)。
3. 出現 `CONFLICT`，照 [文字檔衝突](git-conflict.md) 處理；`.gh` 檔看 [.gh 衝突](git-conflict-gh.md)。
4. 合好之後按 **Sync Changes**（或 `git push`）送上 GitHub。

```powershell
git config --global pull.rebase false
git pull
git push
```

## 預防

開工前先 **Sync Changes**，收工前 commit 並 push，兩邊就不容易分岔。

## 來源

- [L1] Git 章草稿實測紀錄（Git for Windows 預設 `pull.rebase=false`）— 本機草稿
