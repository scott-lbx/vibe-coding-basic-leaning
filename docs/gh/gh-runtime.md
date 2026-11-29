---
slug: gh-runtime
type: concept
title: Rhino 8 與 9 的 Script 執行環境不一樣
area: gh
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH1, RH17, RH28]
priority: P1
related: [gh-script, gh-r-pkg, gh-pep723, gh-init-failed, ai-rhino-version, py-three]
---

# Rhino 8 與 9 的 Script 執行環境不一樣

**Rhino 8 用 Python 3.9、Rhino 9 用 3.13，兩邊的套件不共用。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Rhino 8 與 Rhino 9 各有自己的 Python 與套件資料夾，套件不共用，8 裝過的到 9 要重裝">
<rect class="zone" x="16" y="40" width="316" height="190" rx="6" data-hl="1"/>
<text x="174" y="30" text-anchor="middle">Rhino 8</text>
<text class="sub" x="174" y="252" text-anchor="middle">（資料夾名未驗證）</text>
<rect class="zone" x="388" y="40" width="316" height="190" rx="6" data-hl="2"/>
<text x="546" y="30" text-anchor="middle">Rhino 9</text>
<text class="sub" x="546" y="252" text-anchor="middle">（資料夾名未驗證）</text>
<use class="local" xlink:href="#i-py" x="40" y="60" width="72" height="72"/>
<text class="big local" x="120" y="104">3.9</text>
<use class="local" xlink:href="#i-folder" x="190" y="56" width="80" height="80"/>
<use class="local" xlink:href="#i-box" x="212" y="84" width="36" height="36"/>
<text class="mono" x="230" y="156" text-anchor="middle">py39-rh8</text>
<g data-s="2">
<use class="local" xlink:href="#i-py" x="412" y="60" width="72" height="72"/>
<text class="big local" x="492" y="104">3.13</text>
<use class="local" xlink:href="#i-folder" x="562" y="56" width="80" height="80"/>
<text class="mono" x="602" y="156" text-anchor="middle">py313-rh9</text>
</g>
<g data-s="=3">
<path class="arrow bad" d="M256 92 C 320 62, 500 62, 572 92" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="342" y="52" width="36" height="36"/>
<text class="sub bad" x="360" y="108" text-anchor="middle">不共用</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-box" x="584" y="84" width="36" height="36"/>
<text class="sub ok" x="602" y="178" text-anchor="middle">重裝</text>
</g>
<g data-s="5">
<text x="174" y="210" text-anchor="middle" data-hl="5">Windows 10、11</text>
<text x="546" y="210" text-anchor="middle" data-hl="5">只支援 Windows 11</text>
</g>
</svg>
<ol class="anim-steps">
<li>Rhino 8 內建 Python 3.9，套件裝在 <code>py39-rh8</code>（名稱未驗證）。</li>
<li>Rhino 9 內建 Python 3.13，套件裝在 <code>py313-rh9</code>（名稱未驗證）。</li>
<li>執行環境跟著 Rhino 走，兩邊的套件不共用。</li>
<li>Rhino 8 裝過的套件，到 Rhino 9 要重裝。</li>
<li>Windows 10 只能用 Rhino 8；Rhino 9 只支援 Windows 11。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（檔案總管）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="檔案總管開 %USERPROFILE%\.rhinocode，看到 py39-rh8 與 py313-rh9 兩個執行環境資料夾">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use xlink:href="#i-folder" x="12" y="7" width="18" height="18" style="color:#b8954a"/>
<text x="36" y="20">.rhinocode</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-bar" x="0.5" y="30" width="719" height="28"/>
<text class="v-dim" x="14" y="49">←</text><text class="v-dim" x="36" y="49">→</text><text class="v-dim" x="58" y="49">↑</text>
<rect class="v-input" x="84" y="35" width="430" height="20" rx="3" data-hl="1"/>
<g data-s="=1">
<text x="92" y="49" style="fill:#1f1f1f">%USERPROFILE%\.rhinocode</text>
<line class="v-caret" x1="262" y1="38" x2="262" y2="52"/>
</g>
<g data-s="2">
<rect class="v-code" x="92" y="41" width="30" height="8" rx="2"/>
<text class="v-dim" x="128" y="49">›</text>
<rect class="v-code" x="140" y="41" width="40" height="8" rx="2"/>
<text class="v-dim" x="186" y="49">›</text>
<rect class="v-code" x="198" y="41" width="44" height="8" rx="2"/>
<text class="v-dim" x="248" y="49">›</text>
<text x="260" y="49" style="fill:#1f1f1f">.rhinocode</text>
</g>
<rect class="v-input" x="524" y="35" width="186" height="20" rx="3"/>
<use class="v-icon" xlink:href="#i-search" x="530" y="38" width="14" height="14"/>
<rect class="v-code" x="550" y="41" width="60" height="8" rx="2"/>
<rect class="v-side" x="0.5" y="58" width="150" height="338"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="72" width="16" height="16"/><rect class="v-code" x="36" y="77" width="70" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="98" width="16" height="16"/><rect class="v-code" x="36" y="103" width="56" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="124" width="16" height="16"/><rect class="v-code" x="36" y="129" width="80" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-laptop" x="14" y="160" width="16" height="16"/><rect class="v-code" x="36" y="165" width="50" height="7" rx="2"/>
<rect class="v-code" x="166" y="70" width="40" height="7" rx="2"/><rect class="v-code" x="450" y="70" width="50" height="7" rx="2"/><rect class="v-code" x="560" y="70" width="30" height="7" rx="2"/>
<line class="m-sep" x1="160" y1="84" x2="710" y2="84"/>
<g data-s="2">
<rect class="v-row" x="160" y="92" width="550" height="22" data-hl="3"/>
<use xlink:href="#i-folder" x="170" y="94" width="18" height="18" style="color:#b8954a"/>
<text x="196" y="108">py39-rh8</text>
<rect class="v-code" x="450" y="99" width="90" height="7" rx="2"/><rect class="v-code" x="560" y="99" width="50" height="7" rx="2"/>
<rect class="v-row" x="160" y="116" width="550" height="22" data-hl="4"/>
<use xlink:href="#i-folder" x="170" y="118" width="18" height="18" style="color:#b8954a"/>
<text x="196" y="132">py313-rh9</text>
<rect class="v-code" x="450" y="123" width="90" height="7" rx="2"/><rect class="v-code" x="560" y="123" width="50" height="7" rx="2"/>
</g>
<g data-s="3">
<rect class="m-box" x="290" y="93" width="140" height="20" rx="3"/>
<text class="m-t" x="298" y="107">Rhino 8・Python 3.9</text>
</g>
<g data-s="4">
<rect class="m-box" x="290" y="117" width="140" height="20" rx="3"/>
<text class="m-t" x="298" y="131">Rhino 9・Python 3.13</text>
</g>
<rect class="v-bar" x="0.5" y="396" width="719" height="23.5"/>
<rect class="v-code" x="12" y="404" width="50" height="7" rx="2"/>
<g data-s="=1"><circle class="v-click" cx="300" cy="44" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="270" cy="104" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="270" cy="128" r="12"/></g>
<g data-at="1:30,-84 2:20,32 3:0,-24">
<path class="v-cursor" transform="translate(270,128)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>檔案總管</b>網址列輸入 <code>%USERPROFILE%\.rhinocode</code>，按 Enter。</li>
<li>裡面有兩個執行環境資料夾（資料夾名未驗證）。</li>
<li><b>py39-rh8</b>：Rhino 8（Python 3.9）的套件裝在這裡（未驗證）。</li>
<li><b>py313-rh9</b>：Rhino 9（Python 3.13）的；8 的套件要重裝（未驗證）。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Rhino 8 與 Rhino 9 的 ScriptEditor 並排｜各自印出 sys.version｜框版本號</div>

