---
slug: vsc-trust
type: problem
title: VS Code 或 Claude Code 問「信任這個資料夾嗎」
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V5, A6, A7]
priority: P1
related: [vsc-open-folder, vsc-settings, ai-permissions]
---

# VS Code 或 Claude Code 問「信任這個資料夾嗎」

## 你會看到

<div class="shot-todo"><b>①</b>VS Code Workspace Trust 對話框｜第一次開｜框兩個按鈕</div>

<div class="shot-todo"><b>②</b>Claude Code 信任提示｜預設選 No｜框路徑</div>

- VS Code 第一次開某個資料夾時，跳出 Workspace Trust 對話框，按鈕是 **Yes, I trust the authors** 與 **No, I don't trust the authors**。
- Claude Code 第一次在某個資料夾啟動時，問你信不信任這個資料夾，選項有 **Yes, I trust this folder**，預設停在 **No, exit**（未驗證）。

## 原因

資料夾裡的設定檔可能自動執行程式或替 AI 放行權限，所以第一次開會先問你。VS Code 選不信任會進 Restricted Mode（限制模式），終端機與部分工作區設定被擋；Claude Code 要信任後，專案 `.claude/settings.json` 裡的放行規則與 hooks（自動觸發的指令）才會生效。

## 解法

1. 自己建立的專案：VS Code 按 **Yes, I trust the authors**，Claude Code 選 **Yes, I trust this folder**。
2. 別人的 repo 或網路下載的資料夾：先選不信任，打開 `.vscode/` 與 `.claude/settings.json` 逐行看過，看不懂的先找人看過或刪掉，再信任。
3. VS Code 按錯成不信任：點頂端 Restricted Mode 橫幅的 **Manage**（或 **Manage Workspace Trust**），改成信任。
4. Claude Code 每次都問：多半是在使用者家目錄（`C:\Users\你的名字`）啟動，那裡按信任不會記住 [A6]；先 `cd` 到專案資料夾再打 `claude`，問一次就會記住。

```powershell
cd C:\gh-projects\my-project
claude
```

不要把家目錄設成信任，那等於信任底下所有資料夾。

## 預防

專案都放在固定的專案資料夾，從那裡用 **File > Open Folder** 開、從那裡啟動 Claude Code。

## 來源

- [V5] VS Code：Workspace Trust — <https://code.visualstudio.com/docs/editor/workspace-trust>（官方）
- [A6] Claude Code：Security — <https://code.claude.com/docs/en/security>（官方）
- [A7] Claude Code：Permissions — <https://code.claude.com/docs/en/permissions>（官方）
