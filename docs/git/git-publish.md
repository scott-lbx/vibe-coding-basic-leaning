---
slug: git-publish
type: problem
title: commit 了 GitHub 看不到：Publish 與 Sync Changes
area: git
rhino: []
errors:
  - "Your branch is ahead of 'origin/main' by 1 commit."
  - "has no upstream branch"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V1, V4, G20]
priority: P1
related: [git-rejected, git-first-push, git-login, git-commit]
---

# commit 了 GitHub 看不到：Publish 與 Sync Changes

## 你會看到

<div class="shot-todo"><b>①</b>VS Code Source Control｜還沒有遠端｜框 Publish to GitHub</div>

<div class="shot-todo"><b>②</b>VS Code Source Control｜新 branch｜框 Publish Branch</div>

<div class="shot-todo"><b>③</b>VS Code Source Control｜有遠端、已 commit｜框 Sync Changes 與狀態列 ↑1</div>

在終端機會看到其中一種：

```text
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
```

```text
$ git push
fatal: The current branch feat has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feat
```

## 原因

commit 只存在你的電腦，要 push（送上 GitHub）之後網頁才看得到。新開的 branch 在 GitHub 上還沒有對應的 branch（upstream，遠端的對應分支），第一次要先 publish。

## 解法

1. Source Control 顯示 **Publish to GitHub**（還沒接 GitHub）：按下去選 private 或 public，VS Code 會在 GitHub 新建 repo 並上傳；已經有 GitHub repo 就不要按，會多建一個 [V1]。
2. 顯示 **Publish Branch**（新 branch）：按一次，這條 branch 就和 GitHub 接上；終端機用下面第一行。
3. 顯示 **Sync Changes ↑1**：按下去，VS Code 會先 pull 再 push，狀態列 ↑ 是待送出、↓ 是待拉下的 commit 數 [V1]。
4. 重新整理 GitHub 網頁確認，終端機 `git status` 顯示 `up to date with 'origin/main'` 就對了。

```powershell
git push -u origin feat
git push
```

另外看到的 **Fetch** 只查 GitHub 有沒有新的 commit，不會動你的檔。

## 預防

收工前看一眼狀態列，沒有 ↑ 數字才算都送上去了。

## 來源

- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [V4] VS Code：Source control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [G20] GitHub Docs：Pushing changes to GitHub — <https://docs.github.com/en/desktop/making-changes-in-a-branch/pushing-changes-to-github-from-github-desktop>（官方）
