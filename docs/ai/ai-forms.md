---
slug: ai-forms
type: concept
title: "三種 AI 工具形式（網頁對話、IDE、CLI）"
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

# 三種 AI 工具形式（網頁對話、IDE、CLI）

**網頁對話只看得到你貼的內容；IDE 與 CLI 裡的 AI 能自己讀檔、改檔、跑指令。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="網頁對話、IDE、CLI 三種形態，各自碰得到專案檔案、終端機指令、網頁的程度">
<use class="local" xlink:href="#i-folder" x="312" y="6" width="36" height="36"/>
<text x="330" y="64" text-anchor="middle">專案檔案</text>
<use class="ai" xlink:href="#i-gear" x="462" y="6" width="36" height="36"/>
<text x="480" y="64" text-anchor="middle">終端機指令</text>
<use class="remote" xlink:href="#i-globe" x="612" y="6" width="36" height="36"/>
<text x="630" y="64" text-anchor="middle">網頁</text>
<rect class="zone" x="16" y="80" width="688" height="50" rx="6" data-hl="1-2"/>
<rect class="zone" x="16" y="136" width="688" height="50" rx="6" data-hl="3"/>
<rect class="zone" x="16" y="192" width="688" height="50" rx="6" data-hl="4"/>
<use class="ai" xlink:href="#i-chat" x="24" y="89" width="32" height="32"/>
<text x="66" y="102">網頁對話</text>
<text class="sub" x="66" y="120">claude.ai</text>
<use class="ai" xlink:href="#i-editor" x="24" y="145" width="32" height="32"/>
<text x="66" y="158">IDE</text>
<text class="sub" x="66" y="176">VS Code 裡</text>
<use class="ai" xlink:href="#i-terminal" x="24" y="201" width="32" height="32"/>
<text x="66" y="214">CLI</text>
<text class="sub" x="66" y="232">終端機輸入 claude</text>
<g data-s="1">
<use class="mute" xlink:href="#i-file" x="266" y="90" width="26" height="26"/>
<text x="298" y="102">只看你貼的</text>
</g>
<text class="sub bad" x="298" y="120" data-s="2">改不到你的檔</text>
<g data-s="2">
<use class="bad" xlink:href="#i-no" x="416" y="92" width="26" height="26"/>
<text class="bad" x="448" y="111">碰不到</text>
</g>
<g data-s="3">
<use class="ok" xlink:href="#i-ok" x="266" y="148" width="26" height="26"/>
<text class="ok" x="298" y="158">讀、改</text>
<text class="sub" x="298" y="176">開啟的資料夾</text>
<use class="ok" xlink:href="#i-ok" x="416" y="148" width="26" height="26"/>
<text class="ok" x="448" y="158">跑</text>
<text class="sub" x="448" y="176">依權限模式</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="266" y="204" width="26" height="26"/>
<text class="ok" x="298" y="214">讀、改</text>
<text class="sub" x="298" y="232">啟動時的資料夾</text>
<use class="ok" xlink:href="#i-ok" x="416" y="204" width="26" height="26"/>
<text class="ok" x="448" y="214">跑</text>
<text class="sub" x="448" y="232">依權限模式</text>
</g>
<g data-s="5">
<text class="mute" x="598" y="111">看工具設定</text>
<text class="mute" x="598" y="167">看工具設定</text>
<text class="mute" x="598" y="223">看工具設定</text>
</g>
<g data-s="6">
<use class="ok" xlink:href="#i-search" x="214" y="254" width="28" height="28"/>
<text x="250" y="274">IDE、CLI 改完一定要看 diff（改了哪幾行）</text>
</g>
</svg>
<ol class="anim-steps">
<li><b>網頁對話</b>：只看得到你貼上的文字與附檔。</li>
<li>它改不到你的檔，程式要你自己貼回去。</li>
<li><b>IDE</b>（VS Code 裡）：讀、改開啟的資料夾，依權限模式跑指令。</li>
<li><b>CLI</b>（終端機輸入 <code>claude</code>）：讀、改啟動時所在的資料夾。</li>
<li>能不能上網查資料，三種都看工具設定。</li>
<li>IDE 與 CLI 會自己動手，改完一定要看 diff。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（網頁、VS Code、終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="三種介面：瀏覽器的 claude.ai 只看貼上的內容；VS Code 裡的 Claude Code 讀改資料夾並跑終端機；終端機輸入 claude 從所在資料夾開始">
<rect class="g-box" x="0.5" y="0.5" width="299" height="200" rx="6"/>
<rect class="g-head" x="0.5" y="0.5" width="299" height="30" rx="6"/>
<rect class="g-box" x="40" y="7" width="180" height="17" rx="8"/>
<text class="g-muted" x="52" y="20">claude.ai</text>
<g data-s="1">
<rect x="130" y="42" width="158" height="44" rx="8" style="fill:#eef0f3"/>
<rect class="v-code" x="142" y="52" width="120" height="8" rx="2"/>
<rect class="v-code" x="142" y="68" width="90" height="8" rx="2"/>
</g>
<g data-s="2">
<rect class="v-code" x="12" y="98" width="150" height="8" rx="2"/>
<rect x="12" y="112" width="230" height="36" rx="4" style="fill:#f3f4f6;stroke:#d0d7de" data-hl="2"/>
<rect class="v-code2" x="22" y="122" width="160" height="8" rx="2"/>
<rect class="v-code2" x="22" y="134" width="120" height="8" rx="2"/>
</g>
<rect class="v-input" x="12" y="160" width="276" height="30" rx="8" data-hl="1"/>
<rect class="v-code" x="24" y="171" width="100" height="8" rx="2"/>
<rect class="t-bg" x="0.5" y="214" width="299" height="205.5" rx="6"/>
<rect x="0.5" y="214" width="299" height="26" style="fill:#262626"/>
<rect x="12" y="223" width="70" height="8" rx="2" style="fill:#555555"/>
<rect x="12" y="254" width="70" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-prompt" x="86" y="262">&gt;</text>
<text class="t" x="98" y="262" data-s="5">claude</text>
<rect class="t-caret" x="98" y="252" width="7" height="13" data-s="1-4"/>
<g data-s="5">
<text class="cc-accent" x="12" y="290">✻ Claude Code</text>
<text class="t" x="12" y="314">●</text>
<rect x="28" y="306" width="180" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="12" y="334">●</text>
<rect x="28" y="326" width="140" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-dim" x="18" y="396">&gt;</text>
<rect class="t-caret" x="32" y="385" width="7" height="13"/>
</g>
<rect class="cc-box-dim" x="8" y="378" width="283" height="28" rx="4" data-s="5" data-hl="5"/>
<rect class="v-frame" x="312" y="0.5" width="407" height="419" rx="6"/>
<rect class="v-bar" x="312" y="0.5" width="407" height="30"/>
<rect class="v-code" x="470" y="11" width="90" height="8" rx="2"/>
<rect class="v-side" x="312" y="30" width="100" height="366"/>
<rect class="v-code" x="322" y="42" width="60" height="7" rx="2"/>
<rect class="v-row" x="314" y="54" width="96" height="84" data-hl="3"/>
<use class="v-icon" xlink:href="#i-folder" x="320" y="57" width="16" height="16"/>
<rect class="v-code" x="340" y="61" width="50" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="330" y="78" width="16" height="16"/>
<rect class="v-code" x="350" y="82" width="45" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="330" y="98" width="16" height="16"/>
<rect class="v-code" x="350" y="102" width="40" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="330" y="118" width="16" height="16"/>
<rect class="v-code" x="350" y="122" width="48" height="8" rx="2"/>
<rect class="v-bar" x="412" y="30" width="178" height="26"/>
<rect x="412" y="30" width="90" height="26" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="418" y="35" width="15" height="15"/>
<rect class="v-code" x="438" y="39" width="50" height="8" rx="2"/>
<rect class="v-code" x="420" y="72" width="130" height="8" rx="2"/>
<rect class="v-code" x="420" y="88" width="100" height="8" rx="2"/>
<g data-s="4">
<rect x="414" y="102" width="174" height="16" style="fill:#f6dcdc"/>
<text class="v-dim" x="418" y="114">−</text>
<rect class="v-code" x="430" y="106" width="110" height="8" rx="2"/>
<rect x="414" y="118" width="174" height="16" style="fill:#dcefdc"/>
<text class="v-dim" x="418" y="130">+</text>
<rect class="v-code2" x="430" y="122" width="130" height="8" rx="2"/>
</g>
<rect class="v-row" x="414" y="100" width="174" height="36" data-hl="6"/>
<rect class="v-code" x="420" y="146" width="120" height="8" rx="2"/>
<rect class="v-code" x="420" y="162" width="90" height="8" rx="2"/>
<rect class="v-code" x="420" y="178" width="140" height="8" rx="2"/>
<rect x="412" y="270" width="178" height="126" style="fill:#ffffff;stroke:#e5e5e5"/>
<rect class="v-code" x="420" y="280" width="60" height="7" rx="2"/>
<rect class="v-row" x="414" y="292" width="174" height="34" data-hl="4"/>
<g data-s="4">
<rect class="v-code2" x="420" y="300" width="120" height="8" rx="2"/>
<rect class="v-code" x="420" y="314" width="140" height="8" rx="2"/>
</g>
<rect class="v-side" x="590" y="30" width="129" height="366"/>
<text class="cc-accent" x="598" y="50">✻ Claude Code</text>
<rect class="v-code" x="600" y="68" width="100" height="8" rx="2"/>
<rect class="v-code" x="600" y="82" width="80" height="8" rx="2"/>
<g data-s="3">
<rect class="v-code" x="600" y="106" width="105" height="8" rx="2"/>
<rect class="v-code" x="600" y="120" width="90" height="8" rx="2"/>
</g>
<g data-s="4">
<rect class="v-code" x="600" y="144" width="100" height="8" rx="2"/>
<rect class="v-code" x="600" y="158" width="70" height="8" rx="2"/>
</g>
<rect class="v-input" x="598" y="350" width="113" height="36" rx="4"/>
<rect class="v-status" x="312" y="396" width="407" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="150" cy="176" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="120" cy="300" r="14"/></g>
<g data-at="1:-330,56 2:-350,8 3:-120,-30 4:0,210 5:-360,180">
<path class="v-cursor" transform="translate(480,120)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>網頁對話</b>：在 claude.ai 的對話框貼上程式，它只看得到這些。</li>
<li>它回的程式要你自己複製，貼回你的檔案。</li>
<li><b>IDE</b>：VS Code 開資料夾，裡面的 Claude Code 讀得到這些檔。</li>
<li>它自己改檔，也在內建終端機跑指令（依權限模式）。</li>
<li><b>CLI</b>：在終端機輸入 <code>claude</code>，從所在的資料夾開始工作。</li>
<li>IDE、CLI 改完都要看 diff：改了哪幾行。</li>
</ol>
</div>
</figure>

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
