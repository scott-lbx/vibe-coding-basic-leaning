---
slug: py-three
type: concept
title: 三個 Python，與 venv、uv、conda 怎麼選
area: py
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH7, RH1, W6, W8, W15]
priority: P1
related: [py-uv, py-conda, py-no-module, gh-runtime, gh-r-pkg, win-not-found]
---

# 三個 Python，與 venv、uv、conda 怎麼選

**電腦裡通常有三個 Python，各有自己的套件，裝在一邊、另一邊看不到。**

```mermaid
flowchart LR
  subgraph S["系統 Python"]
    S1["python.exe"] --- S2["系統的套件"]
  end
  subgraph V["專案 .venv"]
    V1[".venv\Scripts\python.exe"] --- V2["這個專案的套件"]
  end
  subgraph R["Rhino 內建 Python"]
    R1["%USERPROFILE%\.rhinocode"] --- R2["Rhino 自己裝的套件"]
  end
```

<div class="shot-todo"><b>①</b>終端機｜執行 <code>where.exe python</code>｜框各行路徑（遮蔽使用者名稱）</div>

## 說明

在 .venv（專案專用的套件箱）裝了 numpy，Rhino 裡還是沒有；Rhino 的套件要另外裝 [RH7]。專案的套件用下表其中一種工具管。

| 名稱 | 是什麼 | 什麼情況用 |
|---|---|---|
| venv＋pip | Python 內建的做法：`py -m venv .venv` 建箱，啟用後用 `python -m pip install` 裝套件 [W8] | 照舊教學、作業指定用 pip |
| uv | 一個工具管 Python 版本、.venv 與套件清單 | 自己開新專案，見 [用 uv 開新專案](py-uv.md) |
| conda（Miniforge） | 另一套環境管理，能裝非 Python 的函式庫 | pip 裝不起來的套件（例如 GDAL）才考慮（未驗證） |
| requirements.txt | venv＋pip 的套件清單（套件==版本） | 換電腦時 `python -m pip install -r requirements.txt` 重裝 |

venv＋pip：

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

裝 Python 本身用 Python install manager（Python 官方的安裝與切換版本工具）[W6][W15]：

| 項目 | 內容 |
|---|---|
| 從哪裝 | Microsoft Store，或 `winget install 9NQ7512CXL7T` |
| 裝之前 | 先移除舊的 Python launcher，兩者都用 `py` 指令 |
| 系統 | 只支援 Windows 10、Server 2022 以上 |
| 版本 | 預設裝最新版，不一定和 Rhino 9 的 3.13 相同 [RH1]；要用 uv 或 PEP 723 測給 Rhino 9 用的程式碼，就釘 3.13（未驗證） |
| 常用指令 | `py list` 看已裝版本，`py install 3.13` 加裝別版 [W6] |
| 舊安裝程式 | Python 3.16 起不再提供 [W15] |

Python install manager：

```powershell
winget install 9NQ7512CXL7T
py list
py install 3.13
```

## 常見狀況

- [裝了套件還是黃線或 No module named](py-no-module.md)
- [Microsoft Visual C++ 14.0 or greater is required／Failed building wheel](py-build-failed.md)
- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [GH 的 Python 說 No module named 'numpy'](../gh/gh-r-pkg.md)
- [conda 與 Miniforge：(base)、服務條款錯誤](py-conda.md)

## 來源

- [RH7] Rhino Developer：Language Initialization — <https://developer.rhino3d.com/guides/scripting/advanced-langinit>（官方）
- [RH1] Rhino Developer：What's new in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
- [W6] Python Docs：Using Python on Windows — <https://docs.python.org/3/using/windows.html>（官方）
- [W8] Python Packaging User Guide：Install packages in a virtual environment using pip and venv — <https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments>（官方）
- [W15] Python.org：Python install manager 26.2 — <https://www.python.org/downloads/release/pymanager-262/>（官方）
