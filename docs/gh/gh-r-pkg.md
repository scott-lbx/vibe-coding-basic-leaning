---
slug: gh-r-pkg
type: problem
title: GH 的 Python 說 No module named 'numpy'
area: gh
rhino: [8, 9]
errors:
  - "ModuleNotFoundError: No module named 'numpy'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH2, RH3, RH4, RH5]
priority: P1
related: [gh-runtime, gh-pep723, py-three, py-build-failed, py-no-module]
---

# GH 的 Python 說 No module named 'numpy'

## 你會看到

<div class="shot-todo"><b>①</b>Python 3 Script 元件｜紅色氣泡 ModuleNotFoundError｜框氣泡訊息</div>

<div class="shot-todo"><b>②</b>Python 3 Script 元件的編輯器｜加上 #r: numpy｜框那一行</div>

```text
ModuleNotFoundError: No module named 'numpy'
```

## 原因

Rhino 用的是自己內建的 Python，你在系統 Python 或 VS Code 的 `.venv`（專案專用的 Python 環境）裝的套件，它看不到（見 [三個 Python](../py/py-three.md)）。

## 解法

1. 雙擊元件打開編輯器，在最上面 `#! python 3` 下一行加 `#r: numpy`（官方另一種寫法是 `#requirements: numpy`）[RH4]。
2. 要好幾個套件就用逗號隔開寫在同一行 [RH2]；指定版本照 pip 的寫法 `套件名==版本`（未驗證）。
3. 回 GH 重算，第一次執行會自動用 pip 從網路下載安裝，要等一下。
4. 安裝時出現編譯失敗，看 [Failed building wheel](../py/py-build-failed.md)；Rhino 8 裝不到新版套件，看 [執行環境](gh-runtime.md)。

```python
#! python 3
#r: numpy, scipy
```

`#r:` 與 `# r:`（多一個空格）兩種寫法是否都接受，還沒測過（未驗證）；先照官方寫 `#r:`。

## 預防

不同腳本要不同版本的同一個套件時，可加 `#venv: 名稱` 分開放；它只是在 Rhino 的執行環境裡另開一個 site-envs 資料夾，不是標準的 venv，同一個 Rhino 裡仍可能互相衝突 [RH5]。

## 來源

- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH3] Rhino Developer：Python 3 in Rhino — <https://developer.rhino3d.com/guides/rhinopython/python-3-in-rhino>（官方）
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH5] Rhino Developer：Python Virtual Environments — <https://developer.rhino3d.com/guides/scripting/advanced-pyvenvs>（官方）
