---
slug: git-what
type: concept
title: Git、GitHub、VS Code 差在哪（repo 與 .git）
area: git
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L1]
priority: P1
related: [git-commit, git-setup, git-publish, vsc-open-folder]
---

# Git、GitHub、VS Code 差在哪（repo 與 .git）

**Git 是電腦上的存檔程式，GitHub 是放 repo 的網站，VS Code 是按鈕版 Git；三者管的是同一個 `.git`。**

<div class="shot-todo"><b>①</b>三格並排：終端機 git status、VS Code Source Control、github.com repo 頁｜同一個 repo｜框三處的同一個 repo 名稱</div>

## 說明

| 名字 | 是什麼 | 在哪裡 |
|---|---|---|
| Git | 版本控制程式（替專案存每一版） | 你的電腦 |
| repo | 被 Git 管理的專案資料夾 | 資料夾裡隱藏的 `.git` 存著全部歷史 |
| GitHub | 放 repo 的網站，加上協作功能 | 網路上 |
| VS Code 的 Source Control | 編輯器內建的按鈕版 Git | 你的電腦 |
| AI 工具（Claude Code 等） | 替你下 Git 指令 | 你的電腦；它做了什麼要自己看 |

終端機、VS Code、AI 工具底下都是同一個 Git、同一個 `.git`，可以混用。push（送上 GitHub）之前，歷史只在你的電腦裡。

## 常見狀況

- [開錯資料夾：not a git repository、AI 找不到檔](../win/vsc-open-folder.md)
- [裝好 Git 先設：版本、編輯器、身分（noreply）](git-setup.md)
- [commit 了 GitHub 看不到：Publish 與 Sync Changes](git-publish.md)
- [commit 與歷史（Source Control Graph）](git-commit.md)

## 來源

- [L1] Git 章草稿（Git 2.46.2，Git Bash）— 本機草稿
