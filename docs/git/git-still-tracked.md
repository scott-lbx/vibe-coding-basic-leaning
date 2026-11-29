---
slug: git-still-tracked
type: problem
title: 寫進 .gitignore 了，檔案還在變更清單
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G3, L3]
priority: P1
related: [git-ignore, git-secret, git-too-large]
---

# 寫進 .gitignore 了，檔案還在變更清單

## 你會看到

<div class="shot-todo"><b>①</b>Source Control｜.env 已列在 .gitignore｜框仍顯示 M 的檔</div>

`.gitignore` 裡明明寫了 `.env`，VS Code 的 Source Control 面板還是列出它，旁邊標 **M**（modified，已修改）。

## 原因

`.gitignore` 只擋「還沒被追蹤（Git 還沒在管）」的檔。這個檔之前已經 commit 過，Git 會照樣追蹤它，寫進 `.gitignore` 也沒用。

## 解法

1. 在 VS Code 上方選單按 **Terminal** > **New Terminal**，打下面第一行，讓 Git 不再追蹤這個檔；檔案本身會留在電腦上。
2. 用 VS Code 打開 `.gitignore`，確認有一行 `.env`，存檔；不要用 PowerShell 的 `echo ".env" >> .gitignore`，它可能把檔案寫成 UTF-16（另一種文字編碼），Git 讀不懂，規則不生效。
3. 打下面第二、三行，把「停止追蹤」和 `.gitignore` 一起 commit。
4. 打最後一行確認：印出 `.gitignore:…:.env	.env`（哪一行擋住它）就成功了，Source Control 也不再列 `.env`。

```powershell
git rm --cached .env
git add .gitignore
git commit -m "停止追蹤 .env"
git check-ignore -v .env
```

要停止追蹤整個資料夾（例如 `outputs/`），第一行改成 `git rm -r --cached outputs/`。

注意：之前那幾個 commit 裡還留著這個檔。如果是 API key 或密碼，而且已經 push 上 GitHub，照 [密鑰進了 commit](git-secret.md) 先把 key 作廢。

## 預防

開新專案第一個 commit 之前就先寫好 `.gitignore`，見 [.gitignore：什麼進 Git、什麼不進](git-ignore.md)。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G3] Git 官方文件：gitignore — <https://git-scm.com/docs/gitignore>（官方）
- [L3] 1110 AI 工具與專案開工教學大綱 — 本機草稿
