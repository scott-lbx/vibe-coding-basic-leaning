---
title: 錯誤訊息總表
---

# 錯誤訊息總表

錯誤原文的一段字，對應右欄的卡。電腦按 ++ctrl+f++；手機用瀏覽器選單的「在網頁中尋找」。先搜最特別的兩三個字（例如 `fetch first`）；從終端機整行複製時，連續的空格要改成一個。

「原文」欄：**已實測**＝本手冊環境實際出現過的字樣；**未核對**＝依來源或推論寫成，字樣可能略有不同，找不到時改搜關鍵字。

## 終端機與 VS Code

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `'claude' is not recognized as an internal or external command` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `'cp950' codec can't encode` | 未核對 | [中文亂碼與檔案編碼（cp950、UTF-16、Big5）](win/win-encoding.md) |
| `'git' 不是內部或外部命令` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `'irm' is not recognized` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `cannot be loaded because running scripts is disabled on this system` | 未核對 | [腳本執行限制（running scripts is disabled）](win/win-exec-policy.md) |
| `claude : The term 'claude' is not recognized as the name of a cmdlet` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `Claude Code on Windows requires either Git for Windows (for bash) or PowerShell` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `Claude Code on Windows requires git-bash` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `CondaError: Run 'conda init' before 'conda activate'` | 未核對 | [腳本執行限制（running scripts is disabled）](win/win-exec-policy.md) |
| `fatal: not a git repository (or any of the parent directories): .git` | 未核對 | [開錯資料夾（not a git repository）](win/vsc-open-folder.md) |
| `For more information, see about_Execution_Policies` | 未核對 | [腳本執行限制（running scripts is disabled）](win/win-exec-policy.md) |
| `git: command not found` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `Native installation exists but C:\Users\you\.local\bin is not in your PATH.` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `Python was not found` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `The token '&&' is not a valid statement separator` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |
| `UnicodeDecodeError: 'cp950' codec can't decode` | 未核對 | [中文亂碼與檔案編碼（cp950、UTF-16、Big5）](win/win-encoding.md) |
| `which is not on PATH` | 未核對 | [找不到指令（git、python、pip、claude、uv）](win/win-not-found.md) |

## 專案資料夾

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `bad object refs/desktop.ini` | 未核對 | [專案路徑的問題（雲端、中文、過深）](proj/proj-path.md) |
| `Filename too long` | 未核對 | [專案路徑的問題（雲端、中文、過深）](proj/proj-path.md) |

## Python 環境

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `CondaToSNonInteractiveError: Terms of Service have not been accepted` | 未核對 | [conda 與 Miniforge](py/py-conda.md) |
| `error: Microsoft Visual C++ 14.0 or greater is required` | 未核對 | [套件編譯失敗（Microsoft Visual C++ 14.0）](py/py-build-failed.md) |
| `Failed building wheel` | 未核對 | [套件編譯失敗（Microsoft Visual C++ 14.0）](py/py-build-failed.md) |
| `Import "numpy" could not be resolved Pylance(reportMissingImports)` | 未核對 | 終端機、VS Code：[找不到套件（No module named）](py/py-no-module.md) |
| `ModuleNotFoundError: No module named 'numpy'` | 未核對 | 終端機、VS Code：[找不到套件（No module named）](py/py-no-module.md) |

## Git 基礎

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `"\345\261\213\351\240\202_final.gh"` | 已實測 | [無害的警告（CRLF、檔名代碼、黑底編輯器）](git/git-harmless.md) |
| `Author identity unknown` | 已實測 | [Git 身分未設定（Please tell me who you are）](git/git-who.md) |
| `fatal: detected dubious ownership in repository at` | 未核對 | [repo 擁有者不符（dubious ownership）](git/git-dubious.md) |
| `fatal: unable to auto-detect email address` | 已實測 | [Git 身分未設定（Please tell me who you are）](git/git-who.md) |
| `fatal: unsafe repository` | 未核對 | [repo 擁有者不符（dubious ownership）](git/git-dubious.md) |
| `index.lock': File exists.` | 已實測 | [殘留的鎖檔（index.lock）](git/git-index-lock.md) |
| `LF will be replaced by CRLF the next time Git touches it` | 已實測 | [無害的警告（CRLF、檔名代碼、黑底編輯器）](git/git-harmless.md) |
| `*** Please tell me who you are.` | 已實測 | [Git 身分未設定（Please tell me who you are）](git/git-who.md) |
| `To add an exception for this directory, call:` | 未核對 | [repo 擁有者不符（dubious ownership）](git/git-dubious.md) |

