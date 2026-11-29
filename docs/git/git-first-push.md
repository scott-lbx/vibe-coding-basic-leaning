---
slug: git-first-push
type: problem
title: 第一次 push：src refspec main、unrelated histories
area: git
rhino: []
errors:
  - "error: src refspec main does not match any"
  - "error: failed to push some refs to"
  - "fatal: refusing to merge unrelated histories"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo；紀錄 test-logs/git_repro_2026-11-29）"
verified_date: 2026-11-29
sources: [G2, G26, G27, L1]
priority: P1
related: [git-setup, git-publish, git-rejected, git-conflict]
---

# 第一次 push：src refspec main、unrelated histories

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜push 失敗｜框錯誤與 branch 名稱 master</div>

本機資料夾第一次接上 GitHub 時，會看到其中一種：

```text
$ git push -u origin main
error: src refspec main does not match any
error: failed to push some refs to '...'
```

```text
$ git push -u origin main
 ! [rejected]        main -> main (fetch first)
$ git pull origin main
fatal: refusing to merge unrelated histories
```

## 原因

src refspec：本機還沒有任何 commit，或本機主線叫 `master`（Git for Windows 的預設 [L1]）不叫 `main`。unrelated histories：GitHub 建 repo 時勾了 **Add a README**，本機又自己 `git init`，兩邊是互不相干的兩份歷史 [G26]。

## 解法

1. 還沒 commit 過就先 commit 一次：VS Code 按 **Commit**，或終端機 `git add .`、`git commit -m "初始化專案"`。
2. 終端機打 `git branch --show-current`，印出 `master` 就照第一段指令改名成 `main` 再 push。
3. unrelated histories，而且確定 GitHub 上的是同一個專案：照第二段指令把兩份歷史合在一起再 push。
4. 合併時出現衝突，照 [文字檔衝突](git-conflict.md) 處理完再 push。

```powershell
git branch --show-current
git branch -M main
git push -u origin main
```

```powershell
git pull origin main --allow-unrelated-histories --no-edit
git push -u origin main
```

## 預防

接既有資料夾時，GitHub 上建空的 repo（不勾 **Add a README**），並先照 [裝好 Git 先設](git-setup.md) 把主線預設改成 `main`。

## 來源

- [G2] Git：git-init — <https://git-scm.com/docs/git-init>（官方）
- [G26] Tower：fatal: refusing to merge unrelated histories — <https://www.git-tower.com/learn/git/faq/fatal-refusing-to-merge-unrelated-histories>（單一來源）
- [G27] src refspec does not match any — <https://jeffbailey.us/blog/2026/09/20/git-src-refspec-does-not-match-any>（單一來源）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
