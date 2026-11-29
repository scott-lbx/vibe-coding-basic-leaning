---
slug: git-setup
type: concept
title: 裝好 Git 先設：版本、編輯器、身分（noreply）
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [L1, G2, G4, G5, G8, G9, G30]
priority: P1
related: [git-who, git-harmless, git-first-push, win-not-found]
---

# 裝好 Git 先設：版本、編輯器、身分（noreply）

**裝 Git for Windows 2.56.1 以上，編輯器選 VS Code，再設好主線名稱與 noreply 信箱；整台電腦只做一次。**

<div class="shot-todo"><b>①</b>Git for Windows 安裝程式｜Choosing the default editor 頁｜框下拉選單</div>

<div class="shot-todo"><b>②</b>GitHub Settings &gt; Emails｜已勾 Keep my email addresses private｜框 noreply 地址</div>

<div class="shot-todo"><b>③</b>終端機｜git config --global user.email 執行後｜框印出的 user.email</div>

## 說明

| 項目 | 怎麼做 | 為什麼 |
|---|---|---|
| 版本 | 終端機打 `git --version`；低於 2.56.1 就到 [Git for Windows Releases](https://github.com/git-for-windows/git/releases) [G30] 下載新版，或打 `git update-git-for-windows` [G5] | 2.56.1 修了 6 個漏洞 [G4] |
| 編輯器 | 安裝程式的 **Choosing the default editor** 頁選 VS Code | 預防合併時跳出 Vim（黑底、不知怎麼離開的編輯器） |
| 主線名稱 | `git config --global init.defaultBranch main` | Git for Windows 預設叫 `master`，GitHub 叫 `main` [L1][G2] |
| 中文檔名 | `git config --global core.quotepath false` | 不設的話 `屋頂_final.gh` 會顯示成 `"\345\261\213\351\240\202_final.gh"` [L1] |
| 身分 | GitHub 右上頭像 > **Settings** > **Emails**，勾 **Keep my email addresses private**，複製下方的 noreply 地址 | 每個 commit 都帶著信箱，公開 repo 誰都看得到 |

```powershell
git config --global init.defaultBranch main
git config --global core.quotepath false
git config --global user.name "你的名字"
git config --global user.email "ID+帳號@users.noreply.github.com"
git config --global user.email
```

noreply 地址的格式是 `ID+帳號@users.noreply.github.com` [G8]。最後一行印出這個地址，就設好了。

## 常見狀況

- [Please tell me who you are／push 會公開 email](git-who.md)
- [第一次 push：src refspec main、unrelated histories](git-first-push.md)
- [嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器](git-harmless.md)
- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G2] Git：git-init — <https://git-scm.com/docs/git-init>（官方）
- [G4] GitHub Blog：Git security vulnerabilities announced — <https://github.blog/open-source/git/git-security-vulnerabilities-announced-7>（官方）
- [G5] Git：Install for Windows — <https://git-scm.com/install/windows>（官方）
- [G8] GitHub Docs：Email addresses reference — <https://docs.github.com/en/account-and-profile/reference/email-addresses-reference>（官方）
- [G9] GitHub Docs：Blocking command line pushes that expose your personal email address — <https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address>（官方）
- [G30] Git for Windows：Releases — <https://github.com/git-for-windows/git/releases>（官方）
