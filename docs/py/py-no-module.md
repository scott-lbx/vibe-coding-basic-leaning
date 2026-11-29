---
slug: py-no-module
type: problem
title: 裝了套件還是黃線或 No module named
area: py
rhino: []
errors:
  - 'Import "numpy" could not be resolved Pylance(reportMissingImports)'
  - "ModuleNotFoundError: No module named 'numpy'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W9, V10]
priority: P1
related: [py-three, py-uv, gh-r-pkg, win-not-found, win-exec-policy]
---

# 裝了套件還是黃線或 No module named

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="套件裝進 A 環境，VS Code 卻用 B 環境；改選 .venv 後兩邊一致">
<use class="local" xlink:href="#i-editor" x="40" y="96" width="64" height="64"/>
<text x="72" y="184" text-anchor="middle">VS Code</text>
<text class="mono" x="72" y="214" text-anchor="middle">import numpy</text>
<path d="M80 222 q3 -4 6 0 t6 0 t6 0 t6 0 t6 0 t6 0" style="fill:none;stroke:#b8962e;stroke-width:1.6" data-s="2-3"/>
<text class="sub ok" x="72" y="244" text-anchor="middle" data-s="4">找得到 numpy</text>
<rect class="zone" x="300" y="30" width="260" height="110" rx="6" data-hl="3"/>
<text class="local" x="316" y="54">A：.venv</text>
<use class="local" xlink:href="#i-folder" x="320" y="66" width="56" height="56"/>
<use class="ok" xlink:href="#i-box" x="410" y="70" width="48" height="48"/>
<text class="sub ok" x="434" y="132" text-anchor="middle">numpy</text>
<rect class="zone" x="300" y="170" width="260" height="110" rx="6" data-hl="2"/>
<text x="316" y="194">B：別的 Python</text>
<use class="mute" xlink:href="#i-py" x="320" y="206" width="56" height="56"/>
<use class="bad" xlink:href="#i-no" x="414" y="214" width="40" height="40"/>
<text class="sub bad" x="434" y="272" text-anchor="middle">沒有 numpy</text>
<g data-s="=1">
<use class="local" xlink:href="#i-terminal" x="620" y="56" width="48" height="48"/>
<text class="sub" x="644" y="122" text-anchor="middle">裝套件</text>
<path class="arrow local flow" d="M616 82 H 566" marker-end="url(#a-arrow-local)"/>
</g>
<g data-s="2-3">
<path class="arrow bad" d="M110 150 C 200 160, 220 225, 294 225" marker-end="url(#a-arrow-bad)"/>
<text class="sub bad" x="205" y="250" text-anchor="middle">interpreter 選到 B</text>
</g>
<g data-s="3">
<path class="arrow ok" d="M110 120 C 200 110, 220 85, 294 85" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="200" y="76" text-anchor="middle">改選 .venv</text>
</g>
</svg>
<ol class="anim-steps">
<li>套件裝進了 A 環境，例如專案的 <b>.venv</b>。</li>
<li>VS Code 用的卻是 B：找不到 numpy，出現黃線。</li>
<li>用 <b>Select Interpreter</b> 改選 .venv，改看 A。</li>
<li>兩邊是同一個 .venv，黃線與 No module named 都消失。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：import numpy 有黃線，點狀態列右下的版本號，在 Python: Select Interpreter 清單選 .venv">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="12" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect x="0.5" y="38" width="2.5" height="32" style="fill:#005fb8"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="173" height="366"/>
<rect class="v-code" x="60" y="42" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="62" y="62" width="16" height="16"/>
<text x="84" y="75">.venv</text>
<use class="v-icon" xlink:href="#i-py" x="62" y="84" width="16" height="16"/>
<rect class="v-code" x="84" y="89" width="80" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="62" y="106" width="16" height="16"/>
<rect class="v-code" x="84" y="111" width="60" height="9" rx="2"/>
<rect class="v-bar" x="220" y="30" width="499.5" height="30"/>
<rect x="220" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-py" x="228" y="37" width="16" height="16"/>
<rect class="v-code" x="252" y="41" width="80" height="9" rx="2"/>
<text class="v-dim" x="242" y="88" text-anchor="end">1</text>
<text x="256" y="88" style="font-family:Consolas,monospace">import numpy</text>
<path d="M302 92 q2 -3 4 0 t4 0 t4 0 t4 0 t4 0 t4 0 t4 0 t4 0 t4 0" style="fill:none;stroke:#bf8803;stroke-width:1.2" data-s="1-3"/>
<text class="v-dim" x="242" y="108" text-anchor="end">2</text>
<text class="v-dim" x="242" y="128" text-anchor="end">3</text><rect class="v-code" x="256" y="120" width="220" height="9" rx="2"/>
<text class="v-dim" x="242" y="148" text-anchor="end">4</text><rect class="v-code" x="256" y="140" width="180" height="9" rx="2"/>
<text class="v-dim" x="242" y="168" text-anchor="end">5</text><rect class="v-code" x="256" y="160" width="260" height="9" rx="2"/>
<text class="v-dim" x="242" y="188" text-anchor="end">6</text><rect class="v-code2" x="256" y="180" width="120" height="9" rx="2"/>
<text class="v-dim" x="242" y="208" text-anchor="end">7</text><rect class="v-code" x="256" y="200" width="200" height="9" rx="2"/>
<g data-s="=1">
<rect class="m-box" x="340" y="100" width="300" height="48" rx="3"/>
<text class="m-t" x="350" y="120">Import "numpy" could not be resolved</text>
<text class="v-dim" x="350" y="138">Pylance(reportMissingImports)</text>
</g>
<g data-s="=3">
<rect class="m-box" x="240" y="36" width="400" height="140" rx="4"/>
<rect class="v-input" x="248" y="44" width="384" height="24" rx="2"/>
<text class="v-dim" x="256" y="61">Python: Select Interpreter</text>
<text class="m-t" x="256" y="90">Enter interpreter path</text>
<rect class="m-sel" x="241" y="98" width="398" height="26"/>
<text class="m-t" x="256" y="115" style="font-weight:700">.venv</text>
<text class="v-dim" x="630" y="115" text-anchor="end">.venv\Scripts\python.exe</text>
<rect class="v-code" x="256" y="134" width="120" height="9" rx="2"/>
<rect class="v-code" x="480" y="134" width="150" height="9" rx="2"/>
<rect class="v-code" x="256" y="158" width="100" height="9" rx="2"/>
<rect class="v-code" x="460" y="158" width="170" height="9" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="580" y="403" width="80" height="9" rx="2" style="fill:#7fa8d8" data-s="1-3"/>
<g data-s="4">
<text class="v-status-t" x="580" y="412">.venv</text>
<rect x="614" y="403" width="50" height="9" rx="2" style="fill:#7fa8d8"/>
</g>
<rect x="572" y="398" width="100" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="=2"><circle class="v-click" cx="620" cy="408" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="300" cy="111" r="12"/></g>
<g data-at="1:-240,-208 2:60,108 3:-260,-189">
<path class="v-cursor" transform="translate(560,300)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><code>import numpy</code> 有黃線，滑鼠移上去看提示。</li>
<li>點狀態列右下的 Python 版本號。</li>
<li>跳出 <b>Python: Select Interpreter</b>，選 <b>.venv</b>。</li>
<li>狀態列右下變成 .venv，黃線消失。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 編輯器｜<code>import numpy</code> 有黃色波浪線｜框滑鼠移上去的提示</div>

