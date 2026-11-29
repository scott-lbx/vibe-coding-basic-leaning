---
slug: ai-auto-acted
type: problem
title: 它沒問就動手，或每一步都要我按允許
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A1, A2, A4, A6, A7, A16]
priority: P1
related: [ai-permissions, git-undo, ai-rules-ignored]
---

# 它沒問就動手，或每一步都要我按允許

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="兩種相反情況：auto 模式多數不問就動手、其他模式每步都問；先認模式，再選以後都允許或 No">
<use class="ai" xlink:href="#i-robot" x="30" y="80" width="64" height="64"/>
<text x="62" y="168" text-anchor="middle">AI</text>
<rect class="zone" x="200" y="40" width="270" height="180" rx="6" data-hl="3-5"/>
<text x="335" y="30" text-anchor="middle">動手前</text>
<use class="local" xlink:href="#i-folder" x="600" y="80" width="64" height="64"/>
<text x="632" y="168" text-anchor="middle">專案檔案</text>
<path class="arrow" d="M98 112 H 194" marker-end="url(#a-arrow)"/>
<path class="arrow bad flow" d="M476 112 H 594" marker-end="url(#a-arrow-bad)" data-s="=1"/>
<path class="arrow" d="M476 112 H 594" marker-end="url(#a-arrow)" data-s="2"/>
<g data-s="=1">
<use class="ai" xlink:href="#i-robot" x="307" y="54" width="56" height="56"/>
<text class="sub" x="335" y="136" text-anchor="middle">審查模型先看過</text>
<text class="bad" x="335" y="168" text-anchor="middle">沒問你就動手</text>
<text class="sub" x="335" y="250" text-anchor="middle">情況一：auto 模式</text>
</g>
<g data-s="=2">
<use class="local" xlink:href="#i-chat" x="307" y="54" width="56" height="56"/>
<text class="mono" x="335" y="136" text-anchor="middle">Do you want to proceed?</text>
<text class="bad" x="335" y="168" text-anchor="middle">每步都要按 Yes</text>
<text class="sub" x="335" y="250" text-anchor="middle">情況二：manual 等模式</text>
</g>
<g data-s="=3">
<use class="local" xlink:href="#i-search" x="307" y="54" width="56" height="56"/>
<text class="mono" x="335" y="136" text-anchor="middle">auto mode on</text>
<text class="mono" x="335" y="160" text-anchor="middle">manual mode on</text>
<text class="sub" x="335" y="192" text-anchor="middle">先認出現在的模式</text>
</g>
<g data-s="=4">
<use class="ok" xlink:href="#i-ok" x="307" y="54" width="56" height="56"/>
<text class="mono" x="335" y="136" text-anchor="middle">Yes, and don't ask again</text>
<text class="ok" x="335" y="168" text-anchor="middle">常用又安全的指令</text>
</g>
<g data-s="5">
<use class="bad" xlink:href="#i-trash" x="307" y="54" width="56" height="56"/>
<text class="sub" x="335" y="136" text-anchor="middle">要刪檔：先看清路徑</text>
<text class="ok" x="335" y="168" text-anchor="middle">不確定就選 No</text>
<use class="ok" xlink:href="#i-ok" x="680" y="64" width="30" height="30"/>
</g>
</svg>
<ol class="anim-steps">
<li>情況一：auto 模式由審查模型先看過，多數不問你就動手。</li>
<li>情況二：每個動作都跳出 <b>Do you want to proceed?</b> 要你按。</li>
<li>先看輸入框下方那一行字，認出現在是哪個模式。</li>
<li>嫌一直問：常用又安全的指令選 <b>Yes, and don't ask again</b>。</li>
<li>AI 要刪檔時先看清路徑，不確定就選 <b>No</b>，請它先說明。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Claude Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機裡的 Claude Code：看模式列、切到 manual、核准提示裡選以後都允許或 No">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<rect x="20" y="50" width="10" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="40" y="50" width="340" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="70" width="440" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="90" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
<g data-s="3">
<rect class="cc-box" x="16" y="116" width="688" height="170" rx="6" data-hl="3"/>
<rect x="32" y="134" width="260" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="32" y="154" width="360" height="12" rx="2" style="fill:#4a4a4a" data-hl="5"/>
<text class="t" x="32" y="196">Do you want to proceed?</text>
<text class="cc-accent" x="32" y="220" data-s="=3">❯</text>
<text class="cc-accent" x="32" y="242" data-s="=4">❯</text>
<text class="cc-accent" x="32" y="264" data-s="=5">❯</text>
<text class="t" x="50" y="220">Yes</text>
<text class="t" x="50" y="242">Yes, and don't ask again</text>
<text class="t" x="50" y="264">No</text>
</g>
<rect class="cc-box-dim" x="16" y="306" width="688" height="36" rx="6"/>
<text class="t" x="30" y="329">&gt;</text>
<rect class="t-caret" x="44" y="318" width="7" height="15"/>
<rect class="cc-box-dim" x="12" y="351" width="160" height="22" rx="3" data-s="1-2" data-hl="1-2"/>
<text class="t-dim" x="20" y="366" data-s="=1">auto mode on</text>
<text class="cc-accent" x="20" y="366" data-s="2">manual mode on</text>
<g data-s="=2">
<rect x="566" y="354" width="64" height="26" rx="4" style="fill:#2a2a2a;stroke:#767676"/>
<text class="t" x="598" y="372" text-anchor="middle">Shift</text>
<text class="t" x="638" y="372" text-anchor="middle">+</text>
<rect x="646" y="354" width="52" height="26" rx="4" style="fill:#2a2a2a;stroke:#767676"/>
<text class="t" x="672" y="372" text-anchor="middle">Tab</text>
</g>
<g data-s="=2"><circle class="v-click" cx="200" cy="324" r="14"/></g>
<g data-at="1:40,104 2:128,66 3:128,-68 4:154,-22">
<path class="v-cursor" transform="translate(72,258)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>先看輸入框下方：顯示 <code>auto mode on</code>，多數動作不問你。</li>
<li>點輸入框，按 <b>Shift+Tab</b> 切到 <code>manual mode on</code>。</li>
<li>AI 要動手時，跳出 <b>Do you want to proceed?</b>。</li>
<li>常用又安全的指令，選 <b>Yes, and don't ask again</b>。</li>
<li>要刪檔時先看清提示裡的路徑，不確定就選 <b>No</b>。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>模式列｜顯示 auto｜框 <code>auto mode on</code></div>

