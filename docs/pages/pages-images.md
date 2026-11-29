---
slug: pages-images
type: problem
title: 本機正常，網站上破圖
area: pages
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [G7]
priority: P2
related: [pages-what, pages-404, git-too-large]
---

# 本機正常，網站上破圖

## 你會看到

<div class="shot-todo"><b>①</b>瀏覽器開發者工具的 Network 分頁｜圖片請求 404｜框網址裡錯的那段路徑</div>

在 VS Code 預覽裡圖片正常，上了 `https://<帳號>.github.io/<repo>/` 卻變成破圖或空白框。

## 原因

網站分大小寫、Windows 不分：檔名是 `Plan.PNG`、Markdown 裡寫 `plan.png`，本機照樣顯示，網站就找不到（未驗證）。路徑用 `C:\` 或 `/` 開頭時，在 `<帳號>.github.io/<repo>/` 底下會指到錯的位置（未驗證）。

## 解法

1. 在破圖的頁面按 ++f12++ 開開發者工具，切到 **Network** 分頁後重新整理，找狀態是 404 的圖片，看它要的網址哪一段不對。
2. 把 Markdown 裡寫的檔名改成和實際檔名大小寫完全一樣（未驗證）。
3. 路徑改成從這一頁出發的相對路徑，例如 `images/plan.png`、`../assets/plan.png`，不要用 `C:\` 或 `/` 開頭（未驗證）。
4. 圖片不要放 Git LFS（把大檔另外存的機制），Pages 不能用 LFS 的檔 [G7]。

## 預防

圖片檔名一律用小寫英文，不含空格（未驗證）。

## 來源

- [G7] GitHub Docs：About Git Large File Storage — <https://docs.github.com/repositories/working-with-files/managing-large-files/about-git-large-file-storage>（官方）
