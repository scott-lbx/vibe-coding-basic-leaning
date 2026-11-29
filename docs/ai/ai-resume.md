---
slug: ai-resume
type: problem
title: 想接著昨天的對話
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A9, A10]
priority: P2
related: [ai-rules-ignored, ai-usage]
---

# 想接著昨天的對話

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="舊對話存在電腦裡；cd 到專案資料夾後用 claude --continue 或 --resume 接回去">
<rect class="zone" x="16" y="40" width="330" height="200" rx="6" data-hl="1"/>
<text x="181" y="30" text-anchor="middle">你的電腦</text>
<use class="local" xlink:href="#i-folder" x="40" y="64" width="56" height="56" data-hl="3"/>
<text class="sub" x="68" y="138" text-anchor="middle">專案資料夾</text>
<use class="mute" xlink:href="#i-chat" x="140" y="70" width="44" height="44"/>
<use class="mute" xlink:href="#i-chat" x="200" y="70" width="44" height="44"/>
<use class="local" xlink:href="#i-chat" x="260" y="70" width="44" height="44" data-hl="4"/>
<text class="sub" x="282" y="132" text-anchor="middle">最近一次</text>
<path class="thin" d="M140 150 H 304"/>
<text class="sub" x="140" y="168">舊</text>
<text class="sub" x="304" y="168" text-anchor="end">新</text>
<text class="sub" x="181" y="222" text-anchor="middle">舊對話都存著</text>
<rect class="zone" x="380" y="40" width="324" height="200" rx="6"/>
<text x="542" y="30" text-anchor="middle">今天的終端機</text>
<text class="mono" x="396" y="66" data-s="=2">claude</text>
<text class="mono" x="396" y="66" data-s="=3">cd …</text>
<text class="mono" x="396" y="66" data-s="=4">claude --continue</text>
<text class="mono" x="396" y="66" data-s="=5">claude --resume</text>
<text class="mono" x="396" y="66" data-s="=6">claude</text>
<g data-s="2-3">
<use class="mute" xlink:href="#i-chat" x="410" y="90" width="60" height="60"/>
<text class="bad" x="486" y="118">空白的新對話</text>
<text class="sub" x="486" y="138">什麼都不記得</text>
</g>
<path class="arrow local flow" d="M396 90 C 340 56, 150 44, 104 60" marker-end="url(#a-arrow-local)" data-s="=3"/>
<g data-s="=4">
<path class="arrow ok flow" d="M306 96 C 340 96, 370 118, 404 118" marker-end="url(#a-arrow-ok)"/>
<use class="local" xlink:href="#i-chat" x="410" y="90" width="60" height="60"/>
<text class="ok" x="486" y="118">接回最近一次</text>
</g>
<g data-s="=5">
<path class="arrow mute flow" d="M162 118 C 190 196, 340 196, 404 136" marker-end="url(#a-arrow-mute)"/>
<use class="local" xlink:href="#i-list" x="410" y="90" width="60" height="60"/>
<text class="ok" x="486" y="118">從清單挑一個</text>
</g>
<g data-s="6">
<use class="ok" xlink:href="#i-chat" x="410" y="90" width="60" height="60"/>
<text class="ok" x="486" y="118">開新對話</text>
<text class="sub" x="486" y="138">不相干的工作</text>
</g>
</svg>
<ol class="anim-steps">
<li>昨天的對話結束後，其實都存在你的電腦裡。</li>
<li>隔天輸入 <code>claude</code>：開出空白的新對話，什麼都不記得。</li>
<li>先用 <code>cd</code> 切到昨天那個專案資料夾。</li>
<li><code>claude --continue</code>：接回這個資料夾最近一次的對話。</li>
<li><code>claude --resume</code>：從清單挑一個舊對話接回去。</li>
<li>下一件工作跟昨天不相干，就直接開新對話，不必硬接。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Claude Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：cd 到專案資料夾，輸入 claude --resume，從清單選一個舊對話接回去">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="30" style="fill:#262626"/>
<rect x="8" y="5" width="150" height="25" rx="4" style="fill:#0c0c0c"/>
<rect x="20" y="14" width="80" height="8" rx="2" style="fill:#555555"/>
<text x="640" y="20" style="fill:#9a9a9a">—</text><text x="666" y="20" style="fill:#9a9a9a">☐</text><text x="692" y="20" style="fill:#9a9a9a">✕</text>
<text class="t-prompt" x="14" y="52">PS C:\…&gt;</text>
<text class="t" x="80" y="52">cd</text>
<rect x="102" y="44" width="140" height="9" rx="2" style="fill:#4a4a4a" data-hl="1"/>
<rect class="t-caret" x="248" y="42" width="7" height="13" data-s="=1"/>
<g data-s="2">
<text class="t-prompt" x="14" y="76">PS C:\…&gt;</text>
<text class="t" x="80" y="76">claude --resume</text>
</g>
<rect class="t-caret" x="188" y="66" width="7" height="13" data-s="=2"/>
<g data-s="3-4">
<rect class="cc-box-dim" x="10" y="92" width="700" height="150" rx="4"/>
<rect x="24" y="102" width="160" height="8" rx="2" style="fill:#6a6a6a"/>
<g data-at="3:0,-28">
<rect x="16" y="145" width="688" height="22" rx="3" style="fill:#2a2a2a" data-hl="4"/>
<text class="cc-accent" x="24" y="160">❯</text>
</g>
<rect x="40" y="122" width="220" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="560" y="122" width="100" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="150" width="180" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="560" y="150" width="100" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="178" width="250" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="560" y="178" width="100" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="206" width="200" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="560" y="206" width="100" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="5">
<text class="cc-accent" x="14" y="112">✻ Claude Code</text>
<text class="t-dim" x="14" y="140">&gt;</text>
<rect x="30" y="132" width="260" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="14" y="164">●</text>
<rect x="30" y="156" width="320" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="30" y="172" width="280" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-dim" x="14" y="204">&gt;</text>
<rect x="30" y="196" width="200" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="14" y="228">●</text>
<rect x="30" y="220" width="300" height="9" rx="2" style="fill:#4a4a4a"/>
<rect class="cc-box-dim" x="10" y="372" width="700" height="30" rx="4"/>
<text class="t-dim" x="20" y="391">&gt;</text>
<rect class="t-caret" x="34" y="380" width="7" height="13"/>
</g>
<g data-s="=1"><circle class="v-click" cx="360" cy="48" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="386" r="14"/></g>
<g data-at="1:60,-338 2:-150,-314 3:0,-260 4:0,-232">
<path class="v-cursor" transform="translate(300,386)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在終端機用 <code>cd</code> 切到昨天那個專案資料夾。</li>
<li>輸入 <code>claude --resume</code>（只接最近一次就用 <code>--continue</code>）。</li>
<li>出現舊對話清單；在對話裡打 <code>/resume</code> 也會開出它。</li>
<li>從清單選一個要接的對話。</li>
<li>接回那段對話：昨天講過的都在，直接接著打字。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>claude --resume 清單｜剛輸入指令｜框對話</div>

隔天輸入 `claude`，開出來的是空白的新對話，昨天講過的事它都不記得。

## 原因

每次輸入 `claude` 都會開一個新對話，但舊對話其實都存在你的電腦裡，可以接回去 [A9]。

## 解法

1. 先在終端機用 `cd`（切換資料夾的指令）到昨天那個專案資料夾（VS Code 就開同一個資料夾）。
2. 輸入 `claude --continue`，接回這個資料夾最近一次的對話 [A9]。
3. 要挑別的對話，輸入 `claude --resume`，從清單選一個；已經在對話裡的話，輸入 `/resume` 也會開出清單 [A9][A10]。
4. 下一件工作跟昨天不相干，就直接開新對話，不必硬接 [A10]。

```powershell
claude --continue
claude --resume
```

## 預防

收工前請 AI 把進度寫進專案裡的一個檔（例如 `docs/log.md`），隔天開新對話先叫它讀。

## 來源

- [A9] Claude Code Docs：Sessions — <https://code.claude.com/docs/en/sessions>（官方）
- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
