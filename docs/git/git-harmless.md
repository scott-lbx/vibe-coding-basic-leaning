---
slug: git-harmless
type: problem
title: 嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器
area: git
rhino: []
errors:
  - "LF will be replaced by CRLF the next time Git touches it"
  - '"\345\261\213\351\240\202_final.gh"'
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-setup, git-conflict, win-encoding]
---

# 嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜git add｜框 LF will be replaced</div>

<div class="shot-todo"><b>②</b>merge 後的 Vim｜框第一行與狀態列</div>

下面三種都不是錯誤，檔案沒有壞：

```text
warning: in the working copy of 'a.txt', LF will be replaced by CRLF the next time Git touches it
```

```text
"\345\261\213\351\240\202_final.gh"
```

第三種：merge 或 pull 之後，終端機突然變成黑底的文字編輯畫面，第一行是 `Merge branch …`，不知道怎麼離開（未驗證）。

## 原因

Windows 和 Mac／Linux 的換行符號（每行結尾看不見的字元）不同，Git 會自動轉換並提醒你；中文檔名被 Git 預設轉成編碼數字顯示。黑底畫面是 Git 開了 Vim（一種終端機裡的編輯器），要你確認合併訊息（未驗證）。

## 解法

1. **CRLF 警告**：不用處理，照常 commit。
2. **檔名變成一串數字**：打下面第一行，之後 `git status` 就會顯示 `屋頂_final.gh` 這樣的中文檔名。
3. **卡在 Vim**：按一下 `Esc`，打 `:wq`（冒號、w、q），再按 `Enter`，就會存好合併訊息離開（未驗證）。
4. **以後不想再進 Vim**：打下面第二行，改用 VS Code 當 Git 的編輯器（未驗證）。

```powershell
git config --global core.quotepath false
git config --global core.editor "code --wait"
```

## 預防

裝 Git 時把編輯器選成 VS Code，並先設 `core.quotepath false`，見 [裝好 Git 先設](git-setup.md)。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash；Vim 段未實測）— 本機草稿
