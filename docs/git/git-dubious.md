---
slug: git-dubious
type: problem
title: detected dubious ownership
area: git
rhino: []
errors:
  - "fatal: detected dubious ownership in repository at"
  - "To add an exception for this directory, call:"
  - "fatal: unsafe repository"
verified: untested
verified_env: ""
verified_date: ""
sources: [G25]
priority: P2
related: [proj-path, vsc-open-folder]
---

# detected dubious ownership

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜框錯誤與建議指令</div>

```text
fatal: detected dubious ownership in repository at '<repo 路徑>'
To add an exception for this directory, call:

        git config --global --add safe.directory <repo 路徑>
```

另一種寫法是 `fatal: unsafe repository ('<repo 路徑>' is owned by someone else)` [G25]。

## 原因

這個 repo 資料夾的擁有者（Windows 記錄是哪個帳號建的）和你現在登入的帳號不同，Git 為了安全，拒絕在別人的資料夾裡執行 [G25]。常見於外接硬碟、別的帳號建的資料夾、從別處整包複製過來的 repo（未驗證）。

## 解法

1. 先確認這真的是你自己的 repo、裡面的東西是你要的；來路不明就不要繼續。
2. 最乾淨的做法：把 repo 重新 clone 到你自己帳號底下的本機資料夾，例如 `C:\gh-projects\`，之後都在那裡工作 [G25]。
3. 一定要在原位置用：複製錯誤訊息裡建議的那一行來打，把 `<repo 路徑>` 換成訊息裡的路徑。
4. 再打一次 `git status`，不再出現 dubious 就好了。

```powershell
git config --global --add safe.directory <repo 路徑>
```

## 預防

repo 一律放在自己帳號建立的本機資料夾，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

## 來源

- [G25] Atlassian Support：Git command returns fatal error about dubious ownership — <https://support.atlassian.com/bitbucket-cloud/kb/git-command-returns-fatal-error-detected-dubious-ownership/>（單一來源）
