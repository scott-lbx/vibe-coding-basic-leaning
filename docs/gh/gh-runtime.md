---
slug: gh-runtime
type: concept
title: "Rhino 8 的 Script 執行環境"
area: gh
rhino: [8]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH1, RH17]
priority: P1
related: [gh-script, gh-r-pkg, gh-init-failed, ai-rhino-version, py-three]
---

# Rhino 8 的 Script 執行環境

**Rhino 8 內建 Python 3.9，套件跟著 Rhino 走。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Rhino 8 內建 Python 3.9，套件裝在 py39-rh8 資料夾；3.9 已停止支援，新版套件可能裝不起來">
<rect class="zone" x="40" y="50" width="430" height="220" rx="6" data-hl="1"/>
<text x="255" y="40" text-anchor="middle">Rhino 8</text>
<text class="mute" x="255" y="292" text-anchor="middle">（資料夾名未驗證）</text>
<use class="local" xlink:href="#i-py" x="90" y="92" width="56" height="56"/>
<text class="local" x="118" y="176" text-anchor="middle">Python 3.9</text>
<g data-s="2">
<use class="local" xlink:href="#i-folder" x="330" y="92" width="56" height="56"/>
<text class="mono" style="font-size:15px" x="358" y="176" text-anchor="middle" data-hl="2">py39-rh8</text>
</g>
<g data-s="3">
<use class="ok" xlink:href="#i-box" x="345" y="110" width="26" height="26"/>
<text class="ok" x="255" y="236" text-anchor="middle">執行環境跟著 Rhino 走</text>
</g>
<g data-s="4">
<text class="bad" x="605" y="92" text-anchor="middle">3.9 已停止支援</text>
<use class="bad" xlink:href="#i-box" x="581" y="108" width="48" height="48"/>
<use class="bad" xlink:href="#i-no" x="609" y="134" width="26" height="26"/>
<path class="arrow bad" d="M574 132 L 396 122" marker-end="url(#a-arrow-bad)"/>
<text class="bad" x="605" y="190" text-anchor="middle">新版套件</text>
<text class="bad" x="605" y="212" text-anchor="middle">可能裝不起來</text>
</g>
</svg>
<ol class="anim-steps">
<li>Rhino 8 內建 Python 3.9。</li>
<li>套件裝在 <code>py39-rh8</code>（名稱未驗證）。</li>
<li>執行環境跟著 Rhino 走，套件裝進 Rhino 自己的資料夾。</li>
<li>3.9 已停止支援，新版套件可能裝不起來。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（檔案總管）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="檔案總管開 %USERPROFILE%\.rhinocode，看到 py39-rh8 執行環境資料夾">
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
<rect class="v-row" x="160" y="92" width="550" height="22" data-hl="2"/>
<use xlink:href="#i-folder" x="170" y="94" width="18" height="18" style="color:#b8954a"/>
<text x="196" y="108">py39-rh8</text>
<rect class="v-code" x="450" y="99" width="90" height="7" rx="2"/><rect class="v-code" x="560" y="99" width="50" height="7" rx="2"/>
</g>
<g data-s="3">
<rect class="m-box" x="290" y="93" width="140" height="20" rx="3"/>
<text class="m-t" x="298" y="107">Rhino 8・Python 3.9</text>
</g>
<rect class="v-bar" x="0.5" y="396" width="719" height="23.5"/>
<rect class="v-code" x="12" y="404" width="50" height="7" rx="2"/>
<g data-s="=1"><circle class="v-click" cx="300" cy="44" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="270" cy="104" r="12"/></g>
<g data-at="1:30,-60 2:20,56">
<path class="v-cursor" transform="translate(270,104)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>檔案總管</b>網址列輸入 <code>%USERPROFILE%\.rhinocode</code>，按 Enter。</li>
<li>裡面有執行環境資料夾 <b>py39-rh8</b>（資料夾名未驗證）。</li>
<li><b>py39-rh8</b>：Rhino 8（Python 3.9）的套件裝在這裡（未驗證）。</li>
</ol>
</div>
</figure>

## 說明

| 項目 | Rhino 8 |
|---|---|
| Python 3 | 3.9 [RH1] |
| .NET（C# 用的執行平台） | （未驗證） |
| 套件裝在 | `%USERPROFILE%\.rhinocode\py39-rh8`（資料夾名未驗證） |

執行環境（Rhino 內建的 Python）跟著 Rhino 走，套件裝在 Rhino 自己的資料夾。3.9 已停止支援，新版套件可能裝不起來 [RH17]。

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [Python 3 failed initialization／environment is corrupted](gh-init-failed.md)
- [AI 不知道我用哪版 Rhino](../ai/ai-rhino-version.md)
- [三個 Python，與 venv、uv、conda 怎麼選](../py/py-three.md)

## 來源

- [RH1] Rhino Developer：What's New in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
- [RH17] McNeel 論壇：Rhino WIP Feature: Python 3.13 — <https://discourse.mcneel.com/t/rhino-wip-feature-python-3-13/205209>（單一來源）
