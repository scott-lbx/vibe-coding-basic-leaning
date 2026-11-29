---
slug: gh-script-errors
type: concept
title: 元件變紅：錯誤在哪看、怎麼複製給 AI
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH4]
priority: P1
related: [gh-script, ai-rhino-version, ai-verify, gh-r-pkg, gh-path]
---

# 元件變紅：錯誤在哪看、怎麼複製給 AI

**元件變紅時，完整錯誤原文在編輯器輸出區；整段複製，附上 Rhino 版本貼給 AI。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="元件變紅後，到編輯器輸出區拿完整錯誤原文，附上版本與語言貼給 AI">
<rect class="zone" x="16" y="40" width="210" height="190" rx="6" data-hl="1"/>
<text x="121" y="30" text-anchor="middle">畫布</text>
<text class="sub" x="121" y="252" text-anchor="middle">跟一般電池出錯一樣</text>
<rect class="zone" x="250" y="40" width="220" height="190" rx="6" data-hl="2"/>
<text x="360" y="30" text-anchor="middle">編輯器輸出區</text>
<text class="sub" x="360" y="252" text-anchor="middle">完整錯誤原文</text>
<rect class="zone" x="494" y="40" width="210" height="190" rx="6" data-hl="3-4"/>
<text x="599" y="30" text-anchor="middle">AI</text>
<text class="sub" x="599" y="252" text-anchor="middle">附版本、語言、原文</text>
<use class="bad" xlink:href="#i-gh-comp" x="66" y="76" width="90" height="90"/>
<use class="bad" xlink:href="#i-chat" x="146" y="54" width="44" height="44"/>
<text class="sub bad" x="121" y="196" text-anchor="middle">變紅＋氣泡</text>
<use xlink:href="#i-editor" x="320" y="56" width="80" height="80"/>
<g data-s="=2">
<path class="arrow mute flow" d="M172 122 H 300" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="236" y="112" text-anchor="middle">雙擊</text>
</g>
<g data-s="2" data-at="1:-240,0 2:-240,0">
<use class="bad" xlink:href="#i-file" x="520" y="148" width="44" height="44"/>
<text class="sub bad" x="542" y="210" text-anchor="middle">錯誤原文</text>
</g>
<g data-s="=3">
<path class="arrow mute flow" d="M412 170 H 508" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="460" y="160" text-anchor="middle">整段複製</text>
</g>
<use class="ai" xlink:href="#i-robot" x="564" y="56" width="70" height="70"/>
<g data-s="1-2">
<use class="bad" xlink:href="#i-chat" x="512" y="146" width="40" height="40"/>
<text x="560" y="172">「它壞了」</text>
<text class="sub bad" x="599" y="212" text-anchor="middle">AI 只能猜</text>
</g>
<g data-s="3">
<text class="mono" x="580" y="162">Rhino 9</text>
<text class="mono" x="580" y="180">GH1</text>
<text class="mono" x="580" y="198">Python 3</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="638" y="62" width="40" height="40"/>
<text class="sub ok" x="658" y="120" text-anchor="middle">找到原因</text>
</g>
</svg>
<ol class="anim-steps">
<li>元件變紅、冒氣泡。只跟 AI 說「它壞了」，AI 只能猜。</li>
<li>雙擊元件，完整錯誤原文在編輯器的輸出區（位置未驗證）。</li>
<li>整段複製（能否直接複製未驗證），附上 Rhino 版本與語言貼給 AI。</li>
<li>AI 拿到版本、語言與原文，才找得到原因。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Grasshopper 操作：元件變紅出現氣泡，雙擊打開編輯器，在輸出區複製錯誤原文，照範本貼給 AI">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-bar" x="0.5" y="30" width="719" height="26"/>
<rect class="v-code" x="12" y="39" width="40" height="8" rx="2"/><rect class="v-code" x="64" y="39" width="40" height="8" rx="2"/><rect class="v-code" x="116" y="39" width="40" height="8" rx="2"/><rect class="v-code" x="168" y="39" width="40" height="8" rx="2"/>
<rect class="gh-canvas" x="0.5" y="56" width="719" height="363.5"/>
<path class="gh-grid" d="M0.5 116H719.5M0.5 176H719.5M0.5 236H719.5M0.5 296H719.5M0.5 356H719.5M60 56V419.5M120 56V419.5M180 56V419.5M240 56V419.5M300 56V419.5M360 56V419.5M420 56V419.5M480 56V419.5M540 56V419.5M600 56V419.5M660 56V419.5"/>
<rect class="gh-comp" x="40" y="150" width="60" height="30" rx="4"/>
<rect class="v-code" x="50" y="161" width="36" height="8" rx="2"/>
<circle class="gh-port" cx="100" cy="165" r="4"/>
<path class="gh-wire" d="M104 165 C 125 165, 125 152, 146 152"/>
<rect class="gh-comp-err" x="150" y="130" width="110" height="70" rx="6" data-hl="1"/>
<circle class="gh-port" cx="150" cy="152" r="4"/><circle class="gh-port" cx="150" cy="178" r="4"/>
<circle class="gh-port" cx="260" cy="165" r="4"/>
<rect class="v-code" x="158" y="148" width="14" height="8" rx="2"/><rect class="v-code" x="158" y="174" width="14" height="8" rx="2"/><rect class="v-code" x="238" y="161" width="14" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-py" x="181" y="141" width="48" height="48"/>
<path class="gh-bubble" d="M214 119 L 208 130 L 226 119"/>
<rect class="gh-bubble" x="200" y="92" width="96" height="28" rx="4" data-hl="1-2"/>
<rect class="fill-bad" x="208" y="100" width="12" height="12" rx="6"/>
<rect class="v-code" x="226" y="100" width="60" height="5" rx="2"/><rect class="v-code" x="226" y="109" width="44" height="5" rx="2"/>
<g data-s="=2">
<rect class="m-box" x="264" y="118" width="180" height="50" rx="3"/>
<rect class="v-code" x="274" y="128" width="150" height="6" rx="2"/><rect class="v-code" x="274" y="140" width="120" height="6" rx="2"/><rect class="v-code" x="274" y="152" width="140" height="6" rx="2"/>
</g>
<g data-s="3">
<rect class="v-frame" x="320" y="66" width="388" height="340" rx="4"/>
<rect class="v-bar" x="320.5" y="66.5" width="387" height="26"/>
<rect class="v-code" x="464" y="75" width="100" height="8" rx="2"/>
<text class="v-dim" x="690" y="84">✕</text>
<rect class="v-bar" x="320.5" y="92.5" width="387" height="22"/>
<rect class="v-code" x="330" y="100" width="30" height="7" rx="2"/><rect class="v-code" x="370" y="100" width="30" height="7" rx="2"/><rect class="v-code" x="410" y="100" width="30" height="7" rx="2"/>
<text class="v-dim" x="344" y="136" text-anchor="end">1</text><rect class="v-code2" x="354" y="128" width="90" height="8" rx="2"/>
<text class="v-dim" x="344" y="154" text-anchor="end">2</text><rect class="v-code" x="354" y="146" width="220" height="8" rx="2"/>
<text class="v-dim" x="344" y="172" text-anchor="end">3</text><rect class="v-code" x="354" y="164" width="260" height="8" rx="2"/>
<text class="v-dim" x="344" y="190" text-anchor="end">4</text><rect class="v-code" x="354" y="182" width="180" height="8" rx="2"/>
<text class="v-dim" x="344" y="208" text-anchor="end">5</text><rect class="v-code" x="354" y="200" width="230" height="8" rx="2"/>
<rect class="v-bar" x="320.5" y="240" width="387" height="22"/>
<rect class="v-code" x="330" y="247" width="50" height="8" rx="2"/>
<rect class="m-sel" x="328" y="268" width="356" height="92" data-s="4"/>
<rect x="334" y="276" width="300" height="8" rx="2" style="fill:#e3b5b5"/>
<rect x="334" y="294" width="340" height="8" rx="2" style="fill:#e3b5b5"/>
<rect x="334" y="312" width="260" height="8" rx="2" style="fill:#e3b5b5"/>
<rect x="334" y="330" width="320" height="8" rx="2" style="fill:#e3b5b5"/>
<rect x="334" y="348" width="200" height="8" rx="2" style="fill:#e3b5b5"/>
</g>
<g data-s="=4">
<rect class="m-box" x="600" y="370" width="70" height="24" rx="3"/>
<text class="m-t" x="635" y="386" text-anchor="middle">Ctrl+C</text>
</g>
<g data-s="5">
<rect class="v-frame" x="24" y="238" width="290" height="166" rx="4"/>
<rect class="v-bar" x="24.5" y="238.5" width="289" height="24"/>
<use class="v-icon" xlink:href="#i-chat" x="32" y="242" width="16" height="16"/>
<rect class="v-code" x="56" y="246" width="80" height="8" rx="2"/>
<rect class="v-input" x="34" y="272" width="270" height="122" rx="3" data-hl="5"/>
<text x="44" y="292" style="font-size:11px">環境：Rhino 9、GH1、Python 3 Script 元件</text>
<text x="44" y="312" style="font-size:11px">我想做：（一句話）</text>
<text x="44" y="332" style="font-size:11px">錯誤原文：</text>
<rect x="44" y="342" width="220" height="7" rx="2" style="fill:#e3b5b5"/>
<rect x="44" y="354" width="240" height="7" rx="2" style="fill:#e3b5b5"/>
<rect x="44" y="366" width="180" height="7" rx="2" style="fill:#e3b5b5"/>
<rect x="44" y="378" width="210" height="7" rx="2" style="fill:#e3b5b5"/>
</g>
<g data-s="=3"><circle class="v-click" cx="205" cy="180" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="660" cy="352" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="290" cy="320" r="12"/></g>
<g data-at="1:10,-90 2:-40,-214 3:-85,-140 4:370,32">
<path class="v-cursor" transform="translate(290,320)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>畫布上的 Script 元件變紅、冒出氣泡，跟一般電池出錯一樣。</li>
<li>滑鼠移到<b>氣泡</b>上，看錯誤訊息。</li>
<li>在元件上雙擊，打開編輯器。</li>
<li>在<b>輸出區</b>選取整段錯誤，按 <code>Ctrl+C</code>（位置與能否複製未驗證）。</li>
<li>照範本貼給 AI：附上 Rhino 版本、語言與錯誤原文。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>GH 畫布｜Script 元件變紅、出現氣泡｜框氣泡訊息</div>

<div class="shot-todo"><b>②</b>Script 元件的編輯器｜執行後的錯誤輸出｜框可複製的錯誤原文</div>

## 說明

| 看哪裡 | 看到什麼 |
|---|---|
| 畫布上的元件 | 變紅＋氣泡，跟一般電池出錯一樣；滑鼠移到氣泡上看訊息 |
| 雙擊打開的編輯器 | 輸出區的完整錯誤原文（位置未驗證） |

複製給 AI 的方法：在編輯器輸出區選取整段錯誤，按 Ctrl+C（是否能直接選取複製未驗證）。只貼「它壞了」AI 只能猜；附上版本、語言與原文，它才找得到原因。

貼給 AI 的範本：

```text
環境：Rhino 9、GH1、Python 3 Script 元件
我想做：（一句話）
錯誤原文：（整段貼上，不要自己改寫）
```

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [#load、# env: 找不到檔：路徑寫法](gh-path.md)
- [Python 3 failed initialization／environment is corrupted](gh-init-failed.md)
- [AI 不知道我用哪版 Rhino](../ai/ai-rhino-version.md)
- [AI 說測過了，GH 跑出來不對](../ai/ai-verify.md)

## 來源

- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
