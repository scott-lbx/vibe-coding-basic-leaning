---
slug: gh-r-pkg
type: problem
title: GH 的 Python 說 No module named 'numpy'
area: gh
rhino: [8, 9]
errors:
  - "ModuleNotFoundError: No module named 'numpy'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH2, RH3, RH4, RH5]
priority: P1
related: [gh-runtime, gh-pep723, py-three, py-build-failed, py-no-module]
---

# GH 的 Python 說 No module named 'numpy'

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="系統 Python 裝的 numpy，Rhino 內建 Python 看不到；加 #r: numpy 後由 pip 從網路裝進 Rhino">
<rect class="zone" x="16" y="40" width="180" height="190" rx="6" data-hl="2"/>
<text x="106" y="30" text-anchor="middle">系統 Python</text>
<text class="sub" x="106" y="252" text-anchor="middle">含 VS Code 的 .venv</text>
<rect class="zone" x="230" y="40" width="300" height="190" rx="6" data-hl="3"/>
<text x="380" y="30" text-anchor="middle">Rhino 內建 Python</text>
<text class="sub" x="380" y="252" text-anchor="middle">GH 的 Script 元件用這個</text>
<rect class="zone" x="564" y="40" width="140" height="190" rx="6" data-hl="4"/>
<text x="634" y="30" text-anchor="middle">網路</text>
<text class="sub" x="634" y="252" text-anchor="middle">pip 從這裡下載</text>
<g class="local">
<use xlink:href="#i-box" x="78" y="84" width="56" height="56"/>
<text class="sub" x="106" y="160" text-anchor="middle">numpy</text>
</g>
<use xlink:href="#i-gh-comp" x="252" y="78" width="72" height="72"/>
<text class="sub" x="288" y="168" text-anchor="middle">Python 3 Script</text>
<use class="bad" xlink:href="#i-no" x="312" y="64" width="32" height="32" data-s="1-3"/>
<text class="sub bad" x="288" y="200" text-anchor="middle" data-s="1-3">找不到 numpy</text>
<use class="ok" xlink:href="#i-ok" x="312" y="64" width="32" height="32" data-s="4"/>
<text class="sub ok" x="288" y="200" text-anchor="middle" data-s="4">重算成功</text>
<g data-s="=2">
<path class="arrow bad" d="M140 112 H 242" marker-end="url(#a-arrow-bad)"/>
<text class="sub bad" x="190" y="100" text-anchor="middle">看不到</text>
</g>
<g data-s="3">
<rect class="box" x="370" y="66" width="140" height="44" rx="4"/>
<text class="mono" x="440" y="93" text-anchor="middle">#r: numpy</text>
<path class="thin" d="M370 88 H 330"/>
</g>
<use class="remote" xlink:href="#i-globe" x="606" y="76" width="56" height="56"/>
<g data-s="4">
<path class="arrow ok flow" d="M606 124 C 570 160, 530 172, 474 172" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="634" y="170" text-anchor="middle">自動下載</text>
<g class="ok">
<use xlink:href="#i-box" x="420" y="146" width="48" height="48"/>
<text class="sub" x="444" y="212" text-anchor="middle">numpy</text>
</g>
</g>
</svg>
<ol class="anim-steps">
<li>Script 元件報錯：Rhino 內建的 Python 裡沒有 numpy。</li>
<li>你在系統 Python 或 <b>.venv</b> 裝的套件，Rhino 看不到。</li>
<li>在編輯器 <code>#! python 3</code> 下一行加 <code>#r: numpy</code>。</li>
<li>回 GH 重算：第一次會用 pip 從網路下載安裝，裝好就能跑。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Grasshopper 操作：紅色的 Python 3 Script 元件，雙擊打開編輯器加上 #r: numpy，重算後恢復正常">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="360" y="20" text-anchor="middle">Grasshopper</text>
<rect class="gh-canvas" x="0.5" y="30.5" width="719" height="389"/>
<path class="gh-grid" fill="none" d="M0 130H720M0 230H720M0 330H720M120 31V420M240 31V420M360 31V420M480 31V420M600 31V420"/>
<rect class="v-row" x="44" y="104" width="112" height="72" rx="7" data-hl="2"/>
<rect class="gh-comp" x="50" y="110" width="100" height="60" rx="5"/>
<rect class="gh-comp-err" x="50" y="110" width="100" height="60" rx="5" data-s="1-3"/>
<circle class="gh-port" cx="50" cy="128" r="4"/>
<circle class="gh-port" cx="50" cy="152" r="4"/>
<circle class="gh-port" cx="150" cy="140" r="4"/>
<use xlink:href="#i-py" x="80" y="120" width="40" height="40"/>
<text class="gh-t" x="100" y="192" text-anchor="middle">Python 3 Script</text>
<g data-s="1-3">
<rect class="gh-bubble" x="40" y="72" width="306" height="26" rx="4" data-hl="1"/>
<text class="gh-t" x="50" y="89">ModuleNotFoundError: No module named 'numpy'</text>
</g>
<g data-s="4">
<path class="gh-wire" d="M154 140 C 190 140, 190 232, 230 232"/>
<rect class="gh-panel" x="230" y="205" width="110" height="60" data-hl="4"/>
<rect class="v-code" x="240" y="218" width="80" height="8" rx="2"/>
<rect class="v-code" x="240" y="234" width="60" height="8" rx="2"/>
<rect class="v-code" x="240" y="250" width="70" height="8" rx="2"/>
</g>
<g data-s="2-3">
<rect class="v-frame" x="380" y="50" width="320" height="300" rx="4"/>
<rect class="v-bar" x="380" y="50" width="320" height="26"/>
<rect class="v-code" x="392" y="59" width="110" height="9" rx="2"/>
<text class="v-dim" x="684" y="68" text-anchor="middle">✕</text>
<text class="v-dim" x="404" y="104" text-anchor="end">1</text>
<text x="414" y="104" style="font-family:Consolas,monospace">#! python 3</text>
<text class="v-dim" x="404" y="124" text-anchor="end">2</text>
<rect class="v-row" x="410" y="110" width="200" height="19" data-hl="3"/>
<text x="414" y="124" style="font-family:Consolas,monospace" data-s="3">#r: numpy</text>
<line class="v-caret" x1="477" y1="112" x2="477" y2="128" data-s="=3"/>
<text class="v-dim" x="404" y="144" text-anchor="end">3</text>
<text class="v-dim" x="404" y="164" text-anchor="end">4</text>
<text class="v-dim" x="404" y="184" text-anchor="end">5</text>
<text class="v-dim" x="404" y="204" text-anchor="end">6</text>
<text class="v-dim" x="404" y="224" text-anchor="end">7</text>
<text class="v-dim" x="404" y="244" text-anchor="end">8</text>
<g data-at="2:0,-20">
<rect class="v-code" x="414" y="136" width="110" height="9" rx="2"/>
<rect class="v-code" x="414" y="156" width="160" height="9" rx="2"/>
<rect class="v-code2" x="414" y="196" width="90" height="9" rx="2"/>
<rect class="v-code" x="430" y="216" width="200" height="9" rx="2"/>
<rect class="v-code" x="430" y="236" width="140" height="9" rx="2"/>
</g>
</g>
<g data-s="=2"><circle class="v-click" cx="100" cy="140" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="490" cy="118" r="12"/></g>
<g data-at="1:30,-225 2:-200,-190 3:190,-212">
<path class="v-cursor" transform="translate(300,330)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>元件變紅，氣泡寫 <code>ModuleNotFoundError</code>。</li>
<li>雙擊 <b>Python 3 Script</b> 元件，打開編輯器。</li>
<li>在 <code>#! python 3</code> 下一行加 <code>#r: numpy</code>。</li>
<li>回 GH 重算：第一次會用 pip 下載安裝，等一下就不紅了。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>Python 3 Script 元件｜紅色氣泡 ModuleNotFoundError｜框氣泡訊息</div>

