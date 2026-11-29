---
slug: vsc-settings
type: concept
title: 使用者設定與工作區設定（.vscode/settings.json）
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V7]
priority: P2
related: [vsc-trust, vsc-extensions, win-encoding, gh-autocomplete]
---

# 使用者設定與工作區設定（.vscode/settings.json）

**使用者設定套用到你所有專案；工作區設定跟著專案走，兩邊衝突時工作區優先。**

<div class="shot-todo"><b>①</b>Settings 頁｜User 分頁｜框 User 與 Workspace 切換處</div>

## 說明

| | 使用者設定（User） | 工作區設定（Workspace） |
|---|---|---|
| 套用到 | 你開的每一個專案 | 只有這個專案 |
| 存在哪 | `%APPDATA%\Code\User\settings.json` | 專案裡的 `.vscode\settings.json` |
| 進 Git 嗎 | 不進 | 大家共用的設定可以進；寫死 `C:\Users\你的名字\...` 的不要進 |
| 直接開 JSON 檔（按 `Ctrl+Shift+P` 開 Command Palette，即打指令名稱的輸入列） | `Preferences: Open User Settings (JSON)` | `Preferences: Open Workspace Settings (JSON)` |

點 **File > Preferences > Settings**（`Ctrl+,`）開設定頁，頂端切換 User 與 Workspace 分頁。換亮色或深色主題：在設定頁搜尋欄打 `workbench.colorTheme` 選主題；本手冊截圖是亮色，內容和深色相同。

## 常見狀況

- [VS Code 或 Claude Code 問「信任這個資料夾嗎」](vsc-trust.md)：不信任時，部分工作區設定不會套用。
- [中文變亂碼或檔案讀不了](win-encoding.md)：`files.autoGuessEncoding` 在這裡開。
- [VS Code 裡沒有 Rhino 的自動完成](../gh/gh-autocomplete.md)：路徑寫在使用者設定，不進 Git。

## 來源

- [V7] VS Code：Settings — <https://code.visualstudio.com/docs/configure/settings>（官方）
