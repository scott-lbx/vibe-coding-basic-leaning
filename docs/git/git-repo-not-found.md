---
slug: git-repo-not-found
type: problem
title: "remote: Repository not found（網址或帳號不對）"
area: git
rhino: []
errors:
  - "remote: Repository not found（未驗證）"
  - "error: remote origin already exists."
  - "Permission denied (publickey)（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G10, G11, L1]
priority: P1
related: [git-login, git-publish, github-share]
---

# remote: Repository not found（網址或帳號不對）

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜push 或 clone 失敗｜框 remote 那行</div>

push 或 clone 時出現下面其中一種（第一、三行確切字樣未驗證）：

```text
remote: Repository not found
error: remote origin already exists.
Permission denied (publickey)
```

## 原因

Git 記的遠端網址（remote，GitHub 上那個 repo 的地址）打錯，或是 AI 給了 `git@github.com:` 開頭的 SSH 網址（要另外設金鑰才能用）。網址對的話，多半是電腦記著另一個 GitHub 帳號，那個帳號看不到這個 private repo。

## 解法

1. 打下面第一行，看 Git 記的網址；再到 GitHub 的 repo 頁面按綠色 **Code** 鈕，選 **HTTPS** 分頁，逐字比對帳號與 repo 名稱。
2. 網址不對或是 SSH 網址，用第二行換成 HTTPS 網址；看到 `remote origin already exists` 也用這行改，不要再打一次 `git remote add`。
3. 網址對了還是 not found：打開 Windows「控制台」>「認證管理員」>「Windows 認證」，刪掉 `git:https://github.com` 那一項，下次 push 會跳出登入視窗，改用正確帳號登入（未驗證）。
4. repo 是別人的：請對方把你加成協作者，你要先接受邀請，見 [和別人共用 repo](github-share.md)。

```powershell
git remote -v
git remote set-url origin https://github.com/<帳號>/<repo>.git
```

`git remote -v` 正常時長這樣（實測，網址會是你的 GitHub 網址）：

```text
origin	<網址> (fetch)
origin	<網址> (push)
```

## 預防

從 GitHub 複製網址時一律選 **HTTPS**；學校、個人兩個帳號都用的話，push 前先確認現在登入的是哪一個，登入方式見 [push 要我打密碼](git-login.md)。

## 來源

- [G10] GitHub Docs：Caching your GitHub credentials in Git；Why is Git always asking for my credentials — <https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git>（官方）
- [G11] GitHub Changelog：同一主機支援多個帳號（2026-11-19） — <https://github.blog/changelog/2026-11-19-github-desktop-now-supports-multiple-accounts-per-host>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
