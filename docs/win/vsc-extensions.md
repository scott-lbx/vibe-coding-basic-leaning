---
slug: vsc-extensions
type: concept
title: 要裝的擴充套件：Python、C# Dev Kit
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V11, V12]
priority: P1
related: [vsc-settings, py-no-module, gh-autocomplete]
---

# 要裝的擴充套件：Python、C# Dev Kit

**寫 Python 裝 Python 擴充，寫 C# 裝 C# Dev Kit；認明發行者是 Microsoft。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="擴充套件替 VS Code 加功能：Python 擴充帶進三個套件，C# Dev Kit 另外要 .NET SDK">
<use class="local" xlink:href="#i-editor" x="28" y="110" width="72" height="72"/>
<text class="sub" x="64" y="200" text-anchor="middle">VS Code</text>
<g data-s="=1">
<path class="arrow local flow" d="M104 146 H 284" marker-end="url(#a-arrow-local)"/>
<use class="local" xlink:href="#i-box" x="290" y="112" width="60" height="60"/>
<text class="sub" x="320" y="194" text-anchor="middle">擴充套件（外掛）</text>
</g>
<g data-s="2">
<path class="arrow local" d="M104 130 C 140 130, 140 85, 166 85" marker-end="url(#a-arrow-local)"/>
<rect class="box local" x="170" y="24" width="300" height="122" rx="6" data-hl="2"/>
<use class="local" xlink:href="#i-py" x="184" y="40" width="48" height="48"/>
<text class="big" x="244" y="62">Python</text>
<text class="mono" x="244" y="88">ms-python.python</text>
<path class="thin" d="M470 85 H 496" marker-end="url(#a-arrow-mute)"/>
<rect class="box" x="500" y="30" width="204" height="28" rx="4"/>
<text x="512" y="50">Pylance</text>
<rect class="box" x="500" y="66" width="204" height="28" rx="4"/>
<text x="512" y="86">Python Debugger</text>
<rect class="box" x="500" y="102" width="204" height="28" rx="4"/>
<text x="512" y="122">Python Environments</text>
</g>
<g data-s="3">
<path class="arrow local" d="M104 160 C 140 160, 140 220, 166 220" marker-end="url(#a-arrow-local)"/>
<rect class="box local" x="170" y="164" width="300" height="112" rx="6" data-hl="3"/>
<use class="local" xlink:href="#i-cs" x="184" y="178" width="48" height="48"/>
<text class="big" x="244" y="200">C# Dev Kit</text>
<text class="mono" x="244" y="226">ms-dotnettools.csdevkit</text>
<path class="thin" d="M470 215 H 496" marker-end="url(#a-arrow-mute)"/>
<rect class="zone" x="500" y="190" width="204" height="52" rx="6"/>
<text x="602" y="212" text-anchor="middle">.NET SDK</text>
<text class="sub" x="602" y="232" text-anchor="middle">另外要裝</text>
</g>
<g data-s="4">
<text class="sub ok" x="244" y="124">發行者 Microsoft</text>
<text class="sub ok" x="244" y="260">發行者 Microsoft</text>
</g>
</svg>
<ol class="anim-steps">
<li>擴充套件是替 VS Code 加功能的外掛。</li>
<li>寫 Python 裝 <b>Python</b>，自動帶 Pylance 等三個進來。</li>
<li>寫 C# 裝 <b>C# Dev Kit</b>，另外要裝 .NET SDK。</li>
<li>認明 ID 與發行者 Microsoft，不要只看名稱就裝。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code Extensions 面板：搜尋 Python，認明 ms-python.python 與 Microsoft 後按 Install">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="190" width="36" height="36" rx="4" data-hl="1"/>
<rect x="0.5" y="190" width="2.5" height="36" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<rect x="13" y="202" width="8" height="8"/><rect x="13" y="212" width="8" height="8"/><rect x="23" y="212" width="8" height="8"/>
<rect x="24" y="198" width="8" height="8" transform="rotate(45 28 202)"/>
</g>
<rect class="v-side" x="46.5" y="30" width="289.5" height="366"/>
<text class="v-head" x="60" y="50">EXTENSIONS</text>
<rect class="v-input" x="58" y="62" width="266" height="26" rx="2" data-hl="2"/>
<rect class="v-code" x="68" y="71" width="120" height="8" rx="2" data-s="=1"/>
<text x="68" y="80" style="fill:#1f1f1f" data-s="2">Python</text>
<line class="v-caret" x1="112" y1="68" x2="112" y2="83" data-s="=2"/>
<g data-s="=1">
<rect class="v-code" x="60" y="108" width="36" height="36" rx="4"/>
<rect class="v-code2" x="106" y="110" width="100" height="9" rx="2"/>
<rect class="v-code" x="106" y="126" width="180" height="7" rx="2"/>
<rect class="v-code" x="106" y="142" width="70" height="7" rx="2"/>
</g>
<g data-s="2">
<rect class="v-row" x="50" y="98" width="282" height="60" data-hl="3"/>
<use class="v-icon-on" xlink:href="#i-py" x="58" y="106" width="40" height="40"/>
<text x="106" y="116" style="font-weight:700">Python</text>
<text class="v-dim" x="160" y="116">ms-python.python</text>
<rect class="v-code" x="106" y="124" width="180" height="7" rx="2"/>
<text x="106" y="149" style="font-size:11px">Microsoft</text>
<rect class="v-btn" x="268" y="136" width="56" height="18" rx="2"/>
<text class="v-btn-t" x="296" y="149" text-anchor="middle">Install</text>
</g>
<rect class="v-code" x="60" y="170" width="36" height="36" rx="4"/>
<rect class="v-code2" x="106" y="172" width="120" height="9" rx="2"/>
<rect class="v-code" x="106" y="188" width="170" height="7" rx="2"/>
<rect class="v-code" x="106" y="204" width="60" height="7" rx="2"/>
<rect class="v-code" x="60" y="232" width="36" height="36" rx="4"/>
<rect class="v-code2" x="106" y="234" width="90" height="9" rx="2"/>
<rect class="v-code" x="106" y="250" width="190" height="7" rx="2"/>
<rect class="v-code" x="106" y="266" width="80" height="7" rx="2"/>
<rect class="v-code" x="60" y="294" width="36" height="36" rx="4"/>
<rect class="v-code2" x="106" y="296" width="110" height="9" rx="2"/>
<rect class="v-code" x="106" y="312" width="150" height="7" rx="2"/>
<rect class="v-code" x="106" y="328" width="70" height="7" rx="2"/>
<rect class="v-bar" x="336" y="30" width="383.5" height="30"/>
<rect x="336" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="344" y="37" width="16" height="16"/>
<rect class="v-code" x="366" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="360" y="84" width="120" height="9" rx="2"/>
<rect class="v-code" x="360" y="104" width="240" height="9" rx="2"/>
<rect class="v-code" x="380" y="124" width="200" height="9" rx="2"/>
<rect class="v-code" x="380" y="144" width="280" height="9" rx="2"/>
<rect class="v-code2" x="360" y="174" width="90" height="9" rx="2"/>
<rect class="v-code" x="380" y="194" width="220" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="=1"><circle class="v-click" cx="23" cy="208" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="150" cy="75" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="296" cy="145" r="12"/></g>
<g data-at="1:-273,63 2:-146,-70 3:-124,7">
<path class="v-cursor" transform="translate(296,145)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點左側的 <b>Extensions</b> 圖示。</li>
<li>上方搜尋欄打名稱 <code>Python</code>。</li>
<li>認明 ID <code>ms-python.python</code> 與發行者 <b>Microsoft</b>。</li>
<li>確認無誤再按 <b>Install</b>。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Extensions 面板｜搜 Python｜框 ms-python.python 與發行者</div>

## 說明

| 要寫 | 裝這個 | ID（認明這串） | 一起帶進來／另外要 |
|---|---|---|---|
| Python | Python | `ms-python.python` | 自動帶 Pylance、Python Debugger、Python Environments |
| C# | C# Dev Kit | `ms-dotnettools.csdevkit` | 另外要裝 .NET SDK |

擴充套件（替 VS Code 加功能的外掛）在左側的 **Extensions** 面板裝：上方搜尋欄打名稱，認明 ID 與發行者 Microsoft 再按 **Install**，不要只看名稱就裝。

## 常見狀況

- [裝了套件還是黃線或 No module named](../py/py-no-module.md)
- [VS Code 裡沒有 Rhino 的自動完成](../gh/gh-autocomplete.md)
- [使用者設定與工作區設定](vsc-settings.md)

## 來源

- [V11] Marketplace：Python（ms-python.python）— <https://marketplace.visualstudio.com/items?itemName=ms-python.python>（官方）
- [V12] Marketplace：C# Dev Kit（ms-dotnettools.csdevkit）— <https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit>（官方）
