---
slug: pages-stale
type: problem
title: push 了，網站沒更新
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G17, G16]
priority: P2
related: [pages-actions-failed, pages-404, git-publish]
---

# push 了，網站沒更新

## 你會看到

<div class="shot-todo"><b>①</b>repo 的 Actions 分頁｜部署中｜框 run 前面的黃點、綠勾或紅叉</div>

push 完重新整理網站，內容還是舊的；沒有錯誤訊息。

## 原因

部署還沒跑完：push 後最多要 10 分鐘網站才會更新 [G17]。也可能部署失敗，或根本沒有觸發部署。

## 解法

1. 到 repo 的 **Actions** 分頁看最上面那次 run（部署跑一次的紀錄）：黃點是還在跑，綠勾是跑完，紅叉是失敗。
2. 黃點：等它變綠勾再開網站；綠勾了還是舊的，按 ++ctrl+f5++ 強制重新整理（未驗證）。
3. 紅叉：照 [部署失敗](pages-actions-failed.md) 處理。
4. 沒有新的 run：push 可能沒上去，照 [commit 了 GitHub 看不到](../git/git-publish.md) 確認；官方範本只在 push 到預設分支（通常是 main）時才部署 [G16]。

## 來源

- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
