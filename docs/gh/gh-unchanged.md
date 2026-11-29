---
slug: gh-unchanged
type: problem
title: 在 VS Code 改了，GH 結果沒變
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [V8, RH2, RH3, RH10]
priority: P1
related: [gh-link, gh-path, vsc-settings]
---

# 在 VS Code 改了，GH 結果沒變

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="改了沒存，GH 讀到硬碟上的舊檔；存了之後 Rhino 還用記憶裡的舊版本，要清掉快取再重算">
<rect class="zone" x="16" y="40" width="160" height="190" rx="6" data-hl="1-2"/>
<text x="96" y="30" text-anchor="middle">VS Code</text>
<text class="sub" x="96" y="252" text-anchor="middle">編輯中的檔</text>
<rect class="zone" x="200" y="40" width="160" height="190" rx="6" data-hl="2"/>
<text x="280" y="30" text-anchor="middle">硬碟</text>
<text class="sub" x="280" y="252" text-anchor="middle">GH 讀的是這裡</text>
<rect class="zone" x="384" y="40" width="160" height="190" rx="6" data-hl="3-4"/>
<text x="464" y="30" text-anchor="middle">Rhino 記憶</text>
<text class="sub" x="464" y="252" text-anchor="middle">快取：暫存起來重複用</text>
<rect class="zone" x="568" y="40" width="136" height="190" rx="6" data-hl="5"/>
<text x="636" y="30" text-anchor="middle">GH 結果</text>
<text class="sub" x="636" y="252" text-anchor="middle">重算後</text>
<use class="local" xlink:href="#i-editor" x="56" y="64" width="80" height="80"/>
<circle class="fill-local" cx="128" cy="72" r="7" data-s="=1"/>
<text class="sub bad" x="96" y="176" text-anchor="middle" data-s="=1">有圓點＝沒存</text>
<text class="sub ok" x="96" y="176" text-anchor="middle" data-s="2">已存檔</text>
<g data-s="=2">
<path class="arrow local flow" d="M140 104 H 248" marker-end="url(#a-arrow-local)"/>
<text class="mono local" x="193" y="94" text-anchor="middle">Ctrl+S</text>
</g>
<use class="mute" xlink:href="#i-file" x="252" y="76" width="56" height="56" data-s="=1"/>
<use class="local" xlink:href="#i-file" x="252" y="76" width="56" height="56" data-s="2"/>
<text class="sub" x="280" y="176" text-anchor="middle" data-s="=1">舊檔</text>
<text class="sub ok" x="280" y="176" text-anchor="middle" data-s="2">新檔</text>
<path class="arrow mute" d="M316 104 H 420" marker-end="url(#a-arrow-mute)"/>
<use class="bad" xlink:href="#i-box" x="436" y="76" width="56" height="56" data-s="1-3"/>
<use class="ok" xlink:href="#i-box" x="436" y="76" width="56" height="56" data-s="4"/>
<text class="sub bad" x="464" y="176" text-anchor="middle" data-s="1-3">舊版本</text>
<text class="sub ok" x="464" y="176" text-anchor="middle" data-s="4">清掉、重讀</text>
<text class="mono ok" x="464" y="204" text-anchor="middle" style="font-size:11px" data-s="4">Reload／Discard Cache</text>
<path class="arrow mute" d="M500 104 H 596" marker-end="url(#a-arrow-mute)"/>
<use class="bad" xlink:href="#i-gh-comp" x="606" y="70" width="64" height="64" data-s="1-4"/>
<use class="ok" xlink:href="#i-gh-comp" x="606" y="70" width="64" height="64" data-s="5"/>
<text class="sub bad" x="636" y="176" text-anchor="middle" data-s="1-4">還是舊的</text>
<text class="sub ok" x="636" y="176" text-anchor="middle" data-s="5">新結果</text>
</svg>
<ol class="anim-steps">
<li>改了還沒存（分頁有圓點）：硬碟上還是舊檔，GH 讀到舊的。</li>
<li>按 <code>Ctrl+S</code> 存檔，硬碟上換成新檔。</li>
<li>但 Rhino 還在用記憶裡的舊版本（快取），結果還是舊的。</li>
<li>清掉快取：Python 重新載入引擎，C# 用 <b>Discard Cache</b>。</li>
<li>回 GH 重算，讀到新版本（Python 是否因此重讀模組未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code＋Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="三個檢查：VS Code 分頁圓點、ScriptEditor 的 Tools 選單 Reload Python 3 (CPython) Engine、C# Script 元件右鍵 Discard Cache">
<rect class="v-frame" x="8" y="8" width="380" height="130" rx="6"/>
<rect class="v-bar" x="8.5" y="8.5" width="379" height="24"/>
<rect class="v-code" x="150" y="17" width="90" height="7" rx="2"/>
<rect class="v-bar" x="8.5" y="32.5" width="379" height="24"/>
<rect x="8.5" y="32.5" width="110" height="24" style="fill:#ffffff"/>
<rect class="v-row" x="9" y="33" width="109" height="23" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="14" y="37" width="14" height="14"/>
<rect class="v-code" x="32" y="41" width="40" height="7" rx="2"/>
<text x="74" y="49">.py</text>
<circle cx="104" cy="44" r="4" style="fill:#1f1f1f" data-s="=1"/>
<text class="v-dim" x="26" y="78" text-anchor="end">1</text><rect class="v-code2" x="36" y="70" width="90" height="8" rx="2"/>
<text class="v-dim" x="26" y="96" text-anchor="end">2</text><rect class="v-code" x="36" y="88" width="200" height="8" rx="2"/>
<text class="v-dim" x="26" y="114" text-anchor="end">3</text><rect class="v-code" x="48" y="106" width="160" height="8" rx="2"/>
<text class="v-dim" x="26" y="132" text-anchor="end">4</text><rect class="v-code" x="48" y="124" width="120" height="8" rx="2"/>
<g data-s="=2">
<rect class="m-box" x="300" y="70" width="70" height="24" rx="3"/>
<text class="m-t" x="335" y="86" text-anchor="middle">Ctrl+S</text>
</g>
<rect class="v-frame" x="8" y="150" width="380" height="262" rx="6"/>
<rect class="v-bar" x="8.5" y="150.5" width="379" height="24"/>
<text x="20" y="167">ScriptEditor</text>
<text class="v-dim" x="368" y="167">✕</text>
<rect class="v-bar" x="8.5" y="174.5" width="379" height="22"/>
<rect class="v-code" x="18" y="182" width="28" height="7" rx="2"/><rect class="v-code" x="58" y="182" width="28" height="7" rx="2"/><rect class="v-code" x="98" y="182" width="28" height="7" rx="2"/>
<rect class="v-row" x="132" y="176" width="42" height="19" rx="2" data-hl="3"/>
<text x="153" y="190" text-anchor="middle">Tools</text>
<rect class="v-code" x="186" y="182" width="28" height="7" rx="2"/>
<text class="v-dim" x="28" y="226" text-anchor="end">1</text><rect class="v-code2" x="38" y="218" width="80" height="8" rx="2"/>
<text class="v-dim" x="28" y="244" text-anchor="end">2</text><rect class="v-code2" x="38" y="236" width="150" height="8" rx="2"/>
<text class="v-dim" x="28" y="262" text-anchor="end">3</text>
<text class="v-dim" x="28" y="280" text-anchor="end">4</text><rect class="v-code" x="38" y="272" width="220" height="8" rx="2"/>
<text class="v-dim" x="28" y="298" text-anchor="end">5</text><rect class="v-code" x="38" y="290" width="260" height="8" rx="2"/>
<text class="v-dim" x="28" y="316" text-anchor="end">6</text><rect class="v-code" x="50" y="308" width="180" height="8" rx="2"/>
<text class="v-dim" x="28" y="334" text-anchor="end">7</text><rect class="v-code" x="50" y="326" width="200" height="8" rx="2"/>
<g data-s="3-4">
<rect class="m-box" x="132" y="196" width="240" height="100" rx="3"/>
<rect class="v-code" x="142" y="204" width="120" height="7" rx="2"/>
<rect class="v-code" x="142" y="222" width="150" height="7" rx="2"/>
<line class="m-sep" x1="136" y1="236" x2="368" y2="236"/>
<rect class="m-sel" x="134" y="242" width="236" height="20" data-s="=4"/>
<text class="m-t" x="142" y="256">Reload Python 3 (CPython) Engine</text>
<line class="m-sep" x1="136" y1="268" x2="368" y2="268"/>
<rect class="v-code" x="142" y="278" width="100" height="7" rx="2"/>
</g>
<rect class="v-frame" x="400" y="8" width="312" height="404" rx="6"/>
<rect class="v-bar" x="400.5" y="8.5" width="311" height="26"/>
<rect class="v-code" x="506" y="18" width="100" height="8" rx="2"/>
<rect class="gh-canvas" x="400.5" y="34.5" width="311" height="377"/>
<path class="gh-grid" d="M400.5 94H711.5M400.5 154H711.5M400.5 214H711.5M400.5 274H711.5M400.5 334H711.5M400.5 394H711.5M460 34.5V411.5M520 34.5V411.5M580 34.5V411.5M640 34.5V411.5M700 34.5V411.5"/>
<rect class="gh-comp" x="450" y="90" width="110" height="60" rx="6" data-hl="5"/>
<circle class="gh-port" cx="450" cy="110" r="4"/><circle class="gh-port" cx="450" cy="130" r="4"/><circle class="gh-port" cx="560" cy="120" r="4"/>
<use class="v-icon" xlink:href="#i-cs" x="487" y="102" width="36" height="36"/>
<rect class="gh-comp" x="450" y="300" width="110" height="60" rx="6"/>
<circle class="gh-port" cx="450" cy="320" r="4"/><circle class="gh-port" cx="450" cy="340" r="4"/><circle class="gh-port" cx="560" cy="330" r="4"/>
<use class="v-icon" xlink:href="#i-py" x="487" y="312" width="36" height="36"/>
<g data-s="5">
<rect class="m-box" x="506" y="124" width="190" height="110" rx="3"/>
<rect class="v-code" x="516" y="134" width="110" height="7" rx="2"/>
<rect class="v-code" x="516" y="152" width="90" height="7" rx="2"/>
<line class="m-sep" x1="510" y1="166" x2="692" y2="166"/>
<rect class="m-sel" x="508" y="172" width="186" height="20"/>
<text class="m-t" x="516" y="186">Discard Cache</text>
<line class="m-sep" x1="510" y1="198" x2="692" y2="198"/>
<rect class="v-code" x="516" y="208" width="120" height="7" rx="2"/>
<rect class="v-code" x="516" y="222" width="80" height="7" rx="2"/>
</g>
<g data-s="=3"><circle class="v-click" cx="153" cy="186" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="240" cy="252" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="580" cy="182" r="12"/></g>
<g data-at="1:-472,-132 2:-350,-72 3:-427,4 4:-340,70">
<path class="v-cursor" transform="translate(580,182)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>看 VS Code 分頁標題：有圓點就是還沒存。</li>
<li>按 <code>Ctrl+S</code>，圓點消失；也可打開 <b>File</b> &gt; <b>Auto Save</b>。</li>
<li>Python：在 <b>ScriptEditor</b> 點上方的 <b>Tools</b>。</li>
<li>選 <b>Reload Python 3 (CPython) Engine</b> 再重算（重讀模組未驗證）。</li>
<li>C#：元件按右鍵選 <b>Discard Cache</b>（只改外部 .cs 時是否必要未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 分頁｜檔案改了還沒存｜框分頁標題上的圓點</div>