## GitHub 同步

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `! [rejected]        main -> main (fetch first)` | 已實測 | 之後的 push：[push 被拒（rejected、fetch first）](github/git-rejected.md) |
| `! [rejected] main -> main (non-fast-forward)` | 已實測 | 之後的 push：[push 被拒（rejected、fetch first）](github/git-rejected.md) |
| `error: failed to push some refs to` | 已實測 | 第一次 push：[第一次 push 失敗（src refspec、unrelated histories）](github/git-first-push.md) |
| `error: failed to push some refs to` | 已實測 | 之後的 push：[push 被拒（rejected、fetch first）](github/git-rejected.md) |
| `error: No such remote 'origin'` | 已實測 | 設定 remote 時：[遠端 repo（remote）](github/github-remote.md) |
| `error: remote origin already exists.` | 未核對 | push、clone 時：[找不到遠端 repo（Repository not found）](github/git-repo-not-found.md) |
| `error: remote origin already exists.` | 已實測 | 設定 remote 時：[遠端 repo（remote）](github/github-remote.md) |
| `error: src refspec main does not match any` | 已實測 | 第一次 push：[第一次 push 失敗（src refspec、unrelated histories）](github/git-first-push.md) |
| `error: Your local changes to the following files would be overwritten by merge:` | 已實測 | pull 時：[pull 前沒存的修改（would be overwritten）](github/git-overwritten.md) |
| `fatal: Could not read from remote repository.` | 已實測 | 設定 remote 時：[遠端 repo（remote）](github/github-remote.md) |
| `fatal: destination path 'site-copy' already exists and is not an empty directory.` | 已實測 | [複製 repo（clone）](github/github-clone.md) |
| `fatal: refusing to merge unrelated histories` | 已實測 | 第一次 push：[第一次 push 失敗（src refspec、unrelated histories）](github/git-first-push.md) |
| `fatal: tag 'v1.0' already exists` | 已實測 | [版本標籤（tag）](github/git-tag.md) |
| `fatal: The current branch main has no upstream branch.` | 已實測 | [上傳 commit（push）](github/github-push.md) |
| `GH001: Large files detected` | 未核對 | [push 被擋的大檔案（.3dm、影片）](github/git-too-large.md) |
| `GH013` | 未核對 | [commit 裡的密鑰（GH013）](github/git-secret.md) |
| `has no upstream branch` | 未核對 | [GitHub 上看不到 commit（Publish、Sync Changes）](github/git-publish.md) |
| `hint: Updates were rejected because the remote contains work that you do not` | 已實測 | 之後的 push：[push 被拒（rejected、fetch first）](github/git-rejected.md) |
| `Permission denied (publickey)` | 未核對 | push、clone 時：[找不到遠端 repo（Repository not found）](github/git-repo-not-found.md) |
| `Please commit your changes or stash them before you merge.` | 已實測 | pull 時：[pull 前沒存的修改（would be overwritten）](github/git-overwritten.md) |
| `Push cannot contain secrets` | 未核對 | [commit 裡的密鑰（GH013）](github/git-secret.md) |
| `remote: Repository not found` | 未核對 | push、clone 時：[找不到遠端 repo（Repository not found）](github/git-repo-not-found.md) |
| `You have divergent branches` | 已實測 | [分岔的 branch（divergent branches）](github/git-divergent.md) |
| `Your branch and 'origin/main' have diverged,` | 已實測 | [下載更新（fetch、pull）](github/github-pull.md) |
| `Your branch is ahead of 'origin/main' by 1 commit.` | 未核對 | [GitHub 上看不到 commit（Publish、Sync Changes）](github/git-publish.md) |
| `Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.` | 已實測 | [下載更新（fetch、pull）](github/github-pull.md) |

