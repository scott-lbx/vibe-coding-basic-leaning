---
slug: pages-404
type: problem
title: 網站顯示 404
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G18, G17]
priority: P1
related: [pages-what, pages-actions-failed, pages-stale]
---

# 網站顯示 404

## 你會看到

<div class="shot-todo"><b>①</b>瀏覽器｜GitHub Pages 的 404 頁｜框網址列</div>

<div class="shot-todo"><b>②</b>github.com 的 repo 檔案清單｜發布資料夾展開｜框入口檔 <code>index.html</code> 的位置</div>

打開 `https://<帳號>.github.io/<repo>/`，看到的是 GitHub 的 404 頁（找不到網頁），不是你的網站。

## 原因

GitHub 在發布來源的最上層找不到入口檔（網站首頁的那個檔）。常見是檔名或位置不對，或 **Settings** > **Pages** 選的分支、資料夾不是放網站的那個。

## 解法

1. 到 repo 的 **Settings** > **Pages**，看 **Source** 選的是哪一種（見 [GitHub Pages 是什麼](pages-what.md)）。
2. 選 **Deploy from a branch**：確認 branch 與資料夾（`/` 或 `/docs`）選對，而且那個資料夾最上層有 `index.html`、`index.md` 或 `README.md` [G17]。
3. 選 **GitHub Actions**：workflow 上傳的成品最上層要有 `index.html`；到 **Actions** 分頁看最近一次部署有沒有成功，紅叉就看 [部署失敗](pages-actions-failed.md) [G18]。
4. 檔名大小寫要完全一樣，`Index.html` 不行 [G18]；改好 push 後，等部署跑完再重新整理（見 [網站沒更新](pages-stale.md)）。

## 預防

網站首頁的檔名一律用小寫 `index.html`（或 `index.md`）。

## 來源

- [G18] GitHub Docs：Troubleshooting 404 errors for GitHub Pages sites — <https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites>（官方）
- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
