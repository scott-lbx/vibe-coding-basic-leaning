---
slug: ai-rules
type: concept
title: 規則檔：AGENTS.md 寫什麼
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A3, A4, A14, A19, A21, A26, A27]
priority: P1
related: [ai-rules-ignored, ai-rhino-version, ai-permissions]
---

# 規則檔：AGENTS.md 寫什麼

**規則檔是寫給 AI 的專案說明；專案根目錄放一份 AGENTS.md，多數 AI 工具都會讀。**

<div class="shot-todo"><b>①</b>Explorer｜專案根目錄｜框 AGENTS.md</div>

<div class="shot-todo"><b>②</b>/memory 畫面｜列出規則檔位置｜框已載入清單（AGENTS.md 的路徑）</div>

## 說明

v2.1.277 起，沒有 `CLAUDE.md`、`CLAUDE.local.md` 時 Claude Code 直接讀 `AGENTS.md`；舊版與升級後第一個 session（一次對話）例外 [A3]。要寫 Claude 專用規則或想保險，再建 `CLAUDE.md` 寫一行 `@AGENTS.md` [A3]。

```markdown
@AGENTS.md
```

| 工具 | 讀哪個檔 |
|---|---|
| Claude Code | `CLAUDE.md`；沒有時直接讀 `AGENTS.md`（v2.1.277 起）[A3][A26][A27] |
| Codex | `AGENTS.md`，從 Git 根目錄往下每層讀一份，離你越近越優先 [A14] |
| Copilot | `.github/copilot-instructions.md`，也讀 `AGENTS.md`，但不是每個功能都讀 [A19] |

| 要寫 | 不要寫 |
|---|---|
| Rhino 版本、GH1、Script 用的語言 | 資料夾結構、架構介紹（AI 自己看得到）[A3] |
| 檢查成果的確切做法 | 「請寫好程式」這種願望 |
| repo 裡沒記下的決定（例如註解語言） | IMPORTANT、全大寫強調（現在不需要）[A4] |
| AI 錯過兩次的事 | 超過約 200 行的長文 [A3] |

## 常見狀況

- [AI 不照規則做（含聊太久、deny）](ai-rules-ignored.md)
- [AI 不知道我用哪版 Rhino](ai-rhino-version.md)

## 來源

- [A3] Claude Code Docs：How Claude remembers your project — <https://code.claude.com/docs/en/memory>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A14] OpenAI Codex：AGENTS.md — <https://developers.openai.com/codex/guides/agents-md>（官方）
- [A19] GitHub Docs：Adding repository custom instructions — <https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions>（官方）
- [A21] Linux Foundation：Agentic AI Foundation 成立公告（AGENTS.md 改由該基金會維護） — <https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation>（官方）
- [A26] InfoWorld：Claude Code 開始接受 AGENTS.md — <https://infoworld.com/article/4224410/claude-code-now-also-accepts-instructions-in-openais-agents-md-format.html>（單一來源）
- [A27] DevOps.com：Claude Code 加入 AGENTS.md fallback — <https://devops.com/claude-code-adds-agents-md-fallback-cutting-instruction-file-sprawl/>（單一來源）
