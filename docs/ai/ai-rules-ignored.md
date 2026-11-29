---
slug: ai-rules-ignored
type: problem
title: AI 不照規則做（含聊太久、deny）
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A3, A4, A5, A7, A10, A11]
priority: P1
related: [ai-rules, ai-permissions, git-secret]
---

# AI 不照規則做（含聊太久、deny）

## 你會看到

<div class="shot-todo"><b>①</b>/context｜輸入 <code>/context all</code> 後｜框 Memory files 段</div>

<div class="shot-todo"><b>②</b>settings.json｜範例內容｜框 permissions.deny</div>

規則檔明明寫了，AI 還是照自己的做法；或聊了很久之後，前面講好的規矩不見了。

## 原因

最常見是檔沒被讀：有 CLAUDE.md 或 CLAUDE.local.md 時 Claude Code 就不讀 AGENTS.md，而 AGENTS.local.md、AGENTS.override.md、`.agents/` 資料夾一律不讀 [A3]。其次是聊太久，對話被壓縮（compact，自動摘要舊對話）後，只在對話裡講過的規則會不見 [A3][A5]；而且規則檔本來就只是建議，只有 deny 規則（禁止清單）每次都會擋，auto 模式也一樣 [A4]。

## 解法

1. 輸入 `/context all`，看 **Memory files** 底下有沒有你的規則檔；沒有就是沒讀到，照 [規則檔](ai-rules.md) 建 CLAUDE.md 並寫一行 `@AGENTS.md` [A3]。
2. 只在對話裡講過的規則寫進規則檔；換不相干的工作就 `/clear` 開新對話，要壓縮時用 `/compact` 加上要保留的重點 [A5]。
3. 一定不能發生的事，寫成專案 `.claude/settings.json` 裡的 deny 規則（範例如下，`ask` 是執行前先問你）[A4][A7]。
4. 存檔後開新 session，輸入 `/permissions`，確認 deny 規則有列出來 [A10]。

```text
/context all
/compact 保留 Rhino 版本與註解語言的規則
```

```json
{
  "permissions": {
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./.env.local)", "Read(./secrets/**)"]
  }
}
```

這只是範例，照你的專案改。沒裝 Git for Windows 時 Claude Code 改用 PowerShell 跑指令，`git push` 要另寫成 `PowerShell(git push *)` 才會先問（未驗證）[A7]。

## 預防

規則檔保持短，每份約 200 行內 [A3]。

## 來源

- [A3] Claude Code Docs：How Claude remembers your project — <https://code.claude.com/docs/en/memory>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A5] Claude Code Docs：Context window — <https://code.claude.com/docs/en/context-window>（官方）
- [A7] Claude Code Docs：Configure permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
- [A11] Claude Code Docs：Debug your configuration — <https://code.claude.com/docs/en/debug-your-config>（官方）
