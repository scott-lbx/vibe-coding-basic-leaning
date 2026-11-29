---
slug: github-share
type: concept
title: 和別人共用 repo：協作者與 Pull Request
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G12, L1]
priority: P2
related: [git-branch, git-rejected, git-conflict, git-repo-not-found]
---

# 和別人共用 repo：協作者與 Pull Request

**協作者能直接 push；Pull Request 讓改動先被看過再合進 main。**

<div class="shot-todo"><b>①</b>Collaborators 頁｜邀請待接受｜框 Pending</div>

<div class="shot-todo"><b>②</b>PR 頁｜框 Files changed 與 Merge 鈕</div>

## 說明

協作者（能直接改 repo 的人）在 repo 的 **Settings** > **Collaborators** 加，對方接受邀請才生效。個人帳號的 private repo，協作者一律可寫入、沒有唯讀 [G12]。PR（請對方合併支線的申請）照下表三步。

| 步驟 | 在哪裡按 | 會看到 |
|---|---|---|
| ① 開 PR | 把 [branch](git-branch.md) push 上去後，repo 頁面上方黃色橫條的 **Compare & pull request**；寫好標題與說明送出 | 一個新的 PR 頁 |
| ② 看改動 | PR 頁的 **Files changed** 分頁 | 一行一行的差異，可以在行旁留言 |
| ③ 合併 | 沒問題就按 **Merge pull request** | 改動進到 main；大家回本機按 **Sync Changes**（或 `git pull`） |

## 常見狀況

- [push 被拒：rejected（fetch first）](git-rejected.md)
- [檔案裡出現 `<<<<<<<` 和 `=======`](git-conflict.md)
- [remote: Repository not found（網址或帳號不對）](git-repo-not-found.md)
- [commit 了 GitHub 看不到：Publish 與 Sync Changes](git-publish.md)

## 來源

- [G12] GitHub Docs：Permission levels for a personal account repository — <https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository>（官方）
- [L1] Git 章草稿（Pull Request 網頁步驟，依官方文件整理，未實測）— 本機草稿
