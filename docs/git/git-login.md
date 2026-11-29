---
slug: git-login
type: problem
title: push 要我打密碼、登入視窗沒跳出來
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G10, L1]
priority: P1
related: [git-repo-not-found, git-publish, git-setup]
---

# push 要我打密碼、登入視窗沒跳出來

## 你會看到

<div class="shot-todo"><b>①</b>Git Credential Manager 視窗｜第一次 push｜框瀏覽器登入</div>

<div class="shot-todo"><b>②</b>Windows 認證管理員｜已登入｜框 git:https://github.com</div>

push 或 clone 時，終端機要你輸入帳號與密碼；打了 GitHub 密碼還是失敗，訊息裡有 `Support for password authentication was removed`（未驗證）。也可能登入視窗一直沒跳出來。

## 原因

GitHub 已經不接受用帳號密碼做 Git 操作 [G10]。Git for Windows 內建 Git Credential Manager（替你登入並記住的小程式），第一次 push 會跳出瀏覽器登入，登入一次後記在 Windows 的認證管理員 [L1]。

## 解法

1. 終端機打 `git config --get credential.helper`，要印出 `manager`（Git for Windows 的預設 [L1]）。
2. 再 push 一次，跳出 Git Credential Manager 視窗時選用瀏覽器登入，在瀏覽器按授權。
3. 視窗沒跳出來：改在 VS Code 登入 GitHub 後再 push [L1]（未驗證）。
4. 登成別的帳號：開 Windows「控制台」>「認證管理員」>「Windows 認證」，移除 `git:https://github.com` 那一項，再 push 重新登入（未驗證）。

```powershell
git config --get credential.helper
git push
```

## 預防

不要把密碼或 token（代替密碼的長字串）貼進 repo 網址或貼給 AI。

## 來源

- [G10] GitHub Docs：Caching your GitHub credentials in Git — <https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git>；Why is Git always asking for my credentials? — <https://docs.github.com/en/get-started/git-basics/why-is-git-always-asking-for-my-credentials>（官方）
- [L1] Git 章草稿（Git 2.46.2，Git Bash）— 本機草稿
