---
slug: py-conda
type: concept
title: conda 與 Miniforge：(base)、服務條款錯誤
area: py
rhino: []
errors:
  - "CondaToSNonInteractiveError: Terms of Service have not been accepted（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W11, W13, W16]
priority: P2
related: [py-three, win-exec-policy, win-zh-username]
---

# conda 與 Miniforge：(base)、服務條款錯誤

**要用 conda 就裝 Miniforge；(base) 和服務條款錯誤各一個指令解決。**

<div class="shot-todo"><b>①</b>終端機｜剛開啟｜框提示字元前的 (base)</div>

<div class="shot-todo"><b>②</b>終端機｜出現 CondaToSNonInteractiveError｜框錯誤行</div>

## 說明

conda（另一套環境管理）能裝非 Python 的函式庫，環境和 Rhino 的 Python 不相通。Miniforge 是免費發行版，預設連 conda-forge，免商業授權 [W11]。

| 你看到 | 原因 | 怎麼辦 |
|---|---|---|
| 每個終端機前面都有 `(base)` | conda 預設一開終端機就啟用 base（conda 的預設環境），套件容易誤裝進去 | 執行下方第一個指令，開新終端機生效；舊名 `auto_activate_base` 仍可用 [W13] |
| `CondaToSNonInteractiveError: Terms of Service have not been accepted`（原文未驗證） | 用到 Anaconda 的頻道，還沒接受服務條款 | 執行下方第二個指令 [W16] |

```powershell
conda config --set auto_activate false
```

```powershell
conda tos accept
```

## 常見狀況

- [running scripts is disabled（venv、conda 啟用失敗）](../win/win-exec-policy.md)
- [使用者名稱是中文，Rhino Python 或 conda 起不來](../win/win-zh-username.md)
- [三個 Python，與 venv、uv、conda 怎麼選](py-three.md)

## 來源

- [W11] Anaconda：Legal；conda-forge：Miniforge — <https://www.anaconda.com/legal>、<https://github.com/conda-forge/miniforge>（官方）
- [W13] conda Docs：Configuration — <https://docs.conda.io/projects/conda/en/latest/configuration.html>（官方）
- [W16] Anaconda Docs：Terms of Service plugin — <https://www.anaconda.com/docs/getting-started/tos-plugin>（官方）
