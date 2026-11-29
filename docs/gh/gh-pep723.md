---
slug: gh-pep723
type: concept
title: Rhino 9 的 Script Package References（PEP 723）
area: gh
rhino: [9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH30]
priority: P1
related: [gh-r-pkg, gh-runtime, gh-link, py-uv]
---

# Rhino 9 的 Script Package References（PEP 723）

**Rhino 9 讀得懂 PEP 723 套件清單，同一個 .py 在 Rhino 外也能用 uv 跑。**

<div class="shot-todo"><b>①</b>Rhino 9 Python 3 Script 元件的編輯器｜開頭有 PEP 723 區塊｜框整個區塊</div>

<div class="shot-todo"><b>②</b>VS Code 終端機｜uv run 同一個檔｜框輸出</div>

## 說明

PEP 723（腳本開頭列套件的官方格式）用 `# ///` 包起來。Rhino 9 只讀其中的 `dependencies` 欄並自動安裝，其他欄位不理 [RH30]；官方頁只標 Rhino 9，Rhino 8 能不能用（未驗證）。

```python
# /// script
# dependencies = ["numpy"]
# ///
```

在 Rhino 外用 [uv](../py/py-uv.md) 跑同一個檔（未驗證）：

```powershell
uv add --script 檔名.py numpy
uv run 檔名.py
```

`#r` 另有幾種來源 [RH30]：

| 寫法 | 用途 |
|---|---|
| `#r "pip: --editable 路徑"` | 從自己開發中的資料夾就地安裝 |
| `#r "pip: git+網址"` | 直接從 Git 網址裝 |
| `#r "yak: 名稱, 版本"` | 從 Rhino 的套件庫（yak）裝 |

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [Rhino 8 與 9 的 Script 執行環境不一樣](gh-runtime.md)
- [用 uv 開新專案](../py/py-uv.md)

## 來源

- [RH30] Rhino Developer：Script Package References — <https://developer.rhino3d.com/guides/scripting/advanced-packages>（官方）
