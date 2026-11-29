---
slug: ai-forms
type: concept
title: 網頁對話、IDE、CLI：AI 碰得到的不一樣
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A16, A22, A23]
priority: P2
related: [ai-permissions, vsc-open-folder, ai-shell]
---

# 網頁對話、IDE、CLI：AI 碰得到的不一樣

**網頁對話只看得到你貼的內容；IDE 與 CLI 裡的 AI 能自己讀檔、改檔、跑指令。**

```mermaid
flowchart LR
  W["網頁對話<br>（claude.ai）"]
  I["IDE<br>（VS Code 裡的 Claude Code）"]
  C["CLI<br>（終端機輸入 claude）"]
  F["你的專案檔案"]
  T["終端機指令"]
  N["網頁（上網查資料）"]
  W -. "只看你貼上的" .-> F
  W -. "看工具設定" .-> N
  I -- "讀、改（開啟的資料夾）" --> F
  I -- "跑（依權限模式）" --> T
  I -. "看工具設定" .-> N
  C -- "讀、改（啟動時的資料夾）" --> F
  C -- "跑（依權限模式）" --> T
  C -. "看工具設定" .-> N
```

## 說明

| 形態 | 碰得到 | 適合 |
|---|---|---|
| 網頁對話 | 你貼上的文字與附檔 | 問觀念、解釋錯誤訊息 |
| IDE（VS Code 裡） | 開啟的資料夾、內建終端機 | 邊改邊看 diff |
| CLI（終端機） | 啟動時所在的資料夾、終端機 | 一次改很多檔 |

網頁對話改不到你的檔，程式要你自己貼回去 [A22]。IDE 與 CLI 是 agent（會自己動手的 AI），改完一定要看 diff（改了哪幾行）[A23]。

## 常見狀況

- [權限模式與 Plan 模式（Shift+Tab）](ai-permissions.md)
- [開錯資料夾：not a git repository、AI 找不到檔](../win/vsc-open-folder.md)
- [AI 給 bash 指令，我的終端機是 PowerShell](ai-shell.md)

## 來源

- [A16] VS Code 文件：agent 規劃功能說明 — <https://code.visualstudio.com/docs/agents/planning>（官方）
- [A22] MIT Missing Semester：Agentic Coding — <https://missing.csail.mit.edu/2026/agentic-coding>（課程）
- [A23] Anthropic Academy：Claude Code 101 — <https://academy.claude.com/courses/claude-code-101>（官方）
