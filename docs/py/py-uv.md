---
slug: py-uv
type: concept
title: 用 uv 開新專案
area: py
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W10]
priority: P1
related: [py-three, py-no-module, git-ignore, win-not-found, gh-pep723]
---

# 用 uv 開新專案

**uv 開新專案只要三步：`uv init` 建專案、`uv add` 加套件、`uv run` 執行。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="uv 三步：uv init 產生 pyproject.toml，uv add 多出 uv.lock 與 .venv，uv run 用 .venv 執行；pyproject.toml 與 uv.lock 進 Git">
<rect class="zone" x="16" y="40" width="380" height="230" rx="6"/>
<text x="206" y="30" text-anchor="middle">專案資料夾</text>
<g>
<use class="local" xlink:href="#i-file" x="52" y="62" width="48" height="48" data-hl="1"/>
<text class="sub" x="76" y="128" text-anchor="middle">pyproject.toml</text>
<use class="local" xlink:href="#i-file" x="152" y="62" width="48" height="48" data-hl="1"/>
<text class="sub" x="176" y="128" text-anchor="middle">.gitignore</text>
</g>
<text class="sub ok" x="76" y="146" text-anchor="middle" data-s="2">＋ numpy</text>
<g data-s="2">
<use class="local" xlink:href="#i-lock" x="242" y="62" width="48" height="48" data-hl="2"/>
<text class="sub" x="266" y="128" text-anchor="middle">uv.lock</text>
<use class="local" xlink:href="#i-folder" x="322" y="62" width="48" height="48" data-hl="2"/>
<text class="sub" x="346" y="128" text-anchor="middle">.venv</text>
<use class="ok" xlink:href="#i-box" x="330" y="138" width="32" height="32"/>
<text class="sub ok" x="346" y="186" text-anchor="middle">numpy</text>
</g>
<use class="local" xlink:href="#i-py" x="52" y="190" width="48" height="48" data-hl="3"/>
<text class="sub" x="76" y="254" text-anchor="middle">你的程式.py</text>
<g data-s="=3">
<path class="arrow ok flow" d="M330 200 C 260 230, 170 232, 108 216" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="226" y="256" text-anchor="middle">用 .venv 執行</text>
</g>
<rect x="422" y="46" width="90" height="26" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<text class="mono" x="430" y="64">① uv init</text>
<rect x="422" y="74" width="130" height="26" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
<text class="mono" x="430" y="92" data-s="2">② uv add numpy</text>
<rect x="422" y="102" width="176" height="26" rx="3" style="fill:none;stroke-width:1.5" data-hl="3"/>
<text class="mono" x="430" y="120" data-s="3">③ uv run 你的程式.py</text>
<g data-s="5">
<text class="mono ok" x="430" y="150">uv sync</text>
<text class="sub" x="500" y="150">換電腦裝回同一套</text>
</g>
<g data-s="4">
<rect class="zone" x="420" y="190" width="284" height="80" rx="6"/>
<text class="remote" x="562" y="182" text-anchor="middle">Git</text>
<use class="local" xlink:href="#i-file" x="474" y="200" width="32" height="32"/>
<text class="sub" x="490" y="252" text-anchor="middle">pyproject.toml</text>
<use class="local" xlink:href="#i-lock" x="574" y="200" width="32" height="32"/>
<text class="sub" x="590" y="252" text-anchor="middle">uv.lock</text>
<use class="bad" xlink:href="#i-no" x="644" y="200" width="32" height="32"/>
<text class="sub bad" x="660" y="252" text-anchor="middle">.venv 不進</text>
</g>
</svg>
<ol class="anim-steps">
<li><code>uv init</code>：變成 uv 專案，產生 pyproject.toml 等檔。</li>
<li><code>uv add numpy</code>：寫進清單，同時更新 uv.lock 與 .venv。</li>
<li><code>uv run 你的程式.py</code>：用這個專案的 .venv 執行。</li>
<li>pyproject.toml、uv.lock 進 Git；.venv 不進。</li>
<li>換電腦時打 <code>uv sync</code>，裝回同一套。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：終端機依序打 uv init、uv add numpy、uv run，Explorer 依序多出 pyproject.toml、uv.lock、.venv">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="12" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect x="0.5" y="38" width="2.5" height="32" style="fill:#005fb8"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">EXPLORER</text>
<text class="v-dim" x="58" y="74">⌄</text><rect class="v-code" x="72" y="66" width="90" height="9" rx="2"/>
<g data-s="2">
<rect class="v-row" x="50" y="81" width="246" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-folder" x="70" y="83" width="16" height="16"/>
<text x="92" y="96">.venv</text>
</g>
<g data-at="1:0,-22">
<rect class="v-row" x="50" y="103" width="246" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="70" y="105" width="16" height="16"/>
<text x="92" y="118">.gitignore</text>
<rect class="v-row" x="50" y="125" width="246" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="70" y="127" width="16" height="16"/>
<text x="92" y="140">pyproject.toml</text>
</g>
<g data-s="2">
<rect class="v-row" x="50" y="147" width="246" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-lock" x="70" y="149" width="16" height="16"/>
<text x="92" y="162">uv.lock</text>
</g>
<g data-at="1:0,-44">
<rect class="v-row" x="50" y="169" width="246" height="22" data-hl="3"/>
<use class="v-icon" xlink:href="#i-py" x="70" y="171" width="16" height="16"/>
<text x="92" y="184">你的程式.py</text>
<use class="v-icon" xlink:href="#i-file" x="70" y="193" width="16" height="16"/>
<rect class="v-code" x="92" y="198" width="70" height="9" rx="2"/>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="150" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">pyproject.toml</text>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="80" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text><rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="130" height="9" rx="2"/>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text><rect class="v-code" x="336" y="140" width="200" height="9" rx="2"/>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><rect class="v-code" x="336" y="160" width="150" height="9" rx="2"/>
<g data-s="2">
<rect class="v-row" x="304" y="176" width="260" height="22" data-hl="2"/>
<text class="v-dim" x="322" y="192" text-anchor="end">6</text>
<rect class="v-code" x="350" y="184" width="10" height="9" rx="2"/>
<text x="366" y="192">numpy</text>
</g>
<rect class="v-bar" x="300" y="230" width="419.5" height="26"/>
<rect class="v-code" x="316" y="239" width="60" height="8" rx="2"/>
<line x1="312" y1="255" x2="380" y2="255" style="stroke:#005fb8;stroke-width:1.5"/>
<rect class="v-row" x="310" y="262" width="180" height="20" data-hl="1"/>
<text x="316" y="276" style="font-family:Consolas,monospace">&gt; uv init</text>
<rect class="v-code" x="316" y="288" width="200" height="9" rx="2"/>
<g data-s="2">
<rect class="v-row" x="310" y="304" width="180" height="20" data-hl="2"/>
<text x="316" y="318" style="font-family:Consolas,monospace">&gt; uv add numpy</text>
<rect class="v-code" x="316" y="330" width="260" height="9" rx="2"/>
</g>
<g data-s="3">
<rect class="v-row" x="310" y="346" width="180" height="20" data-hl="3"/>
<text x="316" y="360" style="font-family:Consolas,monospace">&gt; uv run 你的程式.py</text>
<rect class="v-code" x="316" y="372" width="180" height="9" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="390" cy="280" r="12"/></g>
<g data-at="1:-70,-84 2:-280,-198">
<path class="v-cursor" transform="translate(460,364)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>uv init</code>：<b>Explorer</b> 多出 pyproject.toml 等檔。</li>
<li>打 <code>uv add numpy</code>：套件寫進清單，多出 uv.lock、.venv。</li>
<li>打 <code>uv run 你的程式.py</code>：用這個專案的 .venv 執行。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>VS Code 終端機｜依序執行 <code>uv init</code>、<code>uv add numpy</code>、<code>uv run 檔名.py</code>｜標 ①②③</div>

