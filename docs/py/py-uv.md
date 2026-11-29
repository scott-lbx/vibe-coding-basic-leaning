---
slug: py-uv
type: concept
title: 用 uv 開新專案
area: py
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W10]
priority: P1
related: [py-three, py-no-module, git-ignore, win-not-found, gh-pep723]
---

# 用 uv 開新專案

**uv 開新專案只要三步：`uv init` 建專案、`uv add` 加套件、`uv run` 執行。**

<div class="shot-todo"><b>①</b>VS Code 終端機｜依序執行 <code>uv init</code>、<code>uv add numpy</code>、<code>uv run 檔名.py</code>｜標 ①②③</div>

<div class="shot-todo"><b>②</b>VS Code Explorer｜三步做完｜框 pyproject.toml、uv.lock、.venv</div>

## 說明

uv 一個工具管 Python 版本、.venv（專案專用的套件箱）與套件清單 [W10]。在 VS Code 終端機（PowerShell）依序輸入下面三行；換電腦時打 `uv sync` 裝回同一套。

```powershell
uv init
uv add numpy
uv run 你的程式.py
```

| 步驟 | 做什麼 |
|---|---|
| ① `uv init` | 把目前資料夾變成 uv 專案，產生 pyproject.toml、.gitignore 等專案檔 |
| ② `uv add 套件名` | 把套件寫進 pyproject.toml，同時更新 uv.lock 與 .venv |
| ③ `uv run 檔名.py` | 用這個專案的 .venv 執行你寫的 .py 檔（檔名換成自己的） |

第一次執行 `uv run`、`uv sync`、`uv lock` 這類專案指令時，uv 才會建 .venv 與 uv.lock [W10]。還沒裝 uv：

```powershell
winget install --id=astral-sh.uv -e
```

| 做完後多出的檔案 | 是什麼 | 進 Git 嗎 |
|---|---|---|
| pyproject.toml | 專案設定與套件清單（你要的套件） | 進 |
| uv.lock | 鎖定檔（每個套件實際裝的版本） | 進 |
| .venv | 套件真正裝在這裡，可隨時重建 | 不進 |

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [裝了套件還是黃線或 No module named](py-no-module.md)
- [.gitignore：什麼進 Git、什麼不進](../git/git-ignore.md)
- [Rhino 9 的 Script Package References（PEP 723）](../gh/gh-pep723.md)

## 來源

- [W10] uv Docs：Working on projects；Project structure — <https://docs.astral.sh/uv/guides/projects>、<https://docs.astral.sh/uv/concepts/projects/layout>（官方）