<div class="shot-todo"><b>②</b>ScriptEditor 的 Tools 選單｜展開｜框 Reload Python 3 (CPython) Engine</div>

<div class="shot-todo"><b>③</b>C# Script 元件右鍵選單｜展開｜框 Discard Cache</div>

在 VS Code 改了 `.py` 或 `.cs`，回 GH 重算，結果還是舊的，也沒有錯誤。

## 原因

檔案還沒存，GH 讀到的是硬碟上的舊檔；或已經存了，但 Rhino 還在用記憶裡的舊版本：Python 會快取（暫存起來重複用）已 import 的模組，C# 元件會快取編譯好的結果。

## 解法

1. 看 VS Code 分頁標題：有圓點就是還沒存，按 Ctrl+S；之後可打開 **File** > **Auto Save** 自動存檔 [V8]。
2. Python：在 ScriptEditor（雙擊元件開的編輯器）點 **Tools** > **Reload Python 3 (CPython) Engine** 再回 GH 重算 [RH3]；元件是否因此重讀模組（未驗證），不行就請 AI 加一行 `importlib.reload(模組)`。
3. C#：在 C# Script 元件上按右鍵選 **Discard Cache**，強制重新編譯 [RH10]；只改外部 `.cs` 時是否一定要這一步，還沒測過（未驗證）。
4. 還是沒變：確認 `#load`、`# env:` 指到的就是你正在改的那個檔（見 [路徑寫法](gh-path.md)）。

## 預防

打開 VS Code 的 **Auto Save**，改完一律先看分頁上有沒有圓點。

## 來源

- [V8] VS Code：Basic Editing（Save／Auto Save）— <https://code.visualstudio.com/docs/editing/codebasics>（官方）
- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH3] Rhino Developer：Python 3 in Rhino — <https://developer.rhino3d.com/guides/rhinopython/python-3-in-rhino>（官方）
- [RH10] Rhino Developer：Grasshopper C# Script Component — <https://developer.rhino3d.com/guides/scripting/scripting-gh-csharp>（官方）