<div class="shot-todo"><b>②</b>VS Code Explorer｜三步做完｜框 pyproject.toml、uv.lock、.venv</div>

## 說明

uv 一個工具管 Python 版本、.venv（專案專用的套件箱）與套件清單 [W10]。在 VS Code 終端機（PowerShell）依序輸入下面三行；換電腦時打 `uv sync` 裝回同一套。

```powershell
uv init
uv add numpy
uv run 你的程式.py
```

| 步驟 | 做什麼 |
|---|---|
| ① `uv init` | 把目前資料夾變成 uv 專案，產生 pyproject.toml、.gitignore 等專案檔 |
| ② `uv add 套件名` | 把套件寫進 pyproject.toml，同時更新 uv.lock 與 .venv |
| ③ `uv run 檔名.py` | 用這個專案的 .venv 執行你寫的 .py 檔（檔名換成自己的） |

第一次執行 `uv run`、`uv sync`、`uv lock` 這類專案指令時，uv 才會建 .venv 與 uv.lock [W10]。還沒裝 uv：

```powershell
winget install --id=astral-sh.uv -e
```

| 做完後多出的檔案 | 是什麼 | 進 Git 嗎 |
|---|---|---|
| pyproject.toml | 專案設定與套件清單（你要的套件） | 進 |
| uv.lock | 鎖定檔（每個套件實際裝的版本） | 進 |
| .venv | 套件真正裝在這裡，可隨時重建 | 不進 |

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [裝了套件還是黃線或 No module named](py-no-module.md)
- [.gitignore：什麼進 Git、什麼不進](../git/git-ignore.md)
- [Rhino 9 的 Script Package References（PEP 723）](../gh/gh-pep723.md)

## 來源

- [W10] uv Docs：Working on projects；Project structure — <https://docs.astral.sh/uv/guides/projects>、<https://docs.astral.sh/uv/concepts/projects/layout>（官方）
