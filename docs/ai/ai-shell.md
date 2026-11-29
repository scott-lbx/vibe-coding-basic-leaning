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

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="AI 給的 bash 指令貼進 PowerShell 會報錯；改寫成 PowerShell 版或改用 Git Bash 就能跑">
<rect class="zone" x="16" y="40" width="170" height="200" rx="6"/>
<text x="101" y="30" text-anchor="middle">Claude Code</text>
<use class="ai" xlink:href="#i-robot" x="65" y="100" width="72" height="72"/>
<rect class="zone" x="470" y="40" width="234" height="100" rx="6" data-hl="3-4"/>
<text x="482" y="64">PowerShell</text>
<use class="local" xlink:href="#i-terminal" x="664" y="46" width="30" height="30"/>
<rect class="zone" x="470" y="160" width="234" height="100" rx="6" data-hl="1"/>
<text x="482" y="184">Git Bash</text>
<use class="local" xlink:href="#i-terminal" x="664" y="166" width="30" height="30"/>
<g data-s="=1">
<path class="arrow mute flow" d="M150 160 C 260 240, 380 240, 466 222" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="300" y="266" text-anchor="middle">它自己跑的指令</text>
</g>
<g data-s="=2">
<path class="arrow flow" d="M146 132 H 252" marker-end="url(#a-arrow)"/>
<text class="sub" x="335" y="100" text-anchor="middle">要你手動貼</text>
</g>
<g data-s="2-3" data-at="2:-230,30">
<rect class="box" x="490" y="80" width="150" height="40" rx="4"/>
<text class="mono" x="565" y="105" text-anchor="middle">… &amp;&amp; …</text>
</g>
<g data-s="=3">
<use class="bad" xlink:href="#i-no" x="650" y="82" width="36" height="36"/>
<text class="sub bad" x="668" y="133" text-anchor="middle">報錯</text>
</g>
<g data-s="=4">
<path class="arrow ok flow" d="M150 112 C 250 60, 380 60, 486 90" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="310" y="58" text-anchor="middle">改寫成 PowerShell 版</text>
</g>
<g data-s="4">
<rect class="box ok" x="490" y="80" width="150" height="40" rx="4"/>
<text class="ok" x="565" y="105" text-anchor="middle">PowerShell 版</text>
<use class="ok" xlink:href="#i-ok" x="650" y="82" width="36" height="36"/>
</g>
<g data-s="=5">
<path class="arrow ok flow" d="M150 168 C 260 240, 380 240, 486 222" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="300" y="266" text-anchor="middle">切到 Git Bash 再貼</text>
</g>
<g data-s="5">
<rect class="box ok" x="490" y="200" width="150" height="40" rx="4"/>
<text class="mono" x="565" y="225" text-anchor="middle">… &amp;&amp; …</text>
<use class="ok" xlink:href="#i-ok" x="650" y="202" width="36" height="36"/>
</g>
</svg>
<ol class="anim-steps">
<li>有裝 Git for Windows 時，它自己跑的指令走 <b>Git Bash</b>。</li>
<li>要你手動貼的指令，可能是 bash 寫法，例如含 <code>&amp;&amp;</code>。</li>
<li>貼進 <b>PowerShell</b>：語法不通，報錯。</li>
<li>請它「改寫成 PowerShell 版」再貼，就能跑。</li>
<li>或在 VS Code 終端機切到 <b>Git Bash</b>，再貼原本的指令。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：把 Claude Code 給的含 &amp;&amp; 指令貼進 PowerShell 出現紅字，請它改寫成 PowerShell 版後再貼">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="30" style="fill:#262626"/>
<rect x="8" y="5" width="150" height="25" rx="4" style="fill:#0c0c0c"/>
<text x="20" y="22" style="fill:#cccccc">PowerShell</text>
<text x="640" y="20" style="fill:#9a9a9a">—</text><text x="666" y="20" style="fill:#9a9a9a">☐</text><text x="692" y="20" style="fill:#9a9a9a">✕</text>
<text class="cc-accent" x="14" y="52">✻ Claude Code</text>
<text class="t" x="14" y="72">●</text>
<rect x="30" y="64" width="220" height="9" rx="2" style="fill:#4a4a4a"/>
<rect class="cc-box-dim" x="24" y="80" width="304" height="22" rx="3" data-hl="1"/>
<rect x="32" y="87" width="120" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-warn" x="160" y="95">&amp;&amp;</text>
<rect x="182" y="87" width="136" height="9" rx="2" style="fill:#4a4a4a"/>
<g data-s="5">
<text class="t-dim" x="14" y="122">&gt;</text>
<text class="t" x="30" y="122">改寫成 PowerShell 版</text>
<text class="t" x="14" y="142">●</text>
<rect x="30" y="134" width="160" height="9" rx="2" style="fill:#4a4a4a"/>
<rect class="cc-box-dim" x="24" y="150" width="304" height="22" rx="3"/>
<rect x="32" y="157" width="150" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="192" y="157" width="100" height="9" rx="2" style="fill:#4a4a4a"/>
</g>
<rect class="cc-box-dim" x="10" y="182" width="700" height="28" rx="4" data-hl="4"/>
<text class="t-dim" x="20" y="200">&gt;</text>
<rect class="t-caret" x="34" y="189" width="7" height="13" data-s="=1"/>
<text class="t" x="34" y="200" data-s="=4">改寫成 PowerShell 版</text>
<rect class="t-caret" x="168" y="189" width="7" height="13" data-s="=4"/>
<line x1="0.5" y1="222" x2="719.5" y2="222" style="stroke:#3a3a3a;stroke-width:2"/>
<text class="t-prompt" x="14" y="248">PS C:\…&gt;</text>
<g data-s="2">
<rect x="80" y="240" width="120" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-warn" x="208" y="248">&amp;&amp;</text>
<rect x="230" y="240" width="136" height="9" rx="2" style="fill:#4a4a4a"/>
</g>
<rect class="t-caret" x="374" y="238" width="7" height="13" data-s="=2"/>
<g data-s="3">
<text class="t-err" x="14" y="272">The token '&amp;&amp;' is not a valid statement separator</text>
<rect x="14" y="282" width="260" height="9" rx="2" style="fill:#6b3d3d"/>
<rect x="14" y="298" width="180" height="9" rx="2" style="fill:#6b3d3d"/>
<text class="t-prompt" x="14" y="332">PS C:\…&gt;</text>
</g>
<rect class="t-caret" x="80" y="322" width="7" height="13" data-s="3-4"/>
<g data-s="5">
<rect x="80" y="324" width="150" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="240" y="324" width="100" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="14" y="348" width="200" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-prompt" x="14" y="380">PS C:\…&gt;</text>
<rect class="t-caret" x="80" y="370" width="7" height="13"/>
</g>
<g data-s="=2"><circle class="v-click" cx="300" cy="244" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="250" cy="196" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="328" r="14"/></g>
<g data-at="1:-100,-230 2:0,-84 3:-60,-58 4:-50,-132">
<path class="v-cursor" transform="translate(300,328)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>Claude Code</b> 回一行要你手動貼的指令，裡面有 <code>&amp;&amp;</code>。</li>
<li>點下面的終端機（提示字元 <code>PS</code> 開頭，是 PowerShell），貼上。</li>
<li>按 Enter：紅字 <code>The token '&amp;&amp;' is not a valid…</code>。</li>
<li>回到 <b>Claude Code</b>，輸入「改寫成 PowerShell 版」。</li>
<li>它給新指令；貼進 PowerShell，這次沒有紅字。</li>
</ol>
</div>
</figure>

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
