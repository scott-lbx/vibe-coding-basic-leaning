---
slug: git-who
type: problem
title: Please tell me who you are／push 會公開 email
area: git
rhino: []
errors:
  - "Author identity unknown"
  - "*** Please tell me who you are."
  - "fatal: unable to auto-detect email address"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G9, G8]
priority: P1
related: [git-setup, git-commit, git-publish]
---

# Please tell me who you are／push 會公開 email

## 你會看到

<div class="shot-todo"><b>①</b>VS Code｜按 Commit 後｜框錯誤對話框</div>

在終端機 commit 會看到：

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got '<使用者>@<電腦名>.(none)')
```

另一種情況是 commit 成功、push 時被 GitHub 擋下，說會公開你的私人 email（錯誤原文未驗證）。

## 原因

每個 commit 都要記名字與信箱，這台電腦還沒設，Git 就不讓你 commit。push 被擋則是你在 GitHub 開了 **Block command line pushes that expose my email**，而最新 commit 的作者信箱是你的真實信箱 [G9]。

## 解法

1. 到 GitHub 右上頭像 > **Settings** > **Emails**，勾 **Keep my email addresses private**，複製下方的 noreply 地址。
2. 在終端機設好名字與 noreply 信箱（第一段指令），整台電腦只要做一次。
3. 回 VS Code 再按一次 **Commit**，或在終端機重打 `git commit`。
4. 如果是 push 被擋：GitHub 只檢查最新的 commit [G9]，用第二段指令把它改成新信箱再 push。

```powershell
git config --global user.name "你的名字"
git config --global user.email "ID+帳號@users.noreply.github.com"
```

```powershell
git commit --amend --reset-author --no-edit
git push
```

## 預防

裝好 Git 就照 [裝好 Git 先設](git-setup.md) 設定身分。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G9] GitHub Docs：Blocking command line pushes that expose your personal email address — <https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address>（官方）
- [G8] GitHub Docs：Email addresses reference — <https://docs.github.com/en/account-and-profile/reference/email-addresses-reference>（官方）
