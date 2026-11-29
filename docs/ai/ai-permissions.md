---
slug: ai-permissions
type: concept
title: 權限模式與 Plan 模式（Shift+Tab）
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A1, A4, A13, A16]
priority: P1
related: [ai-auto-acted, ai-rules-ignored, git-undo]
---

# 權限模式與 Plan 模式（Shift+Tab）

**權限模式決定 AI 動手前問不問你；Claude Code 按 Shift+Tab 切換。**

<div class="shot-todo"><b>①</b>Claude Code 底部模式列｜各模式拼成一列｜框模式名稱</div>

<div class="shot-todo"><b>②</b>plan 模式產出的計畫｜等待核准｜框核准選項</div>

## 說明

| 輸入框下方顯示 | 模式（設定名） | 動手前 | 適合 |
|---|---|---|---|
| `auto mode on` | auto | 背景的審查模型（代你把關的 AI）先看過，多數不問你 | 預設；一般工作 |
| `manual mode on` | default | 改檔、跑指令前都問 | 想每一步自己看 |
| `accept edits on` | acceptEdits | 改檔不問，跑指令會問 | 只改文件 |
| `plan mode on` | plan | 只讀檔、寫計畫，核准前不改原始檔 | 大改動前先討論 |
| `bypass permissions on` | bypassPermissions | 幾乎不問（刪關鍵路徑仍會問）[A4] | 要先啟用才會出現；只限隔離環境，新手不要開 [A1] |

v2.1.283 起，終端機與 VS Code 的 session（一次對話）預設 auto，原生 Windows 要 v2.1.233 以上 [A1]。Shift+Tab 照上表順序輪流切 [A1]。

| plan 寫完計畫後的選項 [A1] | 意思 |
|---|---|
| **Yes, and use auto mode** | 核准，接著用 auto 做 |
| **Yes, manually approve edits** | 核准，每次改檔都問你 |
| **No, keep planning** | 不核准，告訴它要改哪裡 |

```powershell
# 從 plan 模式開始（plan 可換成 default、acceptEdits、auto）
claude --permission-mode plan
```

| 工具對照 | 在哪裡切 | 會先問的模式 | 少問的模式 |
|---|---|---|---|
| Claude Code | 輸入框下方，按 Shift+Tab | default（Manual） | auto、bypassPermissions |
| Codex | 輸入 `/permissions`（未驗證） | 預設 on-request：越出工作區或連網才問 [A13] | Full access（未驗證；新手不要開） |
| Copilot（VS Code） | Chat 輸入框旁的權限選單（未驗證） | Manual，但不是每次改檔都問 [A16] | Allow all、Autopilot（未驗證） |

## 常見狀況

- [它沒問就動手，或每一步都要我按允許](ai-auto-acted.md)
- [AI 不照規則做（含聊太久、deny）](ai-rules-ignored.md)
- [改壞了想回到之前（自己改的、AI 改的）](../git/git-undo.md)

## 來源

- [A1] Claude Code Docs：Permission modes — <https://code.claude.com/docs/en/permission-modes>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A13] OpenAI Codex：Sandboxing、Permission modes — <https://developers.openai.com/codex/permission-modes>（官方）
- [A16] VS Code：Agent approvals — <https://code.visualstudio.com/docs/agents/run/approvals>（官方）
