---
slug: py-build-failed
type: problem
title: Microsoft Visual C++ 14.0 or greater is required／Failed building wheel
area: py
rhino: [9]
errors:
  - "error: Microsoft Visual C++ 14.0 or greater is required（未驗證）"
  - "Failed building wheel（未驗證）"
  - "Preparing metadata (pyproject.toml) did not run successfully."
verified: untested
verified_env: ""
verified_date: ""
sources: [RH29]
priority: P1
related: [py-three, py-uv, gh-r-pkg, gh-runtime]
---

# Microsoft Visual C++ 14.0 or greater is required／Failed building wheel

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="pip 找不到現成的 wheel，只好從原始碼編譯，沒有編譯工具就失敗；改成新版就能抓現成的">
<use class="local" xlink:href="#i-terminal" x="26" y="96" width="64" height="64"/>
<text x="58" y="182" text-anchor="middle">pip</text>
<text class="sub" x="58" y="202" text-anchor="middle" data-s="1-3">指定舊版</text>
<text class="sub ok" x="58" y="202" text-anchor="middle" data-s="4">改成新版</text>
<rect class="zone" x="170" y="40" width="230" height="120" rx="6" data-hl="1"/>
<text x="285" y="30" text-anchor="middle">現成安裝檔 wheel</text>
<use class="ok" xlink:href="#i-box" x="200" y="62" width="48" height="48"/>
<text class="sub" x="224" y="130" text-anchor="middle">新版</text>
<rect class="thin" x="312" y="64" width="46" height="46" rx="4" style="stroke-dasharray:4 3"/>
<use class="bad" xlink:href="#i-no" x="323" y="75" width="24" height="24"/>
<text class="sub" x="335" y="130" text-anchor="middle">舊版：沒有</text>
<text class="sub" x="285" y="152" text-anchor="middle">給這個 Python 版本</text>
<path class="arrow local" d="M96 118 H 192" marker-end="url(#a-arrow-local)"/>
<rect class="zone" x="170" y="190" width="230" height="80" rx="6" data-hl="2"/>
<use class="mute" xlink:href="#i-gear" x="186" y="206" width="48" height="48"/>
<text x="246" y="236">從原始碼編譯</text>
<text class="sub" x="246" y="256">要有編譯工具</text>
<path class="arrow bad flow" d="M94 152 C 130 165, 140 230, 166 230" marker-end="url(#a-arrow-bad)" data-s="2-3"/>
<g data-s="=3">
<path class="arrow bad" d="M404 230 H 456" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="464" y="200" width="48" height="48"/>
<text class="mono bad" x="520" y="218">Microsoft Visual C++</text>
<text class="mono bad" x="520" y="238">14.0 … is required</text>
<text class="sub bad" x="520" y="258">（原文未驗證）</text>
</g>
<g data-s="4">
<path class="arrow ok" d="M404 86 H 456" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-ok" x="464" y="62" width="48" height="48"/>
<text class="ok" x="520" y="84">抓到現成 wheel</text>
<text class="sub" x="520" y="104">不必編譯（未驗證）</text>
</g>
</svg>
<ol class="anim-steps">
<li>pip 先找替這個 Python 版本編好的安裝檔（<b>wheel</b>）（未驗證）。</li>
<li>你要的版本沒有現成的，pip 只好從原始碼編譯（未驗證）。</li>
<li>電腦沒有編譯工具，就出現紅字錯誤（未驗證）。</li>
<li>拿掉版本限制或改成新版，pip 抓得到現成的安裝檔（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：pip 安裝失敗出現紅字，往上捲找出編譯中的套件，改版本再裝，還是不行就把錯誤貼給 AI">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#202020"/>
<text class="t-dim" x="640" y="22">—</text><text class="t-dim" x="666" y="22">☐</text><text class="t-dim" x="692" y="22">✕</text>
<rect class="t-bg" x="8" y="6" width="160" height="29" rx="4"/>
<use xlink:href="#i-terminal" x="18" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="42" y="16" width="90" height="8" rx="2" style="fill:#767676"/>
<text class="t" x="184" y="25" text-anchor="middle" style="font-size:16px">+</text>
<rect x="706" y="40" width="8" height="372" rx="3" style="fill:#2a2a2a"/>
<rect x="706" y="330" width="8" height="70" rx="3" style="fill:#767676" data-at="2:0,-280"/>
<text class="t" x="16" y="64">&gt;</text><rect x="30" y="56" width="200" height="9" rx="2" style="fill:#cccccc"/>
<rect x="16" y="76" width="320" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="96" width="260" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="116" width="300" height="9" rx="2" style="fill:#a0a0a0"/>
<rect x="10" y="110" width="314" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="2"/>
<rect x="16" y="136" width="420" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="156" width="380" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="176" width="460" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="196" width="340" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="216" width="400" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="236" width="280" height="9" rx="2" style="fill:#767676"/>
<rect x="12" y="250" width="392" height="40" style="fill:#264f78" data-s="4"/>
<text class="t-err" x="16" y="264">error: Microsoft Visual C++ 14.0 or greater is required</text>
<text class="t-err" x="16" y="284">Failed building wheel</text>
<rect x="10" y="250" width="396" height="40" rx="2" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="3">
<text class="t" x="16" y="314">&gt;</text><rect x="30" y="306" width="170" height="9" rx="2" style="fill:#cccccc"/>
<rect x="26" y="300" width="178" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="3"/>
<rect class="t-caret" x="206" y="304" width="7" height="13" data-s="=3"/>
</g>
<g data-s="=2"><circle class="v-click" cx="710" cy="80" r="12"/></g>
<g data-at="1:-202,-18 2:308,-210 3:-212,22">
<path class="v-cursor" transform="translate(402,290)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>裝套件跑了一大段，最後出現紅字（原文未驗證）。</li>
<li>拖捲軸往上，找出正在編譯的是哪個套件、哪一版。</li>
<li>版本是你自己指定的：拿掉限制或改新版再裝（未驗證）。</li>
<li>還是不行：選取整段錯誤，連同 Python、Rhino 版本貼給 AI。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機或 ScriptEditor｜pip 安裝套件失敗｜框錯誤行</div>

