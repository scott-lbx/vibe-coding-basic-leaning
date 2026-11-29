---
slug: git-index-lock
type: problem
title: "index.lock: File exists"
area: git
rhino: []
errors:
  - "index.lock': File exists."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo，手動留下 index.lock；紀錄 test-logs/git_repro_2026-11-29）"
verified_date: 2026-11-29
sources: [L1]
priority: P2
related: [proj-path, git-commit]
---

# index.lock: File exists

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜操作中斷後｜框錯誤路徑</div>

commit、pull 或切 branch 時失敗，訊息如下（實測）：

```text
fatal: Unable to create 'C:/.../你的repo/.git/index.lock': File exists.

Another git process seems to be running in this repository, e.g.
an editor opened by 'git commit'. Please make sure all processes
are terminated then try again. If it still fails, a git process
may have crashed in this repository earlier:
remove the file manually to continue.
```

## 原因

Git 做事時會先建一個 `index.lock`（鎖檔，表示「我正在改，別人先等」），做完自動刪掉；上一次 Git 被中斷或當掉，這個檔就留了下來（未驗證）。也可能真的有另一個程式正在用這個 repo，雲端硬碟、OneDrive 的同步程式也會和 `.git` 互相鎖檔 [L1]。

## 解法

1. 先關掉可能正在用這個 repo 的東西：另一個 VS Code 視窗、終端機裡跑到一半的 git、正在動手的 AI 工具，等幾秒再重試一次。
2. 還是一樣：在 repo 資料夾的終端機打下面的指令，刪掉錯誤訊息裡那個 `index.lock`。
3. 重做剛剛失敗的操作；這次沒有錯誤就好了。
4. repo 放在雲端同步資料夾的話，搬到本機資料夾，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

```powershell
Remove-Item .git\index.lock
```

## 預防

不要同時用兩個工具對同一個 repo 下 Git 指令，例如 VS Code 按 Commit 的同時讓 AI 也在 commit。

## 來源

- [L1] Git 章草稿（雲端同步程式會和 `.git` 互相鎖檔）— 本機草稿