<div class="shot-todo"><b>②</b>檔案總管開 .rhinocode｜兩個執行環境資料夾｜框 py39-rh8 與 py313-rh9（使用者名稱遮蔽）</div>

## 說明

| | Rhino 8 | Rhino 9 |
|---|---|---|
| Python 3 | 3.9 [RH1] | 3.13 [RH1] |
| .NET（C# 用的執行平台） | （未驗證） | .NET 10 [RH1] |
| 套件裝在 | `%USERPROFILE%\.rhinocode\py39-rh8`（資料夾名未驗證） | `%USERPROFILE%\.rhinocode\py313-rh9`（資料夾名未驗證） |
| Windows | Windows 10、11 | 只支援 Windows 11 [RH28] |

執行環境（Rhino 內建的 Python）跟著 Rhino 走，Rhino 8 裝過的套件到 9 要重裝。3.9 已停止支援，新版套件可能裝不起來 [RH17]。**Windows 10 只能用 Rhino 8。**

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [Python 3 failed initialization／environment is corrupted](gh-init-failed.md)
- [Rhino 9 的 Script Package References（PEP 723）](gh-pep723.md)
- [AI 不知道我用哪版 Rhino](../ai/ai-rhino-version.md)
- [三個 Python，與 venv、uv、conda 怎麼選](../py/py-three.md)

## 來源

- [RH1] Rhino Developer：What's New in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
- [RH17] McNeel 論壇：Rhino WIP Feature: Python 3.13 — <https://discourse.mcneel.com/t/rhino-wip-feature-python-3-13/205209>（單一來源）
- [RH28] Rhino 9 System Requirements — <https://www.rhino3d.com/9/system-requirements>（官方）
