---
slug: win-zh-username
type: problem
title: 使用者名稱是中文，Rhino Python 或 conda 起不來
area: win
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH14]
priority: P2
related: [gh-init-failed, proj-path, py-conda]
---

# 使用者名稱是中文，Rhino Python 或 conda 起不來

## 你會看到

<div class="shot-todo"><b>①</b>中文帳號下的 ScriptEditor｜初始化失敗（重現得到才拍）｜框訊息</div>

Windows 的使用者名稱（`C:\Users\` 底下那個資料夾名稱）是中文，Rhino 的 ScriptEditor（腳本編輯器）一開 Python 3 就初始化失敗，或 conda 裝不起來。實際的錯誤原文收在 [Python 3 failed initialization](../gh/gh-init-failed.md)。

## 原因

McNeel 論壇上，McNeel 人員指出使用者名稱含特殊字元、或使用者資料夾被 OneDrive 重新導向，都曾讓 Rhino 的 Python 3 初始化失敗；Miniforge 也有類似回報（未驗證）。中文名稱是不是一定會出事，論壇沒有結論，這張卡的做法也都還沒實測（未驗證）。

## 解法

1. 先照 [Python 3 failed initialization](../gh/gh-init-failed.md) 查一遍，排除其他原因。
2. conda：把 Miniforge 裝在 `C:\miniforge3` 這類英文路徑（未驗證）。
3. 都不行：另建一個英文名稱的 Windows 帳號，在那個帳號下使用 Rhino 與 Python（未驗證）。

使用者資料夾被 OneDrive 重新導向的情況，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

## 預防

新電腦建立 Windows 帳號時，用英文名稱（未驗證）。

## 來源

- [RH14] McNeel 論壇：Rhino 9 beta 刪掉 .rhinocode 後 Python 3 仍失敗 — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源，未下結論）
