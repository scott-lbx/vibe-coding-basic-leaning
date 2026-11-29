---
slug: win-terminal
type: concept
title: 終端機有三種：PowerShell、cmd、Git Bash
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V6]
priority: P1
related: [win-not-found, win-exec-policy, ai-shell]
---

# 終端機有三種：PowerShell、cmd、Git Bash

**終端機（打字下指令的視窗）在 Windows 上常見三種，指令寫法不完全通用；看提示字元就知道現在是哪一種。**

<div class="shot-todo"><b>①</b>VS Code 終端機｜「+」旁的下拉選單展開｜框 PowerShell、Command Prompt、Git Bash 三項</div>

<div class="shot-todo"><b>②</b>PowerShell 與 cmd 並排｜剛開啟｜框提示字元 <code>PS C:\&gt;</code> 與 <code>C:\&gt;</code></div>

## 說明

| 提示字元長這樣 | 是哪一種 | 什麼時候會碰到 |
|---|---|---|
| `PS C:\Users\...>` | PowerShell | Windows 與 VS Code 的預設終端機 |
| `C:\Users\...>` | cmd（命令提示字元） | 舊教學、`.bat` 檔 |
| `user@電腦 MINGW64 ~` 加 `$` | Git Bash | 裝 Git for Windows 才有；AI 給的 bash 指令在這裡跑 |

網路上或 AI 給的指令，先看它是寫給哪一種的再貼。在 VS Code 裡，用終端機面板右上「+」旁的下拉選單切換（按 `Ctrl+Shift+P` 打 Terminal: Select Default Profile 可改預設）。

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](win-not-found.md)
- [running scripts is disabled](win-exec-policy.md)
- [AI 給 bash 指令，我的終端機是 PowerShell](../ai/ai-shell.md)

## 來源

- [V6] VS Code：Terminal Profiles — <https://code.visualstudio.com/docs/terminal/profiles>（官方）
