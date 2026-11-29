---
slug: win-exec-policy
type: problem
title: running scripts is disabled（venv、conda 啟用失敗）
area: win
rhino: []
errors:
  - "cannot be loaded because running scripts is disabled on this system"
  - "For more information, see about_Execution_Policies"
  - "CondaError: Run 'conda init' before 'conda activate'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W1, W12, A8]
priority: P1
related: [win-terminal, win-not-found, py-three, py-conda]
---

# running scripts is disabled（venv、conda 啟用失敗）

## 你會看到

<div class="shot-todo"><b>①</b>PowerShell｜執行 Activate.ps1｜框紅字錯誤</div>

在 PowerShell 啟用 venv（虛擬環境，專案專用的套件箱）時，會出現一大段紅字：

```text
... cannot be loaded because running scripts is disabled on this system. For more information, see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.
```

用 conda 時則是：

```text
CondaError: Run 'conda init' before 'conda activate'
```

中文版 Windows 會顯示對應的中文訊息（原文待實測補）。

## 原因

Windows 電腦上 PowerShell 的預設執行原則（決定能不能跑腳本檔的規則）是 `Restricted`，任何腳本檔與設定檔都不執行。啟用 venv 的 `Activate.ps1`、conda 初始化寫進的 PowerShell 設定檔都是腳本檔，conda 的錯誤多半也是因此而來 [W12]。

## 解法

1. 在 PowerShell 終端機貼下面第一行，只改你自己這個帳號（`CurrentUser`）的設定；官方說要改全機（`LocalMachine`）才需要以系統管理員執行。
2. 再打第二行 `Get-ExecutionPolicy -List`，看到 `CurrentUser` 那一列變成 `RemoteSigned` 就改好了。
3. 關掉終端機重開，再啟用一次 venv（`.venv\Scripts\Activate.ps1`）或 `conda activate`。
4. 還是被擋：PowerShell 7（`pwsh`）和 Windows 內建的 PowerShell 設定分開存，要在你用的那一個裡再跑一次；若訊息說被 Group Policy（學校或公司統一管理的設定）蓋過，就請管理電腦的人處理。

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Get-ExecutionPolicy -List
```

`RemoteSigned` 的意思是：自己電腦上的腳本可以跑，從網路下載的腳本要有數位簽章才跑。不想改設定，也可以先改用 cmd 終端機啟用 venv（未驗證）。

## 預防

新電腦裝好 Python 或 conda 後，先跑一次上面兩行。

## 來源

- [W1] Microsoft Learn：Set-ExecutionPolicy — <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy?view=powershell-7.6>（官方）
- [W12] conda issue #15762 — <https://github.com/conda/conda/issues/15762>（單一來源）
- [A8] Claude Code：Troubleshoot installation（錯誤原文範例）— <https://code.claude.com/docs/en/troubleshoot-install>（官方）
