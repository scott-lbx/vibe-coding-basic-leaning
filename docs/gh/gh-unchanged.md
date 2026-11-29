---
slug: gh-unchanged
type: problem
title: 在 VS Code 改了，GH 結果沒變
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [V8, RH2, RH3, RH10]
priority: P1
related: [gh-link, gh-path, vsc-settings]
---

# 在 VS Code 改了，GH 結果沒變

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 分頁｜檔案改了還沒存｜框分頁標題上的圓點</div>

<div class="shot-todo"><b>②</b>ScriptEditor 的 Tools 選單｜展開｜框 Reload Python 3 (CPython) Engine</div>

<div class="shot-todo"><b>③</b>C# Script 元件右鍵選單｜展開｜框 Discard Cache</div>

在 VS Code 改了 `.py` 或 `.cs`，回 GH 重算，結果還是舊的，也沒有錯誤。

## 原因

檔案還沒存，GH 讀到的是硬碟上的舊檔；或已經存了，但 Rhino 還在用記憶裡的舊版本：Python 會快取（暫存起來重複用）已 import 的模組，C# 元件會快取編譯好的結果。

## 解法

1. 看 VS Code 分頁標題：有圓點就是還沒存，按 Ctrl+S；之後可打開 **File** > **Auto Save** 自動存檔 [V8]。
2. Python：在 ScriptEditor（雙擊元件開的編輯器）點 **Tools** > **Reload Python 3 (CPython) Engine** 再回 GH 重算 [RH3]；元件是否因此重讀模組（未驗證），不行就請 AI 加一行 `importlib.reload(模組)`。
3. C#：在 C# Script 元件上按右鍵選 **Discard Cache**，強制重新編譯 [RH10]；只改外部 `.cs` 時是否一定要這一步，還沒測過（未驗證）。
4. 還是沒變：確認 `#load`、`# env:` 指到的就是你正在改的那個檔（見 [路徑寫法](gh-path.md)）。

## 預防

打開 VS Code 的 **Auto Save**，改完一律先看分頁上有沒有圓點。

## 來源

- [V8] VS Code：Basic Editing（Save／Auto Save）— <https://code.visualstudio.com/docs/editing/codebasics>（官方）
- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH3] Rhino Developer：Python 3 in Rhino — <https://developer.rhino3d.com/guides/rhinopython/python-3-in-rhino>（官方）
- [RH10] Rhino Developer：Grasshopper C# Script Component — <https://developer.rhino3d.com/guides/scripting/scripting-gh-csharp>（官方）
