---
slug: gh-script
type: concept
title: Script 元件：放上畫布、開編輯器、改輸入輸出
area: gh
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH2, RH4]
priority: P1
related: [gh-runtime, gh-script-errors, gh-link, gh-r-pkg]
---

# Script 元件：放上畫布、開編輯器、改輸入輸出

**Script 元件是能自己寫內容的電池：從 Maths 分頁拉出來，雙擊開編輯器。**

<div class="shot-todo"><b>①</b>GH 的 Maths 分頁 Script 面板｜展開｜框 C# Script 與 Python 3 Script</div>

<div class="shot-todo"><b>②</b>Script 元件的編輯器｜開啟中｜框編輯區</div>

<div class="shot-todo"><b>③</b>Script 元件輸入端右鍵選單｜展開｜框改名與 Item Access／List Access／Tree Access</div>

## 說明

| 想做什麼 | 怎麼做 |
|---|---|
| 放上畫布 | **Maths** 分頁的 **Script** 面板，拉出 **C# Script** 或 **Python 3 Script** [RH4] |
| 打開編輯器 | 在元件上雙擊，跳出 ScriptEditor（Rhino 的腳本編輯器） |
| 增減輸入輸出 | 放大元件，點輸入端或輸出端旁的 ⊕／⊖ [RH4] |
| 改輸入輸出名稱 | 在輸入端或輸出端按右鍵改名（選單位置未驗證） |
| 一次拿幾個值 | 輸入端右鍵選 **Item Access**、**List Access** 或 **Tree Access**（選單位置未驗證） |

Item／List／Tree Access 就是「這個輸入端一次拿一個值、一串、還是整棵資料樹」，跟電池吃資料的方式一樣。Python 腳本第一行寫 `#! python 3`，就指定用 Python 3 跑 [RH2]。

```python
#! python 3
```

## 常見狀況

- [元件變紅：錯誤在哪看、怎麼複製給 AI](gh-script-errors.md)
- [在 VS Code 改了，GH 結果沒變](gh-unchanged.md)
- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)

## 來源

- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
