---
title: 錯誤訊息總表
---

# 錯誤訊息總表

畫面上出現錯誤時，在這頁找錯誤原文裡的一段字，點右欄連到對應的卡。電腦按 ++ctrl+f++；手機用瀏覽器選單裡的「在網頁中尋找」。

「原文」欄：**已實測**＝在本手冊環境實際看過這行字；**未核對**＝依來源或推論寫成，確切字樣可能和你畫面上的略有不同，找不到時改搜其中的關鍵字。

## 終端機與 VS Code

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `'claude' is not recognized as an internal or external command` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `'cp950' codec can't encode` | 未核對 | [中文變亂碼或檔案讀不了（cp950、UTF-16、Big5）](win/win-encoding.md) |
| `'git' 不是內部或外部命令` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `'irm' is not recognized` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `cannot be loaded because running scripts is disabled on this system` | 未核對 | [running scripts is disabled（venv、conda 啟用失敗）](win/win-exec-policy.md) |
| `claude : The term 'claude' is not recognized as the name of a cmdlet` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `Claude Code on Windows requires either Git for Windows (for bash) or PowerShell` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `Claude Code on Windows requires git-bash` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `CondaError: Run 'conda init' before 'conda activate'` | 未核對 | [running scripts is disabled（venv、conda 啟用失敗）](win/win-exec-policy.md) |
| `fatal: not a git repository (or any of the parent directories): .git` | 未核對 | [開錯資料夾：not a git repository、AI 找不到檔](win/vsc-open-folder.md) |
| `For more information, see about_Execution_Policies` | 未核對 | [running scripts is disabled（venv、conda 啟用失敗）](win/win-exec-policy.md) |
| `git: command not found` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `Native installation exists but C:\Users\you\.local\bin is not in your PATH.` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `Python was not found` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `The token '&&' is not a valid statement separator` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |
| `UnicodeDecodeError: 'cp950' codec can't decode` | 未核對 | [中文變亂碼或檔案讀不了（cp950、UTF-16、Big5）](win/win-encoding.md) |
| `which is not on PATH` | 未核對 | [打指令說找不到：git、python、pip、claude、uv](win/win-not-found.md) |

## 專案資料夾

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `bad object refs/desktop.ini` | 未核對 | [專案放雲端、中文或太深的路徑就出怪事](proj/proj-path.md) |
| `Filename too long` | 未核對 | [專案放雲端、中文或太深的路徑就出怪事](proj/proj-path.md) |

## Python 環境

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `CondaToSNonInteractiveError: Terms of Service have not been accepted` | 未核對 | [conda 與 Miniforge：(base)、服務條款錯誤](py/py-conda.md) |
| `error: Microsoft Visual C++ 14.0 or greater is required` | 未核對 | [Microsoft Visual C++ 14.0 or greater is required／Failed building wheel](py/py-build-failed.md) |
| `Failed building wheel` | 未核對 | [Microsoft Visual C++ 14.0 or greater is required／Failed building wheel](py/py-build-failed.md) |
| `Import "numpy" could not be resolved Pylance(reportMissingImports)` | 未核對 | [裝了套件還是黃線或 No module named](py/py-no-module.md) |
| `ModuleNotFoundError: No module named 'numpy'` | 未核對 | [裝了套件還是黃線或 No module named](py/py-no-module.md) |
| `Preparing metadata (pyproject.toml) did not run successfully.` | 未核對 | [Microsoft Visual C++ 14.0 or greater is required／Failed building wheel](py/py-build-failed.md) |

