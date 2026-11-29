---
slug: py-no-module
type: problem
title: 裝了套件還是黃線或 No module named
area: py
rhino: []
errors:
  - 'Import "numpy" could not be resolved Pylance(reportMissingImports)'
  - "ModuleNotFoundError: No module named 'numpy'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W9, V10]
priority: P1
related: [py-three, py-uv, gh-r-pkg, win-not-found, win-exec-policy]
---

# 裝了套件還是黃線或 No module named

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 編輯器｜<code>import numpy</code> 有黃色波浪線｜框滑鼠移上去的提示</div>

<div class="shot-todo"><b>②</b>Python: Select Interpreter 清單｜展開中｜框 .venv 那一項</div>

編輯器的提示，或執行時終端機的錯誤：

```text
Import "numpy" could not be resolved Pylance(reportMissingImports)
ModuleNotFoundError: No module named 'numpy'
```

錯誤若出現在 GH 的 Script 元件裡，是另一回事，請看 [GH 的 Python 說 No module named 'numpy'](../gh/gh-r-pkg.md)。

## 原因

套件裝進 A 環境，VS Code 的 Pylance（VS Code 檢查程式的工具）或終端機用的卻是 B 環境 [W9]。最常見的是 VS Code 選的 interpreter（執行程式用的那個 Python）不是專案的 .venv。

## 解法

1. 看 VS Code 狀態列右下的 Python 版本與環境名稱，再在終端機打 `where.exe python`，比對兩邊是不是同一個 .venv。
2. 不一樣就點狀態列右下的版本號（或執行 **Python: Select Interpreter**），選 .venv 那一項 [V10]。
3. 清單裡沒有 .venv：選 **Enter interpreter path**，指到 `.venv\Scripts\python.exe`。
4. 在同一個 .venv 裡重裝套件：uv 專案用 `uv add`，venv 專案先啟用 .venv 再用 `python -m pip install`。

```powershell
where.exe python
```

uv 專案：

```powershell
uv add numpy
```

venv 專案（啟用被擋時看 [running scripts is disabled](../win/win-exec-policy.md)）：

```powershell
.venv\Scripts\activate
python -m pip install numpy
```

## 預防

一個專案只用一個 .venv，開專案資料夾後先確認狀態列右下顯示的是它。

## 來源

- [W9] Pylance：Unresolved imports — <https://github.com/microsoft/pylance-release/blob/main/docs/howto/unresolved-imports.md>（官方）
- [V10] VS Code：Python environments — <https://code.visualstudio.com/docs/python/environments>（官方）