裝套件時跑了一大段，最後出現其中一行（原文未驗證）：

```text
error: Microsoft Visual C++ 14.0 or greater is required
Failed building wheel
```

Rhino 9 WIP 的 ScriptEditor 回報過另一種寫法 [RH29]：

```text
Preparing metadata (pyproject.toml) did not run successfully.
```

## 原因

你要的套件版本沒有替這個 Python 版本預先編好的安裝檔（wheel），pip 只好從原始碼編譯，電腦卻沒有編譯工具（未驗證）。RH29 的例子是 Rhino 9（Python 3.13）裝另一個套件時，被要求 `numpy<2` 而去編譯 numpy 1.26.4；該討論串沒有結論 [RH29]。

## 解法

1. 往上捲，找出正在編譯的是哪個套件、哪一版，以及是誰要求這個版本。
2. 舊版本是你自己指定的，就拿掉版本限制或改成新版，讓 pip 抓得到現成的安裝檔（未驗證）。
3. 是別的套件要求舊版：VS Code 的專案可改用較舊的 Python 版本；Rhino 的 Python 版本改不了，只能等套件更新或換套件（未驗證）。
4. 還是不行，把整段錯誤原文、Python 版本、Rhino 版本一起貼給 AI 或發問。

## 預防

挑套件版本前，先確認它支援你要用的 Python 版本（Rhino 9 是 3.13，見 [Rhino 8 與 9 的 Script 執行環境](../gh/gh-runtime.md)）。

## 來源

- [RH29] McNeel 論壇：ScriptEditor Rhino WIP 9 — <https://discourse.mcneel.com/t/scripteditor-rhino-wip-9/214039>（單一來源）
