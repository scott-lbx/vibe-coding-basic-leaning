---
slug: pages-what
type: concept
title: GitHub Pages：網址、一律公開、發布來源
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G15, G16, G17]
priority: P1
related: [pages-404, pages-actions-failed, pages-stale, pages-images]
---

# GitHub Pages：網址、一律公開、發布來源

**GitHub Pages 把 repo 變成網站；免費帳號只能從 public repo 發布，網站任何人都看得到。**

<div class="shot-todo"><b>①</b>repo 的 Settings &gt; Pages｜Source 下拉選單展開｜框 Deploy from a branch、GitHub Actions 兩個選項</div>

<div class="shot-todo"><b>②</b>瀏覽器｜網站已上線｜框網址列的 <code>&lt;帳號&gt;.github.io/&lt;repo&gt;</code></div>

## 說明

| 項目 | 內容 |
|---|---|
| 網址 | `https://<帳號>.github.io/<repo>/` |
| 誰看得到 | GitHub Free：repo 必須是 public；付費方案可從 private repo 發布，網站照樣公開 [G17] |
| 設定位置 | repo 上方的 **Settings** → 左側 **Pages** → Build and deployment 底下的 **Source** [G16] |
| Source：**Deploy from a branch** | 選一個 branch（分支）和資料夾（`/` 或 `/docs`），按 **Save**；push 後自動發布 [G16] |
| Source：**GitHub Actions** | 用 workflow（自動執行的腳本設定）先建置再發布；本手冊就是這種 [G16] |

網站一律公開，上線前先拿掉真名、學號與 `C:\Users\` 路徑。`.nojekyll`（叫 GitHub 不要用 Jekyll 處理的空檔）[G17] 只有選 **Deploy from a branch** 才需要放。

## 常見狀況

- [網站顯示 404](pages-404.md)
- [部署失敗：Get Pages site failed 等](pages-actions-failed.md)
- [push 了，網站沒更新](pages-stale.md)
- [本機正常，網站上破圖](pages-images.md)

## 來源

- [G15] GitHub Docs：About GitHub Pages — <https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages>（官方）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