<div class="shot-todo"><b>②</b>核准提示｜AI 要刪檔或跑指令｜框「以後都允許」（<b>Yes, and don't ask again</b>）與刪檔路徑</div>

兩種相反的情況：AI 沒問你就改檔、跑指令；或每個動作都跳出 **Do you want to proceed?** 要你按 **Yes** [A7]。

## 原因

Claude Code v2.1.283 起預設就是 auto，由審查模型（代你把關的 AI）先看過動作，所以多數時候不問你 [A1]。每一步都要按允許，多半是在用 Copilot、Codex，或自己切到了 default（輸入框下方顯示 `manual mode on`）[A1][A16]。

## 解法

1. 先看輸入框下方那一行字，確認現在是哪個模式（對照 [權限模式](ai-permissions.md)）。
2. 想每一步自己核准：按 Shift+Tab 切到 `manual mode on`，或用下面的指令從 Manual 開始 [A1]。
3. 嫌每一步都問：常用又安全的指令，在提示裡選 **Yes, and don't ask again**；不要為了省事開 bypassPermissions [A7][A6]。
4. AI 要刪檔時，先看清提示裡的路徑，不確定就選 **No**，請它先說明為什麼要刪；刪家目錄、工作目錄這類關鍵路徑一定會問你 [A4]。

```powershell
claude --permission-mode default
```

## 預防

讓 AI 做大改動前先 commit：`/rewind` 救不回 Bash 指令改的檔，也不能取代 Git [A2]，改壞了照 [改壞了想回到之前](../git/git-undo.md) 退回。

## 來源

- [A1] Claude Code Docs：Permission modes — <https://code.claude.com/docs/en/permission-modes>（官方）
- [A2] Claude Code Docs：Checkpointing — <https://code.claude.com/docs/en/checkpointing>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A6] Claude Code Docs：Security — <https://code.claude.com/docs/en/security>（官方）
- [A7] Claude Code Docs：Configure permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [A16] VS Code：Agent approvals — <https://code.visualstudio.com/docs/agents/run/approvals>（官方）
