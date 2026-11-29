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

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="規則檔：專案根目錄的 AGENTS.md 被多種 AI 工具讀取；CLAUDE.md 可用一行引用它；列出要寫與不要寫的內容">
<rect class="zone" x="16" y="40" width="230" height="210" rx="6"/>
<text x="131" y="30" text-anchor="middle">專案根目錄</text>
<use class="local" xlink:href="#i-file" x="34" y="52" width="52" height="52" data-hl="1"/>
<text class="mono" x="92" y="84">AGENTS.md</text>
<g data-s="3">
<use class="local" xlink:href="#i-file" x="34" y="140" width="52" height="52" data-hl="3"/>
<text class="mono" x="92" y="164">CLAUDE.md</text>
<text class="sub" x="92" y="184">@AGENTS.md</text>
<path class="thin" d="M60 142 V 110" marker-end="url(#a-arrow-mute)"/>
</g>
<g data-s="2">
<path class="arrow local flow" d="M168 74 C 230 74, 240 64, 294 64" marker-end="url(#a-arrow-local)"/>
<path class="arrow local flow" d="M168 80 C 230 80, 240 128, 294 128" marker-end="url(#a-arrow-local)"/>
<path class="arrow local flow" d="M168 86 C 230 86, 240 192, 294 192" marker-end="url(#a-arrow-local)"/>
<use class="ai" xlink:href="#i-robot" x="300" y="40" width="48" height="48"/>
<text x="356" y="70">Claude Code</text>
<use class="ai" xlink:href="#i-robot" x="300" y="104" width="48" height="48"/>
<text x="356" y="134">Codex</text>
<use class="ai" xlink:href="#i-robot" x="300" y="168" width="48" height="48"/>
<text x="356" y="198">Copilot</text>
</g>
<rect class="zone" x="470" y="40" width="234" height="210" rx="6" data-hl="4-5"/>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="480" y="48" width="28" height="28"/>
<text class="ok" x="514" y="68">要寫</text>
<text class="sub" x="486" y="96">Rhino 版本、GH1、語言</text>
<text class="sub" x="486" y="116">檢查成果的確切做法</text>
<text class="sub" x="486" y="136">AI 錯過兩次的事</text>
</g>
<g data-s="5">
<use class="bad" xlink:href="#i-no" x="480" y="152" width="28" height="28"/>
<text class="bad" x="514" y="172">不要寫</text>
<text class="sub" x="486" y="198">資料夾結構、架構介紹</text>
<text class="sub" x="486" y="218">「請寫好程式」這種願望</text>
<text class="sub" x="486" y="238">超過約 200 行的長文</text>
</g>
</svg>
<ol class="anim-steps">
<li>專案根目錄放一份 <code>AGENTS.md</code>：寫給 AI 看的專案說明。</li>
<li>三種工具都會讀它；Copilot 不是每個功能都讀。</li>
<li>想保險就再建 <code>CLAUDE.md</code>，寫一行 <code>@AGENTS.md</code>。</li>
<li>要寫：Rhino 版本、檢查成果的做法、AI 錯過兩次的事。</li>
<li>不要寫：AI 自己看得到的結構、願望，或超過約 200 行的長文。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Explorer 專案根目錄的 AGENTS.md 與 CLAUDE.md，再在終端機的 Claude Code 輸入 /memory 看已載入的規則檔">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect x="0.5" y="38" width="2.5" height="32" style="fill:#005fb8"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="213.5" height="366"/>
<text class="v-head" x="60" y="50">EXPLORER</text>
<text class="v-dim" x="58" y="74">⌄</text>
<rect class="v-code" x="72" y="66" width="90" height="9" rx="2"/>
<rect class="v-row" x="50" y="82" width="206" height="22" data-hl="1-2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="84" width="17" height="17"/>
<text x="88" y="97">AGENTS.md</text>
<g data-s="3">
<rect class="v-row" x="50" y="104" width="206" height="22" data-hl="3"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="106" width="17" height="17"/>
<text x="88" y="119">CLAUDE.md</text>
</g>
<g data-at="1:0,-22 2:0,-22">
<use class="v-icon" xlink:href="#i-file" x="66" y="128" width="17" height="17"/>
<rect class="v-code" x="88" y="133" width="80" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="150" width="17" height="17"/>
<rect class="v-code" x="88" y="155" width="64" height="9" rx="2"/>
</g>
<rect class="v-bar" x="260" y="30" width="459.5" height="30"/>
<rect x="260" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="268" y="37" width="16" height="16"/>
<text x="290" y="50" data-s="1-2">AGENTS.md</text>
<text x="290" y="50" data-s="3">CLAUDE.md</text>
<text class="v-dim" x="286" y="92" text-anchor="end">1</text>
<text class="v-dim" x="286" y="112" text-anchor="end">2</text>
<text class="v-dim" x="286" y="132" text-anchor="end">3</text>
<text class="v-dim" x="286" y="152" text-anchor="end">4</text>
<text class="v-dim" x="286" y="172" text-anchor="end">5</text>
<g data-s="=2">
<rect class="v-code2" x="300" y="84" width="90" height="9" rx="2"/>
<rect class="v-code" x="300" y="104" width="260" height="9" rx="2"/>
<rect class="v-code" x="300" y="124" width="210" height="9" rx="2"/>
<rect class="v-code" x="300" y="144" width="300" height="9" rx="2"/>
<rect class="v-code" x="300" y="164" width="180" height="9" rx="2"/>
</g>
<text x="300" y="92" style="font-family:Consolas,monospace;fill:#1f1f1f" data-s="3">@AGENTS.md</text>
<rect class="v-bar" x="260" y="226" width="459.5" height="26"/>
<rect class="v-code" x="276" y="235" width="60" height="9" rx="2"/>
<rect class="t-bg" x="260.5" y="252" width="459" height="144"/>
<g data-s="4">
<text class="t-prompt" x="274" y="274">&gt;</text>
<text class="t" x="288" y="274">/memory</text>
</g>
<g data-s="5">
<rect class="cc-box" x="272" y="286" width="436" height="102" rx="6"/>
<rect x="288" y="298" width="180" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="288" y="320" width="120" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="414" y="328">CLAUDE.md</text>
<rect class="cc-box-dim" x="280" y="338" width="240" height="22" rx="3" data-hl="5"/>
<rect x="288" y="345" width="120" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="414" y="353">AGENTS.md</text>
<rect x="288" y="370" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="150" cy="93" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="150" cy="115" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="380" cy="270" r="14"/></g>
<g data-at="1:-376,-257 2:-66,-222 3:-376,-235 4:-146,-80">
<path class="v-cursor" transform="translate(526,350)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 <b>Explorer</b> 的專案根目錄點 <code>AGENTS.md</code>（沒有就新增）。</li>
<li>在編輯器寫 Rhino 版本、檢查方法等規則，約 200 行內。</li>
<li>想保險就新增 <code>CLAUDE.md</code>，只寫一行 <code>@AGENTS.md</code>。</li>
<li>在下方終端機的 Claude Code 輸入 <code>/memory</code>。</li>
<li>畫面列出規則檔位置，確認 <code>AGENTS.md</code> 在已載入清單裡。</li>
</ol>
</div>
</figure>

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