## Git 與 GitHub

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `"\345\261\213\351\240\202_final.gh"` | 已實測 | [嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器](git/git-harmless.md) |
| `! [rejected]        main -> main (fetch first)` | 已實測 | [push 被拒：rejected（fetch first）](git/git-rejected.md) |
| `Author identity unknown` | 已實測 | [Please tell me who you are／push 會公開 email](git/git-who.md) |
| `Automatic merge failed; fix conflicts and then commit the result.` | 已實測 | [檔案裡出現 <<<<<<< 和 =======](git/git-conflict.md) |
| `CONFLICT (content): Merge conflict in` | 已實測 | [檔案裡出現 <<<<<<< 和 =======](git/git-conflict.md) |
| `CONFLICT (content): Merge conflict in site.gh` | 已實測 | [.gh 衝突：Cannot merge binary files](git/git-conflict-gh.md) |
| `error: failed to push some refs to` | 已實測 | [第一次 push：src refspec main、unrelated histories](git/git-first-push.md) |
| `error: failed to push some refs to` | 已實測 | [push 被拒：rejected（fetch first）](git/git-rejected.md) |
| `error: remote origin already exists.` | 未核對 | [remote: Repository not found（網址或帳號不對）](git/git-repo-not-found.md) |
| `error: src refspec main does not match any` | 已實測 | [第一次 push：src refspec main、unrelated histories](git/git-first-push.md) |
| `error: the branch 'ai-try' is not fully merged` | 已實測 | [branch：先在支線上試](git/git-branch.md) |
| `error: Your local changes to the following files would be overwritten by merge:` | 已實測 | [pull 說 local changes would be overwritten](git/git-overwritten.md) |
| `fatal: detected dubious ownership in repository at` | 未核對 | [detected dubious ownership](git/git-dubious.md) |
| `fatal: refusing to merge unrelated histories` | 已實測 | [第一次 push：src refspec main、unrelated histories](git/git-first-push.md) |
| `fatal: unable to auto-detect email address` | 已實測 | [Please tell me who you are／push 會公開 email](git/git-who.md) |
| `fatal: unsafe repository` | 未核對 | [detected dubious ownership](git/git-dubious.md) |
| `GH001: Large files detected` | 未核對 | [push 被擋：檔案太大（.3dm、影片放哪）](git/git-too-large.md) |
| `GH013` | 未核對 | [密鑰進了 commit 或對話：GH013](git/git-secret.md) |
| `has no upstream branch` | 未核對 | [commit 了 GitHub 看不到：Publish 與 Sync Changes](git/git-publish.md) |
| `hint: Updates were rejected because the remote contains work that you do not` | 已實測 | [push 被拒：rejected（fetch first）](git/git-rejected.md) |
| `index.lock': File exists.` | 已實測 | [index.lock: File exists](git/git-index-lock.md) |
| `LF will be replaced by CRLF the next time Git touches it` | 已實測 | [嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器](git/git-harmless.md) |
| `Permission denied (publickey)` | 未核對 | [remote: Repository not found（網址或帳號不對）](git/git-repo-not-found.md) |
| `Please commit your changes or stash them before you merge.` | 已實測 | [pull 說 local changes would be overwritten](git/git-overwritten.md) |
| `*** Please tell me who you are.` | 已實測 | [Please tell me who you are／push 會公開 email](git/git-who.md) |
| `Push cannot contain secrets` | 未核對 | [密鑰進了 commit 或對話：GH013](git/git-secret.md) |
| `remote: Repository not found` | 未核對 | [remote: Repository not found（網址或帳號不對）](git/git-repo-not-found.md) |
| `To add an exception for this directory, call:` | 未核對 | [detected dubious ownership](git/git-dubious.md) |
| `warning: Cannot merge binary files: site.gh (HEAD vs. b2)` | 已實測 | [.gh 衝突：Cannot merge binary files](git/git-conflict-gh.md) |
| `You have divergent branches` | 已實測 | [You have divergent branches](git/git-divergent.md) |
| `Your branch is ahead of 'origin/main' by 1 commit.` | 未核對 | [commit 了 GitHub 看不到：Publish 與 Sync Changes](git/git-publish.md) |

## 網站發布

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `Branch "x" is not allowed to deploy to github-pages due to environment protection rules.` | 未核對 | [部署失敗：Get Pages site failed 等](pages/pages-actions-failed.md) |
| `Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions` | 未核對 | [部署失敗：Get Pages site failed 等](pages/pages-actions-failed.md) |
| `Resource not accessible by integration` | 未核對 | [部署失敗：Get Pages site failed 等](pages/pages-actions-failed.md) |

## GH Script 與 VS Code

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `Environment "default" is corrupted` | 未核對 | [Python 3 failed initialization／environment is corrupted](gh/gh-init-failed.md) |
| `Error Initializing Python 3` | 未核對 | [Python 3 failed initialization／environment is corrupted](gh/gh-init-failed.md) |
| `is not yet ready or failed initialization` | 未核對 | [Python 3 failed initialization／environment is corrupted](gh/gh-init-failed.md) |
| `ModuleNotFoundError: No module named 'numpy'` | 未核對 | [GH 的 Python 說 No module named 'numpy'](gh/gh-r-pkg.md) |
| `Value cannot be null. (Parameter 'source')` | 未核對 | [Python 3 failed initialization／environment is corrupted](gh/gh-init-failed.md) |

## AI 工具

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `The token '&&' is not a valid statement separator` | 未核對 | [AI 給 bash 指令，我的終端機是 PowerShell](ai/ai-shell.md) |
