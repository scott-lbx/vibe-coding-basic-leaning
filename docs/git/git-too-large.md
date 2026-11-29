---
slug: git-too-large
type: problem
title: push 被擋：檔案太大（.3dm、影片放哪）
area: git
rhino: []
errors:
  - "GH001: Large files detected（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G6, G7, L1]
priority: P2
related: [git-still-tracked, git-ignore, pages-what]
---

# push 被擋：檔案太大（.3dm、影片放哪）

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜push 大檔（假檔）｜框錯誤、檔名與大小</div>

push 失敗，`remote:` 開頭的幾行會寫出檔名、大小與 GitHub 的上限（確切字樣未驗證）：

```text
remote: error: GH001: Large files detected.
remote: error: File big.3dm is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB
```

## 原因

GitHub 擋下超過 100 MiB 的單一檔案；50 MiB 以上會警告，但 push 仍會成功 [G6]。只要大檔出現在任何一個還沒 push 的 commit 裡就會被擋，所以之後再 commit 一次刪掉它也沒用 [G6]。

## 解法

1. 看訊息裡的檔名，確認大檔是不是最後一個 commit 才加進來的。
2. 是的話，打下面第一行，讓 Git 不再追蹤它（檔案留在電腦上）；再用 VS Code 打開 `.gitignore` 加一行這個檔名（或 `*.3dm`），存檔。
3. 打下面其餘三行，把最後一個 commit 改寫成不含大檔的版本並 push；看到 `main -> main` 就成功了。
4. 大檔在更早的 commit 裡：不要自己動歷史，找人或請 AI 協助。

```powershell
git rm --cached big.3dm
git add .gitignore
git commit --amend --no-edit
git push
```

大檔放哪：

| 項目 | 數字或做法 |
|---|---|
| 單檔警告／擋下 | 50 MiB／100 MiB [G6] |
| GitHub 網頁上傳單檔 | 最多 25 MiB [G6] |
| Git LFS（大檔另外存、repo 只放指標）免費額度 | 儲存 10 GiB、流量 10 GiB [G7] |
| GitHub Pages 網站 | 不能用 Git LFS 的檔 [G7] |
| `.3dm`、影片、渲染圖 | 放雲端硬碟，`README.md` 寫連結；代表圖壓小再放進 repo [L1] |

## 預防

開專案時就在 `.gitignore` 寫上 `*.3dm` 和影片副檔名，見 [.gitignore：什麼進 Git、什麼不進](git-ignore.md)。

## 來源

- [G6] GitHub Docs：About large files on GitHub — <https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github>（官方）
- [G7] GitHub Docs：About Git Large File Storage — <https://docs.github.com/repositories/working-with-files/managing-large-files/about-git-large-file-storage>（官方）
- [L1] Git 章草稿（大檔放雲端硬碟的建議）— 本機草稿
