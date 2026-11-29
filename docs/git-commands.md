---
title: Git 指令總表
hide:
  - toc
---

# Git 指令總表

本手冊教到的 Git 指令與 GitHub 操作，依章排列。右欄是詳細說明的那一課。錯誤訊息另查[錯誤訊息總表](errors.md)。

## 第 4 章　Git 基礎

| 指令 | 用途 | 課 |
|---|---|---|
| `git config --global user.name`／`user.email` | 設定 commit 上的名字與信箱 | [Git 安裝與初次設定](git/git-setup.md) |
| `git init` | 把資料夾變成 repo | [建立 repo](git/git-init.md) |
| `git add` | 把修改放進準備區 | [存成一版](git/git-commit.md) |
| `git commit -m` | 存成一版 | [存成一版](git/git-commit.md) |
| `git status` | 看哪些檔改了、哪些放進準備區 | [檔案狀態與差異](git/git-status.md) |
| `git diff`、`git diff --staged` | 看改了哪幾行 | [檔案狀態與差異](git/git-status.md) |
| `git log`、`git show` | 看歷史、看某一版改了什麼 | [commit 歷史查詢](git/git-log.md) |
| `.gitignore`、`git check-ignore -v` | 排除不進 Git 的檔、查某檔被哪行擋住 | [.gitignore 排除清單](git/git-ignore.md) |
| `git rm --cached` | 讓已追蹤的檔改成不追蹤 | [.gitignore 沒生效的檔案](git/git-still-tracked.md) |
| `git restore`、`git restore --staged` | 丟掉修改、拿出準備區 | [復原的三種方式](git/git-restore.md) |
| `git reset --soft／--mixed／--hard` | 退回還沒 push 的 commit | [復原的三種方式](git/git-restore.md) |
| `git revert` | 用新 commit 抵銷舊的 | [復原的三種方式](git/git-restore.md) |

## 第 5 章　GitHub 同步

| 指令 | 用途 | 課 |
|---|---|---|
| `git remote -v`、`git remote add`、`git remote set-url` | 看、加、改遠端 repo | [遠端 repo](github/github-remote.md) |
| `git remote add origin`、`git push -u origin main` | 第一次把本機的 repo 送上 GitHub | [第一次上傳到 GitHub](github/github-first-upload.md) |
| `git branch -M main` | 把主線改名成 main | [第一次 push 失敗](github/git-first-push.md) |
| `git push` | 上傳 commit | [上傳 commit](github/github-push.md) |
| `git fetch` | 下載更新但不合併 | [下載更新](github/github-pull.md) |
| `git pull`、`git pull --rebase` | 下載更新並合併；或把自己的 commit 接到後面 | [下載更新](github/github-pull.md) |
| `git clone` | 把 GitHub 上的 repo 複製到本機 | [複製 repo](github/github-clone.md) |
| `git tag`、`git push origin <tag 名>` | 替某一版加名字、送上 GitHub | [版本標籤](github/git-tag.md) |

## 第 6 章　分支與協作

| 指令 | 用途 | 課 |
|---|---|---|
| `git branch`、`git switch`、`git switch -c` | 列出、切換、建立 branch | [分支](branch/git-branch.md) |
| `git branch -d`、`git branch -D` | 刪掉已合併的 branch；連沒合併的一起丟 | [分支](branch/git-branch.md) |
| `git merge` | 把另一條 branch 合併進來 | [合併分支](branch/git-merge.md) |
| `git stash`、`git stash pop` | 把手上的修改收到一旁、再拿回來 | [暫存修改](branch/git-stash.md) |
| `git stash list`、`git stash apply`、`git stash drop` | 看收了哪些、拿回但留著、刪掉 | [暫存修改](branch/git-stash.md) |
| Pull Request（GitHub 網頁） | 請對方合併你的改動 | [repo 共用與 Pull Request](branch/github-share.md) |
| Fork（GitHub 網頁）、`git remote add upstream` | 在自己帳號下複製別人的 repo、記下原作者的 repo | [別人 repo 的複本](branch/github-fork.md) |
| `git rebase` | 把 commit 改接到最新的 main 後面 | [重接分支](branch/git-rebase.md) |
| `git worktree add／list／remove` | 同一個 repo 開多個工作資料夾 | [多個工作資料夾](branch/git-worktree.md) |
| `git cherry-pick` | 把另一條 branch 的一個 commit 複製過來 | [挑選單一 commit](branch/git-cherry-pick.md) |

## 第 10 章　Git 衝突處理（進階）

| 指令 | 用途 | 課 |
|---|---|---|
| 衝突記號 `<<<<<<<`、`=======`、`>>>>>>>` | 看出兩邊各改了什麼 | [merge 衝突的處理](conflict/conflict-merge.md) |
| `git merge --abort` | 放棄這次合併 | [merge 衝突的處理](conflict/conflict-merge.md) |
| `git rebase --continue／--skip／--abort` | rebase 衝突解完繼續、跳過、放棄 | [rebase 衝突的處理](conflict/conflict-rebase.md) |
| `git stash drop` | 解完 stash 衝突後刪掉那筆 stash | [stash 的衝突](conflict/conflict-stash.md) |
| `git checkout --ours`、`git checkout --theirs` | .gh 這類二進位檔衝突時，整個檔二選一 | [.gh 檔衝突](conflict/git-conflict-gh.md) |

本手冊不收：`git clean`、`git bisect`、`git submodule`、`git blame`、`git reflog`。
