---
slug: vsc-extensions
type: concept
title: 要裝的擴充套件：Python、C# Dev Kit
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V11, V12]
priority: P1
related: [vsc-settings, py-no-module, gh-autocomplete]
---

# 要裝的擴充套件：Python、C# Dev Kit

**寫 Python 裝 Python 擴充，寫 C# 裝 C# Dev Kit；認明發行者是 Microsoft。**

<div class="shot-todo"><b>①</b>Extensions 面板｜搜 Python｜框 ms-python.python 與發行者</div>

## 說明

| 要寫 | 裝這個 | ID（認明這串） | 一起帶進來／另外要 |
|---|---|---|---|
| Python | Python | `ms-python.python` | 自動帶 Pylance、Python Debugger、Python Environments |
| C# | C# Dev Kit | `ms-dotnettools.csdevkit` | 另外要裝 .NET SDK |

擴充套件（替 VS Code 加功能的外掛）在左側的 **Extensions** 面板裝：上方搜尋欄打名稱，認明 ID 與發行者 Microsoft 再按 **Install**，不要只看名稱就裝。

## 常見狀況

- [裝了套件還是黃線或 No module named](../py/py-no-module.md)
- [VS Code 裡沒有 Rhino 的自動完成](../gh/gh-autocomplete.md)
- [使用者設定與工作區設定](vsc-settings.md)

## 來源

- [V11] Marketplace：Python（ms-python.python）— <https://marketplace.visualstudio.com/items?itemName=ms-python.python>（官方）
- [V12] Marketplace：C# Dev Kit（ms-dotnettools.csdevkit）— <https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit>（官方）