## 分支與協作

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `CONFLICT (content): Merge conflict in` | 已實測 | cherry-pick 時：[挑選單一 commit（cherry-pick）](branch/git-cherry-pick.md) |
| `error: could not apply` | 已實測 | cherry-pick 時：[挑選單一 commit（cherry-pick）](branch/git-cherry-pick.md) |
| `error: the branch 'ai-try' is not fully merged` | 已實測 | [分支（branch）](branch/git-branch.md) |
| `error: Your local changes to the following files would be overwritten by checkout:` | 已實測 | [暫存修改（stash）](branch/git-stash.md) |
| `fatal: '../a-ai' contains modified or untracked files, use --force to delete it` | 已實測 | [多個工作資料夾（worktree）](branch/git-worktree.md) |
| `fatal: 'main' is already used by worktree at` | 已實測 | [多個工作資料夾（worktree）](branch/git-worktree.md) |
| `HEAD detached at` | 未核對 | [左下只剩代號的 detached 狀態](branch/git-detached.md) |
| `Please commit your changes or stash them before you switch branches.` | 已實測 | [暫存修改（stash）](branch/git-stash.md) |

## 網站發布

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `Branch "x" is not allowed to deploy to github-pages due to environment protection rules.` | 未核對 | [部署失敗（Get Pages site failed）](pages/pages-actions-failed.md) |
| `Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions` | 未核對 | [部署失敗（Get Pages site failed）](pages/pages-actions-failed.md) |
| `Resource not accessible by integration` | 未核對 | [部署失敗（Get Pages site failed）](pages/pages-actions-failed.md) |

## GH Script 元件

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `Environment "default" is corrupted` | 未核對 | [Python 3 初始化失敗（failed initialization）](gh/gh-init-failed.md) |
| `Error Initializing Python 3` | 未核對 | [Python 3 初始化失敗（failed initialization）](gh/gh-init-failed.md) |
| `is not yet ready or failed initialization` | 未核對 | [Python 3 初始化失敗（failed initialization）](gh/gh-init-failed.md) |
| `ModuleNotFoundError: No module named 'numpy'` | 未核對 | GH 的 Script 元件：[GH 的 Python 套件（No module named 'numpy'）](gh/gh-r-pkg.md) |
| `Value cannot be null. (Parameter 'source')` | 未核對 | [Python 3 初始化失敗（failed initialization）](gh/gh-init-failed.md) |

## AI 工具

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `The token '&&' is not a valid statement separator` | 未核對 | [bash 指令與 PowerShell](ai/ai-shell.md) |

## Git 衝突處理

| 錯誤原文 | 原文 | 卡片 |
|---|---|---|
| `Automatic merge failed; fix conflicts and then commit the result.` | 已實測 | merge、pull 時：[文字檔衝突（<<<<<<< 與 =======）](conflict/git-conflict.md) |
| `CONFLICT (content): Merge conflict in` | 已實測 | rebase 時：[rebase 衝突的處理（continue、skip、abort）](conflict/conflict-rebase.md) |
| `CONFLICT (content): Merge conflict in` | 已實測 | stash pop 時：[stash 的衝突（stash pop）](conflict/conflict-stash.md) |
| `CONFLICT (content): Merge conflict in` | 已實測 | merge、pull 時：[文字檔衝突（<<<<<<< 與 =======）](conflict/git-conflict.md) |
| `CONFLICT (content): Merge conflict in site.gh` | 已實測 | .gh 檔：[.gh 檔衝突（Cannot merge binary files）](conflict/git-conflict-gh.md) |
| `error: could not apply` | 已實測 | rebase 時：[rebase 衝突的處理（continue、skip、abort）](conflict/conflict-rebase.md) |
| `error: Your local changes to the following files would be overwritten by merge:` | 已實測 | stash pop 時：[stash 的衝突（stash pop）](conflict/conflict-stash.md) |
| `mark them as resolved using git add` | 已實測 | rebase 時：[rebase 衝突的處理（continue、skip、abort）](conflict/conflict-rebase.md) |
| `The stash entry is kept in case you need it again.` | 已實測 | stash pop 時：[stash 的衝突（stash pop）](conflict/conflict-stash.md) |
| `warning: Cannot merge binary files: site.gh (HEAD vs. b2)` | 已實測 | .gh 檔：[.gh 檔衝突（Cannot merge binary files）](conflict/git-conflict-gh.md) |
| `You are currently rebasing` | 已實測 | rebase 時：[rebase 衝突的處理（continue、skip、abort）](conflict/conflict-rebase.md) |
| `You must edit all merge conflicts and then` | 已實測 | rebase 時：[rebase 衝突的處理（continue、skip、abort）](conflict/conflict-rebase.md) |
