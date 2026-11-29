---
slug: git-conflict-gh
type: problem
title: ".gh 衝突：Cannot merge binary files"
area: git
rhino: []
errors:
  - "warning: Cannot merge binary files: site.gh (HEAD vs. b2)"
  - "CONFLICT (content): Merge conflict in site.gh"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G22, G23]
priority: P1
related: [git-conflict, git-rejected, git-branch]
---

# .gh 衝突：Cannot merge binary files

## 你會看到

<div class="shot-todo"><b>①</b>VS Code Source Control 的 Merge Changes 區｜.gh 衝突中｜標「沒有 Accept，只能二選一」</div>

在終端機會看到：

```text
$ git merge b2
warning: Cannot merge binary files: site.gh (HEAD vs. b2)
Auto-merging site.gh
CONFLICT (content): Merge conflict in site.gh
Automatic merge failed; fix conflicts and then commit the result.
```

`.gh` 會列在 **Merge Changes** 區，但檔案裡沒有 `<<<<<<<` 記號，也沒有 Accept 選項可按。

## 原因

`.gh` 是二進位檔（不是文字，用記事本打開是亂碼），Git 看不出兩邊各改了哪個電池，所以不會幫你合。只能整個檔二選一，被捨棄那邊的改動要自己在 GH 裡重做 [L1]。

## 解法

1. 先決定留哪一邊：ours 或 theirs，各指誰看下表。
2. 在終端機打下面兩段的其中一段，只選一個。
3. 再用 `git add`、`git commit` 完成合併。
4. 在 GH 打開 `.gh`，把被捨棄那邊的改動重做一次。

| 你打的指令 | `--ours`（我們的） | `--theirs`（他們的） |
|---|---|---|
| `git merge b2` | 目前所在的 branch（`HEAD` 那邊） | 要合進來的 `b2` |
| `git pull` 或 **Sync Changes** | 你電腦上的版本 | GitHub 上的版本 |

`git pull` 在 Git for Windows 預設是用合併（`pull.rebase=false`）[L1]，所以和 `git merge` 同一套說法。

留**目前這條 branch** 的（ours）：

```powershell
git checkout --ours site.gh
```

留**要合進來那條**的（theirs）：

```powershell
git checkout --theirs site.gh
```

選完其中一個，再：

```powershell
git add site.gh
git commit -m "merge: 採用 b2 的 site.gh"
```

## 預防

同一個 `.gh` 一次只在一條 branch 上改，分組時一人負責一個 `.gh`，邏輯放 `.cs`／`.py`。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G22] McNeel Discourse：Version control for GH — <https://discourse.mcneel.com/t/version-control-for-gh/128645>（單一來源）
- [G23] Software Carpentry：Conflicts — <https://swcarpentry.github.io/git-novice/09-conflict.html>（課程）
