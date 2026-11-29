---
slug: gh-path
type: problem
title: "#load、# env: 找不到檔：路徑寫法"
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L2, RH4, RH6]
priority: P1
related: [gh-link, gh-unchanged, proj-path, gh-script-errors]
---

# #load、# env: 找不到檔：路徑寫法

## 你會看到

<div class="shot-todo"><b>①</b>C# Script 元件｜#load 用相對路徑失敗｜框錯誤氣泡</div>

<div class="shot-todo"><b>②</b>Python 3 Script 元件｜# env: 用絕對路徑、import 成功｜框這兩行</div>

元件變紅，氣泡說找不到檔案；Python 則可能是 `No module named` 加上你的模組名稱（原文待實測補，未驗證）。

## 原因

GH 元件裡的腳本不是一個檔，沒有「自己所在的資料夾」可以當相對路徑的起點，所以 `#load "..\src\Helpers.cs"` 這種寫法找不到檔（Rhino 8 實測 [L2]，Rhino 9 未驗證）。`# env:` 也一樣，要寫完整路徑。

## 解法

1. 在檔案總管打開 repo 裡放程式的資料夾，點一下上方路徑列，按 Ctrl+C 複製完整路徑。
2. C#：把 `#load` 改成「完整路徑＋檔名」，前後加雙引號。
3. Python：`# env:` 後面貼資料夾路徑，把 `\` 改成 `/`（官方範例的寫法 [RH4]），下一行再 `import` 模組。
4. 回 GH 讓元件重算；搬了 repo 資料夾，這些路徑要全部重寫。

=== "C#"

    ```csharp
    #load "C:\gh-projects\my-project\src\Helpers.cs"
    ```

=== "Python"

    ```python
    #! python 3
    # env: C:/gh-projects/my-project/src
    import mymodule
    ```

路徑有中文或空格時能不能用，還沒測過（未驗證）。

## 預防

專案一開始就放在 `C:\gh-projects\英文名稱\`，之後不搬（見 [專案放雲端、中文或太深的路徑就出怪事](../proj/proj-path.md)）。

## 來源

- [L2] 11 月回顧：長期教學文件建議（`#load` 只有絕對路徑可用，Rhino 8 實測）— 本機草稿
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH6] Rhino Developer：Python Packages — <https://developer.rhino3d.com/guides/rhinopython/python-packages>（官方）
