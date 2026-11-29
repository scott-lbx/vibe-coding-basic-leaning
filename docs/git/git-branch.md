---
slug: git-branch
type: concept
title: branch：先在支線上試
area: git
rhino: []
errors:
  - "error: the branch 'ai-try' is not fully merged"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-commit, git-undo, git-publish, git-conflict, git-detached]
---

# branch：先在支線上試

**branch（平行的實驗線）讓你先在支線上試，main 完全不受影響。**

<div class="shot-todo"><b>①</b>VS Code 狀態列｜新 branch｜框 branch 名稱</div>

## 說明

開 branch 不會複製資料夾，叫 AI 大改前先開。試好就切回 main 合併，不要就切回 main 刪掉支線。VS Code 左下角狀態列顯示目前在哪一條，點它可切換或建立。

| 想做什麼 | 終端機指令 |
|---|---|
| 開新 branch 並切過去 | `git switch -c ai-try` |
| 切回 main | `git switch main` |
| 把支線合回 main（先切到 main） | `git merge ai-try` |
| 刪掉已合併的支線 | `git branch -d ai-try` |
| 整條不要，連沒合併的改動一起丟 | `git branch -D ai-try` |

小寫 `-d` 刪沒合併的支線會被擋（實測）：

```text
error: the branch 'ai-try' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D ai-try'
```

## 常見狀況

- [commit 了 GitHub 看不到：Publish 與 Sync Changes](git-publish.md)（新 branch 要先 **Publish Branch**）
- [檔案裡出現 `<<<<<<<` 和 `=======`](git-conflict.md)
- [.gh 衝突：Cannot merge binary files](git-conflict-gh.md)
- [VS Code 左下只剩一串代號](git-detached.md)
- [改壞了想回到之前](git-undo.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
