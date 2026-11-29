---
slug: ai-verify
type: problem
title: AI 說測過了，GH 跑出來不對
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A4]
priority: P2
related: [gh-script-errors, gh-unchanged, ai-rhino-version]
---

# AI 說測過了，GH 跑出來不對

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="AI 只說已通過不算數；先講好預期值，請它附指令與輸出，再在 GH 用 Panel 核對">
<rect class="zone" x="16" y="40" width="330" height="200" rx="6"/>
<text x="181" y="30" text-anchor="middle">AI 的回覆</text>
<use class="ai" xlink:href="#i-robot" x="28" y="58" width="56" height="56"/>
<rect class="box" x="96" y="64" width="120" height="40" rx="4" data-hl="1"/>
<text x="156" y="90" text-anchor="middle">已通過</text>
<rect class="thin" x="96" y="118" width="234" height="108" rx="4" data-hl="4"/>
<text class="sub" x="106" y="138">證據</text>
<g data-s="1-3">
<use class="bad" xlink:href="#i-no" x="140" y="152" width="32" height="32"/>
<text class="bad" x="182" y="174">沒附輸出</text>
</g>
<g data-s="4">
<use class="local" xlink:href="#i-terminal" x="106" y="148" width="26" height="26"/>
<text x="140" y="167">跑了什麼指令</text>
<use class="local" xlink:href="#i-list" x="106" y="186" width="26" height="26"/>
<text x="140" y="205">輸出是什麼</text>
</g>
<rect class="zone" x="370" y="40" width="334" height="200" rx="6"/>
<text x="537" y="30" text-anchor="middle">Grasshopper</text>
<g data-s="2">
<use class="ai" xlink:href="#i-gh-comp" x="392" y="120" width="64" height="64"/>
<text class="sub" x="424" y="202" text-anchor="middle">Script 元件</text>
</g>
<g data-s="=2">
<use class="bad" xlink:href="#i-no" x="440" y="106" width="28" height="28"/>
<text class="sub bad" x="424" y="222" text-anchor="middle">結果不對</text>
</g>
<g data-s="3">
<rect class="box local" x="500" y="66" width="186" height="40" rx="4" data-hl="3"/>
<text class="local" x="593" y="92" text-anchor="middle">預期值：點的數量</text>
</g>
<g data-s="5">
<path class="thin" d="M593 108 V 138"/>
<path class="arrow ok flow" d="M460 158 H 496" marker-end="url(#a-arrow-ok)"/>
<rect class="box ok" x="500" y="140" width="186" height="50" rx="4"/>
<text x="520" y="170">Panel</text>
<use class="ok" xlink:href="#i-ok" x="640" y="147" width="36" height="36"/>
<text class="sub ok" x="593" y="212" text-anchor="middle">對得上預期值</text>
</g>
</svg>
<ol class="anim-steps">
<li>AI 回「已通過」，卻沒附任何輸出：只是用說的。</li>
<li>在 GH 裡結果不對；它通常不能在 GH 實際跑（未驗證）。</li>
<li>請它動手前，先講好一個預期值，例如點的數量。</li>
<li>請它附上證據：跑了什麼指令、輸出是什麼。</li>
<li>自己在 GH 用 <b>Panel</b> 接上輸出，對得上預期值才算通過。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Claude Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Claude Code 對話：AI 說已通過但沒附輸出，請它附上指令與輸出後才算有證據">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="30" style="fill:#262626"/>
<rect x="8" y="5" width="150" height="25" rx="4" style="fill:#0c0c0c"/>
<rect x="20" y="14" width="80" height="8" rx="2" style="fill:#555555"/>
<text x="640" y="20" style="fill:#9a9a9a">—</text><text x="666" y="20" style="fill:#9a9a9a">☐</text><text x="692" y="20" style="fill:#9a9a9a">✕</text>
<text class="cc-accent" x="14" y="52">✻ Claude Code</text>
<rect x="10" y="66" width="330" height="20" rx="3" style="fill:none;stroke:none" data-hl="1"/>
<text class="t-dim" x="14" y="80">&gt;</text>
<text class="t" x="30" y="80">先講好預期值：點的數量</text>
<text class="t" x="14" y="104">●</text>
<rect x="30" y="96" width="200" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="14" y="126">●</text>
<text class="t" x="30" y="126">都測過了，已通過</text>
<g data-s="2-3">
<rect x="140" y="112" width="62" height="20" rx="3" style="fill:none;stroke:#e08487"/>
<text x="171" y="126" text-anchor="middle" style="fill:#e08487">缺證據</text>
</g>
<g data-s="4">
<text class="t-dim" x="14" y="152">&gt;</text>
<text class="t" x="30" y="152">附上跑了什麼指令、輸出是什麼</text>
<text class="t" x="14" y="176">●</text>
<rect x="30" y="168" width="120" height="9" rx="2" style="fill:#4a4a4a"/>
<rect class="cc-box-dim" x="24" y="186" width="420" height="70" rx="3" data-hl="4"/>
<rect x="34" y="196" width="220" height="9" rx="2" style="fill:#6a6a6a"/>
<text class="t-dim" x="34" y="230">⎿</text>
<rect x="50" y="218" width="260" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="50" y="236" width="180" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="460" y="210" width="62" height="20" rx="3" style="fill:none;stroke:#8bbf98"/>
<text class="t-ok" x="491" y="224" text-anchor="middle">有證據</text>
<text class="t" x="14" y="282">●</text>
<rect x="30" y="274" width="240" height="9" rx="2" style="fill:#4a4a4a"/>
</g>
<rect x="44" y="212" width="276" height="38" rx="3" style="fill:none;stroke:none" data-hl="5"/>
<rect class="cc-box-dim" x="10" y="372" width="700" height="30" rx="4" data-hl="3"/>
<text class="t-dim" x="20" y="391">&gt;</text>
<rect class="t-caret" x="34" y="380" width="7" height="13" data-s="1-2"/>
<text class="t" x="34" y="391" data-s="=3">附上跑了什麼指令、輸出是什麼</text>
<rect class="t-caret" x="204" y="380" width="7" height="13" data-s="=3"/>
<rect class="t-caret" x="34" y="380" width="7" height="13" data-s="4"/>
<g data-s="=3"><circle class="v-click" cx="300" cy="386" r="14"/></g>
<g data-at="1:0,-154 2:-29,-108 3:100,156 4:60,-30">
<path class="v-cursor" transform="translate(200,230)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>動手前先在 <b>Claude Code</b> 講好預期值，例如點的數量。</li>
<li>AI 回「已通過」，下面卻沒有任何輸出：缺證據。</li>
<li>在輸入框打「附上跑了什麼指令、輸出是什麼」。</li>
<li>它實際跑指令，框裡出現指令與輸出：這才是證據。</li>
<li>拿輸出對預期值；最後在 GH 用 <b>Panel</b> 自己再核對。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>AI 回覆「已通過」卻沒附輸出｜對話畫面｜標「缺證據」</div>

AI 回你「都測過了」「已通過」，可是在 GH 裡，Script 元件跑出來的結果不對或變紅。

## 原因

AI 只是「說」它測過，沒附證據；只說「全部通過」幾乎什麼都沒證明 [A4]。它通常也不能在 GH 裡實際跑你的定義（未驗證）。

## 解法

1. 請 AI 動手前，先講好一個預期值，例如點的數量、曲線長度，或一張正確結果的截圖 [A4]。
2. 請它附上證據：跑了什麼指令、輸出是什麼；沒有證據就不算通過 [A4]。
3. 自己在 GH 用 Panel 接上輸出，核對預期值。
4. 對不上就把 Script 元件的錯誤原文和實際數值貼回給 AI，見 [元件變紅](../gh/gh-script-errors.md)。

## 預防

在規則檔寫一行「說通過時，要附上跑了什麼和輸出」，見 [規則檔](ai-rules.md)。

## 來源

- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