<div class="shot-todo"><b>②</b>Python 3 Script 元件的編輯器｜加上 #r: numpy｜框那一行</div>

```text
ModuleNotFoundError: No module named 'numpy'
```

## 原因

Rhino 用的是自己內建的 Python，你在系統 Python 或 VS Code 的 `.venv`（專案專用的 Python 環境）裝的套件，它看不到（見 [三個 Python](../py/py-three.md)）。

## 解法

1. 雙擊元件打開編輯器，在最上面 `#! python 3` 下一行加 `#r: numpy`（官方另一種寫法是 `#requirements: numpy`）[RH4]。
2. 要好幾個套件就用逗號隔開寫在同一行 [RH2]；指定版本照 pip 的寫法 `套件名==版本`（未驗證）。
3. 回 GH 重算，第一次執行會自動用 pip 從網路下載安裝，要等一下。
4. 安裝時出現編譯失敗，看 [Failed building wheel](../py/py-build-failed.md)；Rhino 8 裝不到新版套件，看 [執行環境](gh-runtime.md)。

```python
#! python 3
#r: numpy, scipy
```

`#r:` 與 `# r:`（多一個空格）兩種寫法是否都接受，還沒測過（未驗證）；先照官方寫 `#r:`。

## 預防

不同腳本要不同版本的同一個套件時，可加 `#venv: 名稱` 分開放；它只是在 Rhino 的執行環境裡另開一個 site-envs 資料夾，不是標準的 venv，同一個 Rhino 裡仍可能互相衝突 [RH5]。

## 來源

- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH3] Rhino Developer：Python 3 in Rhino — <https://developer.rhino3d.com/guides/rhinopython/python-3-in-rhino>（官方）
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH5] Rhino Developer：Python Virtual Environments — <https://developer.rhino3d.com/guides/scripting/advanced-pyvenvs>（官方）
