---
slug: gh-link
type: concept
title: VS Code 和 GH 怎麼接（總覽）
area: gh
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [L2, RH4, RH6, RH9]
priority: P1
related: [gh-path, gh-unchanged, gh-r-pkg, gh-pep723, gh-autocomplete, gh-rhinocode]
---

# VS Code 和 GH 怎麼接（總覽）

**程式碼放 repo 用 VS Code 寫；Script 元件只留載入那幾行，指到同一個檔。**

```mermaid
flowchart LR
  vsc["VS Code<br>寫程式、存檔"]
  subgraph repo["repo 資料夾"]
    cs["src/Helpers.cs"]
    py["src/mymodule.py"]
  end
  csg["GH：C# Script 元件"]
  pyg["GH：Python 3 Script 元件"]
  vsc -->|存檔| cs
  vsc -->|存檔| py
  cs -->|"#load 讀進來"| csg
  py -->|"# env: 加路徑，再 import"| pyg
```

<div class="shot-todo"><b>①</b>C# 與 Python 3 Script 元件的編輯器｜只剩載入那幾行｜框起那幾行</div>

## 說明

| 要接什麼 | C# | Python |
|---|---|---|
| 自己的程式碼 | `#load "絕對路徑"`（[路徑寫法](gh-path.md)） | `# env: 資料夾`＋`import`（[路徑寫法](gh-path.md)） |
| 外部套件 | `#r "nuget: 名稱, 版本"`（NuGet：C# 的套件庫）[RH9] | `#r:`、`#venv:`（[套件](gh-r-pkg.md)）；Rhino 9 另有 [Script Package References](gh-pep723.md) |
| VS Code 自動完成 | 見 [自動完成](gh-autocomplete.md) | 見 [自動完成](gh-autocomplete.md) |
| 從終端機叫 Rhino 跑 | — | [rhinocode](gh-rhinocode.md) |

改程式只動 repo 裡的文字檔，.gh 檔不用跟著改，Git 也看得出每次改了什麼。存檔後 GH 不一定馬上讀到新版，見下面「改了卻沒變」。

=== "C#"

    ```csharp
    #load "C:\gh-projects\my-project\src\Helpers.cs"
    #r "nuget: 名稱, 版本"
    ```

=== "Python"

    ```python
    #! python 3
    # env: C:/gh-projects/my-project/src
    #r: numpy
    import mymodule
    ```

## 常見狀況

- [#load、# env: 找不到檔：路徑寫法](gh-path.md)
- [在 VS Code 改了，GH 結果沒變](gh-unchanged.md)
- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [VS Code 裡沒有 Rhino 的自動完成](gh-autocomplete.md)

## 來源

- [L2] 11 月回顧：長期教學文件建議（`#load` 絕對路徑在 Rhino 8 實測）— 本機草稿
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH6] Rhino Developer：Python Packages — <https://developer.rhino3d.com/guides/rhinopython/python-packages>（官方）
- [RH9] Rhino Developer：Scripting C# — <https://developer.rhino3d.com/guides/scripting/scripting-csharp>（官方）
