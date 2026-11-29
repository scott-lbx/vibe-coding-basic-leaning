---
slug: ai-shell
type: problem
title: AI 給 bash 指令，我的終端機是 PowerShell
area: ai
rhino: []
errors:
  - "The token '&&' is not a valid statement separator"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A8, A28]
priority: P2
related: [win-terminal, win-not-found, ai-rules]
---

# AI 給 bash 指令，我的終端機是 PowerShell

## 你會看到

<div class="shot-todo"><b>①</b>Claude Code 工具呼叫｜AI 正在跑指令｜框工具名稱 Bash</div>

AI 叫你手動貼的指令，在 PowerShell 裡報錯，例如含 `&&` 的那行 [A8]：

```text
The token '&&' is not a valid statement separator
```

## 原因

在原生 Windows 上，有裝 Git for Windows 時 Claude Code 用 Git Bash 跑自己的指令，沒裝就用 PowerShell [A8]；這個行為是 v2.1.120 起的（單一來源 [A28]）。它給你手動貼的指令，不一定是你那個終端機的語法。

## 解法

1. 看提示字元分辨你現在的終端機，見 [終端機有三種](../win/win-terminal.md)。
2. AI 要自己跑的指令就讓它跑，不必你貼。
3. 要你手動貼的，請它「改寫成 PowerShell 版」再貼。
4. 或在 VS Code 終端機切到 Git Bash，再貼 bash 指令。

## 預防

在規則檔寫一行「給我手動執行的指令一律寫成 PowerShell」，見 [規則檔](ai-rules.md)。

## 來源

- [A8] Claude Code Docs：Setup — <https://code.claude.com/docs/en/setup>（官方）
- [A28] GitHub issue #53068（引用 changelog v2.1.120）— <https://github.com/anthropics/claude-code/issues/53068>（單一來源）