<div class="shot-todo"><b>②</b>Python: Select Interpreter 清單｜展開中｜框 .venv 那一項</div>

編輯器的提示，或執行時終端機的錯誤：

```text
Import "numpy" could not be resolved Pylance(reportMissingImports)
ModuleNotFoundError: No module named 'numpy'
```

錯誤若出現在 GH 的 Script 元件裡，是另一回事，請看 [GH 的 Python 說 No module named 'numpy'](../gh/gh-r-pkg.md)。

## 原因

套件裝進 A 環境，VS Code 的 Pylance（VS Code 檢查程式的工具）或終端機用的卻是 B 環境 [W9]。最常見的是 VS Code 選的 interpreter（執行程式用的那個 Python）不是專案的 .venv。

## 解法

1. 看 VS Code 狀態列右下的 Python 版本與環境名稱，再在終端機打 `where.exe python`，比對兩邊是不是同一個 .venv。
2. 不一樣就點狀態列右下的版本號（或執行 **Python: Select Interpreter**），選 .venv 那一項 [V10]。
3. 清單裡沒有 .venv：選 **Enter interpreter path**，指到 `.venv\Scripts\python.exe`。
4. 在同一個 .venv 裡重裝套件：uv 專案用 `uv add`，venv 專案先啟用 .venv 再用 `python -m pip install`。

```powershell
where.exe python
```

uv 專案：

```powershell
uv add numpy
```

venv 專案（啟用被擋時看 [running scripts is disabled](../win/win-exec-policy.md)）：

```powershell
.venv\Scripts\activate
python -m pip install numpy
```

## 預防

一個專案只用一個 .venv，開專案資料夾後先確認狀態列右下顯示的是它。

## 來源

- [W9] Pylance：Unresolved imports — <https://github.com/microsoft/pylance-release/blob/main/docs/howto/unresolved-imports.md>（官方）
- [V10] VS Code：Python environments — <https://code.visualstudio.com/docs/python/environments>（官方）
