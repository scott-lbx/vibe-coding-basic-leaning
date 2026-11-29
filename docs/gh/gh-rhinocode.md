---
slug: gh-rhinocode
type: concept
title: rhinocode：從終端機叫 Rhino 跑腳本
area: gh
rhino: [8]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH8]
priority: P2
related: [gh-link, win-not-found, win-terminal]
---

# rhinocode：從終端機叫 Rhino 跑腳本

**rhinocode 是 Rhino 8 內建的指令，讓終端機叫開著的 Rhino 跑腳本。**

<div class="shot-todo"><b>①</b>Rhino 指令列｜執行 StartScriptServer 後的回應｜框回應文字</div>

<div class="shot-todo"><b>②</b>VS Code 終端機｜rhinocode list 的輸出｜框 Rhino ID</div>

## 說明

| 步驟 | 做什麼 |
|---|---|
| ① 開服務 | 在 Rhino 指令列打 `StartScriptServer`；每次開 Rhino 都要打，不會自動開 [RH8] |
| ② 加 PATH | 把 `%PROGRAMFILES%\Rhino 8\System` 加進 PATH（系統找程式的路徑清單）[RH8] |
| ③ 找 Rhino | 終端機打 `rhinocode list`，列出開著的 Rhino 與它的 ID |
| ④ 跑腳本 | `rhinocode script 路徑.py`；同時開好幾個 Rhino 時，用 `--rhino <ID>` 指定 [RH8] |

在 VS Code 寫完腳本、不想切視窗時用。它跑的是 Rhino 的腳本，不是 GH 的 Script 元件。Rhino 9 的 System 資料夾位置，以及 8、9 並存時的行為，都還沒測過（未驗證）。

```powershell
rhinocode list
rhinocode script C:\gh-projects\my-project\src\test.py
```

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [VS Code 和 GH 怎麼接（總覽）](gh-link.md)

## 來源

- [RH8] Rhino Developer：Rhino Code CLI — <https://developer.rhino3d.com/guides/scripting/advanced-cli>（官方）
