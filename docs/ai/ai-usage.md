---
slug: ai-usage
type: problem
title: 用量到上限
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A10, A12]
priority: P2
related: [ai-resume, ai-rules-ignored]
---

# 用量到上限

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="用量條用到上限 Claude Code 就停下；用 /usage 查看，等重置或加購，換工作先 /clear">
<rect class="zone" x="16" y="40" width="200" height="200" rx="6"/>
<text x="116" y="30" text-anchor="middle">Claude Code</text>
<use class="ai" xlink:href="#i-robot" x="40" y="60" width="60" height="60"/>
<g data-s="2-3">
<use class="bad" xlink:href="#i-no" x="86" y="54" width="28" height="28"/>
<text class="bad" x="124" y="96">停下來</text>
</g>
<g data-s="1-4">
<use class="mute" xlink:href="#i-chat" x="40" y="150" width="44" height="44"/>
<text class="sub" x="96" y="178">舊對話</text>
</g>
<path class="arrow local flow" d="M90 172 C 160 172, 200 136, 264 136" marker-end="url(#a-arrow-local)" data-s="=1"/>
<g data-s="5">
<use class="ok" xlink:href="#i-chat" x="40" y="150" width="44" height="44"/>
<text class="sub ok" x="96" y="178">新對話</text>
<text class="mono" x="116" y="222" text-anchor="middle">/clear</text>
</g>
<rect class="zone" x="240" y="40" width="240" height="200" rx="6"/>
<text x="360" y="30" text-anchor="middle">方案用量</text>
<text class="mono" x="360" y="84" text-anchor="middle" data-s="=3">/usage</text>
<text class="sub" x="450" y="106" text-anchor="middle">上限</text>
<rect class="fill-local" x="272" y="122" width="110" height="26" rx="3" data-s="=1"/>
<rect class="fill-bad" x="272" y="122" width="176" height="26" rx="3" data-s="2-3"/>
<rect class="fill-ok" x="272" y="122" width="30" height="26" rx="3" data-s="4"/>
<rect class="box" x="270" y="120" width="180" height="30" rx="4" style="fill:none" data-hl="3"/>
<path class="line" d="M450 112 V 158"/>
<text class="sub" x="360" y="178" text-anchor="middle">用了多少</text>
<text class="sub ok" x="360" y="204" text-anchor="middle" data-s="4">重置後重新累計</text>
<rect class="zone" x="504" y="40" width="200" height="200" rx="6"/>
<text x="604" y="30" text-anchor="middle">接下來</text>
<g data-s="4">
<use class="local" xlink:href="#i-undo" x="520" y="64" width="36" height="36"/>
<text x="566" y="88">等重置</text>
<use class="remote" xlink:href="#i-globe" x="520" y="130" width="36" height="36"/>
<text class="mono" x="566" y="146">/usage-credits</text>
<text class="sub" x="566" y="166">瀏覽器開加購頁</text>
</g>
</svg>
<ol class="anim-steps">
<li>對話越長、讀的檔越多，用量消耗越快（未驗證）。</li>
<li>用到方案上限，<b>Claude Code</b> 就停下來，要等一段時間。</li>
<li>輸入 <code>/usage</code>，看方案上限已經用了多少。</li>
<li>不急就等重置；急的話用 <code>/usage-credits</code> 加購額度。</li>
<li>換不相干的工作，先 <code>/clear</code> 開新對話，不帶舊對話跑。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Claude Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Claude Code 操作：到上限後輸入 /usage 看用量條，用 /usage-credits 開加購頁，換工作用 /clear">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="30" style="fill:#262626"/>
<rect x="8" y="5" width="150" height="25" rx="4" style="fill:#0c0c0c"/>
<rect x="20" y="14" width="80" height="8" rx="2" style="fill:#555555"/>
<text x="640" y="20" style="fill:#9a9a9a">—</text><text x="666" y="20" style="fill:#9a9a9a">☐</text><text x="692" y="20" style="fill:#9a9a9a">✕</text>
<text class="cc-accent" x="14" y="52">✻ Claude Code</text>
<g data-s="1-4">
<text class="t-dim" x="14" y="80">&gt;</text>
<rect x="30" y="72" width="240" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="14" y="104">●</text>
<rect x="30" y="96" width="320" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="30" y="112" width="260" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t-dim" x="14" y="144">&gt;</text>
<rect x="30" y="136" width="200" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="10" y="160" width="340" height="34" rx="3" style="fill:none;stroke:none" data-hl="1"/>
<text class="t-warn" x="14" y="176">⚠</text>
<rect x="30" y="168" width="300" height="9" rx="2" style="fill:#6b5f45"/>
<rect x="30" y="182" width="200" height="9" rx="2" style="fill:#6b5f45"/>
</g>
<g data-s="3-4">
<rect class="cc-box-dim" x="10" y="204" width="700" height="150" rx="4"/>
<rect x="24" y="218" width="160" height="8" rx="2" style="fill:#6a6a6a"/>
<rect x="24" y="240" width="120" height="8" rx="2" style="fill:#4a4a4a"/>
<rect x="24" y="254" width="400" height="12" rx="2" style="fill:none;stroke:#767676"/>
<rect x="24" y="254" width="400" height="12" rx="2" style="fill:#d97757"/>
<rect x="440" y="256" width="40" height="8" rx="2" style="fill:#4a4a4a"/>
<rect x="24" y="288" width="120" height="8" rx="2" style="fill:#4a4a4a"/>
<rect x="24" y="302" width="400" height="12" rx="2" style="fill:none;stroke:#767676"/>
<rect x="24" y="302" width="160" height="12" rx="2" style="fill:#d97757"/>
<rect x="440" y="304" width="40" height="8" rx="2" style="fill:#4a4a4a"/>
<rect x="18" y="234" width="470" height="88" rx="3" style="fill:none;stroke:none" data-hl="3"/>
</g>
<g data-s="=4">
<rect class="g-box" x="480" y="226" width="226" height="120" rx="6"/>
<rect class="g-head" x="480" y="226" width="226" height="26" rx="6"/>
<rect class="g-box" x="500" y="232" width="150" height="14" rx="7"/>
<rect class="v-code" x="494" y="266" width="150" height="8" rx="2"/>
<rect class="v-code" x="494" y="282" width="110" height="8" rx="2"/>
<rect class="g-btn" x="494" y="306" width="90" height="24" rx="4"/>
</g>
<g data-s="5">
<text class="t-dim" x="14" y="80">&gt; /clear</text>
</g>
<rect class="cc-box-dim" x="10" y="372" width="700" height="30" rx="4" data-hl="2"/>
<text class="t-dim" x="20" y="391">&gt;</text>
<text class="t" x="34" y="391" data-s="=2">/usage</text>
<text class="t" x="34" y="391" data-s="=4">/usage-credits</text>
<rect class="t-caret" x="34" y="380" width="7" height="13" data-s="=1"/>
<rect class="t-caret" x="80" y="380" width="7" height="13" data-s="=2"/>
<rect class="t-caret" x="34" y="380" width="7" height="13" data-s="=3"/>
<rect class="t-caret" x="134" y="380" width="7" height="13" data-s="=4"/>
<rect class="t-caret" x="34" y="380" width="7" height="13" data-s="5"/>
<g data-s="=2"><circle class="v-click" cx="300" cy="386" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="386" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="386" r="14"/></g>
<g data-at="1:-100,-214 3:0,-128">
<path class="v-cursor" transform="translate(300,386)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>Claude Code</b> 停下來，告訴你已經到用量上限。</li>
<li>在輸入框打 <code>/usage</code>，按 Enter。</li>
<li>出現用量條：看方案上限已經用了多少。</li>
<li>急的話打 <code>/usage-credits</code>：瀏覽器打開加購額度的設定頁。</li>
<li>換不相干的工作前，打 <code>/clear</code> 開新對話。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>/usage 畫面｜輸入 <code>/usage</code> 後｜框用量條</div>

Claude Code 停下來，告訴你已經到用量上限，要等一段時間才能繼續。

## 原因

Claude 的付費方案有用量上限，到了就要等重置或加購額度；各方案上限不同 [A10][A12]。對話越長、讀的檔越多，用量消耗越快（未驗證）。

## 解法

1. 輸入 `/usage`，看方案上限已經用了多少 [A10]。
2. 不急就等重置後再繼續；急的話輸入 `/usage-credits`，會在瀏覽器打開加購額度的設定頁 [A10]。
3. 方案與上限以 [Claude 官方價格頁](https://claude.com/pricing) 為準 [A12]。
4. 換不相干的工作時先輸入 `/clear` 開新對話，不帶著舊對話跑 [A10]。

```text
/usage
/clear
```

## 預防

大工作開始前先 `/usage` 看一下還剩多少。

## 來源

- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
- [A12] Claude：Pricing — <https://claude.com/pricing>（官方）
