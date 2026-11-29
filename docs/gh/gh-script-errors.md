---
slug: gh-script-errors
type: concept
title: 元件變紅：錯誤在哪看、怎麼複製給 AI
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH4]
priority: P1
related: [gh-script, ai-rhino-version, ai-verify, gh-r-pkg, gh-path]
---

# 元件變紅：錯誤在哪看、怎麼複製給 AI

**元件變紅時，完整錯誤原文在編輯器輸出區；整段複製，附上 Rhino 版本貼給 AI。**

<div class="shot-todo"><b>①</b>GH 畫布｜Script 元件變紅、出現氣泡｜框氣泡訊息</div>

<div class="shot-todo"><b>②</b>Script 元件的編輯器｜執行後的錯誤輸出｜框可複製的錯誤原文</div>

## 說明

| 看哪裡 | 看到什麼 |
|---|---|
| 畫布上的元件 | 變紅＋氣泡，跟一般電池出錯一樣；滑鼠移到氣泡上看訊息 |
| 雙擊打開的編輯器 | 輸出區的完整錯誤原文（位置未驗證） |

複製給 AI 的方法：在編輯器輸出區選取整段錯誤，按 Ctrl+C（是否能直接選取複製未驗證）。只貼「它壞了」AI 只能猜；附上版本、語言與原文，它才找得到原因。

貼給 AI 的範本：

```text
環境：Rhino 9、GH1、Python 3 Script 元件
我想做：（一句話）
錯誤原文：（整段貼上，不要自己改寫）
```

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [#load、# env: 找不到檔：路徑寫法](gh-path.md)
- [Python 3 failed initialization／environment is corrupted](gh-init-failed.md)
- [AI 不知道我用哪版 Rhino](../ai/ai-rhino-version.md)
- [AI 說測過了，GH 跑出來不對](../ai/ai-verify.md)

## 來源

- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
