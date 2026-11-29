---
slug: git-secret
type: problem
title: 密鑰進了 commit 或對話：GH013
area: git
rhino: []
errors:
  - "GH013（未驗證）"
  - "Push cannot contain secrets（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G14, L1]
priority: P1
related: [git-ignore, git-still-tracked, git-undo, ai-rules-ignored]
---

# 密鑰進了 commit 或對話：GH013

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜GH013（拋棄式 repo、假 key）｜框路徑行號，unblock 網址標「不要點」</div>

<div class="shot-todo"><b>②</b>VS Code｜push 失敗｜框 Open Git Log</div>

在 VS Code 按 **Sync Changes** 會跳出失敗對話框，按 **Open Git Log** 才看得到完整訊息。訊息裡有 `GH013`、`Push cannot contain secrets` 字樣（未驗證），接著列出密鑰在哪個 commit、哪個檔第幾行 [G14]：

```text
remote:   —— GitHub Personal Access Token ——————————————————————
remote:    locations:
remote:      - commit: 8728dbe67
remote:        path: README.md:4
```

後面還會附一個放行用的網址，**不要點**。

## 原因

GitHub 的 push protection（推送前自動掃密鑰）在你的 commit 裡找到像 API key 的字串，就把整次 push 擋下，個人帳號預設開啟、只管公開 repo [G14]。被擋代表 key 還沒上 GitHub；一旦 push 成功就當作已經外洩 [L1]，貼進 AI 對話的 key 也照這樣處理。

## 解法

1. 不要點訊息裡的放行網址：那是「我確定要推上去」的按鈕，點了選理由，密鑰就能照樣推上 GitHub [G14]。
2. 把 key 從檔案裡刪掉，改放 `.env`，並把 `.env` 寫進 [.gitignore](git-ignore.md)。
3. 訊息只列一個 commit，而且是最新的那個：照下面的指令重做它再 push（key 本來就放在 `.env` 裡才需要第一行）[G14][L1]。
4. 列了好幾個 commit：不要自己改歷史，找人或請 AI 照 [G14] 的步驟協助；key 若已外洩，先到該服務作廢、重發一把。

```powershell
git rm --cached .env
git commit --amend --all --no-edit
git push
```

## 預防

密鑰只放 `.env`，建 repo 第一件事就把 `.env` 寫進 `.gitignore`，私人 repo 不在這道保護範圍內 [G14]。

## 來源

- [G14] GitHub Docs：About push protection — <https://docs.github.com/en/code-security/concepts/secret-security/push-protection>；Working with push protection from the command line — <https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-on-the-command-line>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
