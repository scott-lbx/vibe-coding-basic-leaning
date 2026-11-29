---
slug: gh-runtime
type: concept
title: Rhino 8 與 9 的 Script 執行環境不一樣
area: gh
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH1, RH17, RH28]
priority: P1
related: [gh-script, gh-r-pkg, gh-pep723, gh-init-failed, ai-rhino-version, py-three]
---

# Rhino 8 與 9 的 Script 執行環境不一樣

**Rhino 8 用 Python 3.9、Rhino 9 用 3.13，兩邊的套件不共用。**

<div class="shot-todo"><b>①</b>Rhino 8 與 Rhino 9 的 ScriptEditor 並排｜各自印出 sys.version｜框版本號</div>

<div class="shot-todo"><b>②</b>檔案總管開 .rhinocode｜兩個執行環境資料夾｜框 py39-rh8 與 py313-rh9（使用者名稱遮蔽）</div>

## 說明

| | Rhino 8 | Rhino 9 |
|---|---|---|
| Python 3 | 3.9 [RH1] | 3.13 [RH1] |
| .NET（C# 用的執行平台） | （未驗證） | .NET 10 [RH1] |
| 套件裝在 | `%USERPROFILE%\.rhinocode\py39-rh8`（資料夾名未驗證） | `%USERPROFILE%\.rhinocode\py313-rh9`（資料夾名未驗證） |
| Windows | Windows 10、11 | 只支援 Windows 11 [RH28] |

執行環境（Rhino 內建的 Python）跟著 Rhino 走，Rhino 8 裝過的套件到 9 要重裝。3.9 已停止支援，新版套件可能裝不起來 [RH17]。**Windows 10 只能用 Rhino 8。**

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [Python 3 failed initialization／environment is corrupted](gh-init-failed.md)
- [Rhino 9 的 Script Package References（PEP 723）](gh-pep723.md)
- [AI 不知道我用哪版 Rhino](../ai/ai-rhino-version.md)
- [三個 Python，與 venv、uv、conda 怎麼選](../py/py-three.md)

## 來源

- [RH1] Rhino Developer：What's New in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
- [RH17] McNeel 論壇：Rhino WIP Feature: Python 3.13 — <https://discourse.mcneel.com/t/rhino-wip-feature-python-3-13/205209>（單一來源）
- [RH28] Rhino 9 System Requirements — <https://www.rhino3d.com/9/system-requirements>（官方）
