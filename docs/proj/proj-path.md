---
slug: proj-path
type: problem
title: 專案放雲端、中文或太深的路徑就出怪事
area: proj
rhino: [9]
errors:
  - "bad object refs/desktop.ini（未驗證）"
  - "Filename too long（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G1, G24, W14, RH14, L1, L3]
priority: P1
related: [proj-layout, gh-init-failed, win-zh-username]
---

# 專案放雲端、中文或太深的路徑就出怪事

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜git 指令失敗｜框 <code>bad object refs/desktop.ini</code></div>

<div class="shot-todo"><b>②</b>檔案總管 .venv 右鍵 &gt; 內容｜內容視窗開著｜框檔案數量</div>

專案放在 Google 雲端硬碟或 OneDrive 裡，Git 指令突然失敗、同步一直轉不停，或 Rhino Python 起不來。Git 可能出現（整行原文未驗證）：

```text
bad object refs/desktop.ini
```

路徑太深時可能出現（未驗證）：

```text
Filename too long
```

## 原因

雲端同步會一個檔一個檔同步 `.git`（Git 存歷史的隱藏資料夾）和 `.venv`（Python 環境，一建就上萬個小檔 [W14]），可能塞進 `desktop.ini` 或把 repo 弄壞，Git 官方 FAQ 也說不要這樣放 [G1][G24]。「文件」「桌面」常被 OneDrive 同步（依每台電腦設定，未驗證），路徑有中文或太深也可能讓工具出錯（未驗證）。

## 解法

1. 在 C 槽建一個 `C:\gh-projects\` 資料夾，專案用英文名稱放在底下，例如 `C:\gh-projects\my-project\`。
2. 還沒出錯：把整個專案資料夾搬到這裡 [L3]；已經出現 `desktop.ini` 錯誤：從 GitHub 重新 clone（把 repo 整個抓到本機）到這裡，再把還沒 push 的檔手動複製過來 [G24]。
3. 使用者資料夾被 OneDrive 重新導向時，Rhino Python 也可能起不來，照 [Python 3 failed initialization](../gh/gh-init-failed.md) 處理（未驗證）[RH14]。
4. 出現 `Filename too long`：在專案資料夾的終端機打下面這行，讓 Git 接受長路徑（未驗證）。

```powershell
git config core.longpaths true
```

## 預防

一開始就把專案放在 `C:\gh-projects\英文名稱\`，備份靠 push 到 GitHub。

## 來源

- [G1] Git：gitfaq — <https://git-scm.com/docs/gitfaq>（官方）
- [G24] Stack Overflow：git bad object desktop.ini — <https://stackoverflow.com/questions/74754620/git-bad-object-desktop-ini>（單一來源）
- [W14] Python Discourse：venvs silently install 25,000 files — <https://discuss.python.org/t/venvs-silently-install-25-000-files-a-real-problem-for-users-on-google-drive/106492>（單一來源）
- [RH14] McNeel 論壇：Python3/C# failing in Rhino 9 Beta — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源）
- [L1] Git 章草稿（repo 不要放在雲端同步資料夾）— 本機草稿
- [L3] 1110 AI 工具與專案開工教學大綱（專案在雲端同步資料夾就搬出來）— 本機草稿（課程）
