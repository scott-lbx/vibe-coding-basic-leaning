---
slug: gh-autocomplete
type: problem
title: VS Code 裡沒有 Rhino 的自動完成
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH20, V12]
priority: P1
related: [gh-link, vsc-settings, vsc-extensions, git-ignore, py-no-module]
---

# VS Code 裡沒有 Rhino 的自動完成

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 編輯器｜import Rhino 那一行有黃線｜框黃線</div>

<div class="shot-todo"><b>②</b>VS Code 編輯器｜設好之後打 RG. 跳出清單｜框補完清單</div>

在 VS Code 打開 `.py`，`import Rhino` 那一行畫黃線；打開 `.cs` 則一堆紅線，打字時沒有任何提示。腳本在 GH 裡照樣能跑。

## 原因

VS Code 不認得 Rhino 的名稱：Python 要有 stubs（只列名稱與型別的目錄檔）才知道有哪些東西 [RH20]；C# 的擴充套件要有 `.csproj`（C# 的專案設定檔）才給補完 [V12]。

## 解法

下面兩案都還沒實測（未驗證）。

=== "Python"

    1. 先在 Rhino 開過一次 ScriptEditor，它會自動在 `%USERPROFILE%\.rhinocode\py39-rh8\site-stubs\rhino3d-<版號>\` 產生 stubs（Rhino 9 的資料夾是 `py313-rh9`，未驗證）[RH20]。
    2. 在 VS Code 按 Ctrl+Shift+P，打 **Preferences: Open User Settings (JSON)**，加入下面這段；放使用者設定，不放 `.vscode/settings.json`，路徑才不會進 Git（見 [使用者設定與工作區設定](../win/vsc-settings.md)）。
    3. 存檔後重開 `.py` 檔，看黃線有沒有消失。
    4. Rhino 更新後資料夾名稱裡的版號會變，要改成新的那個 [RH20]。

    ```json
    {
      "python.analysis.extraPaths": [
        "C:/Users/<你的帳號>/.rhinocode/py39-rh8/site-stubs/rhino3d-<版號>"
      ]
    }
    ```

    PyPI 上的 `Rhino-stubs` 套件停在 Rhino 7，不建議用（未驗證）。

=== "C#"

    1. 裝好 .NET SDK（編譯 C# 的工具組）與 C# Dev Kit 擴充套件（見 [要裝的擴充套件](../win/vsc-extensions.md)）[V12]。
    2. 請 AI 在 repo 裡建一個只給 VS Code 看的 `.csproj`，放在 `.cs` 檔所在的資料夾。
    3. 在這個 `.csproj` 加上 Rhino 與 Grasshopper 的 NuGet（C# 的套件庫）參考，存檔後等 VS Code 載入完。
    4. 在 GH 執行仍然靠 `#load`；`.csproj` 產生的 `bin/`、`obj/` 加進 `.gitignore`（見 [.gitignore](../git/git-ignore.md)）。

## 來源

- [RH20] Applicraft：Rhino Python IDE 設定 — <https://www.applicraft.com/tips/rhinoceros/rhino_pythonide>（單一來源）
- [V12] VS Code Marketplace：C# Dev Kit — <https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit>（官方）
