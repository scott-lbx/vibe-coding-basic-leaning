---
slug: py-conda
type: concept
title: conda 與 Miniforge：(base)、服務條款錯誤
area: py
rhino: []
errors:
  - "CondaToSNonInteractiveError: Terms of Service have not been accepted（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W11, W13, W16]
priority: P2
related: [py-three, win-exec-policy, win-zh-username]
---

# conda 與 Miniforge：(base)、服務條款錯誤

**要用 conda 就裝 Miniforge；(base) 和服務條款錯誤各一個指令解決。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="conda 觀念：Miniforge 連 conda-forge；關掉自動啟用 base；接受 Anaconda 頻道的服務條款">
<rect class="zone" x="16" y="40" width="320" height="210" rx="6"/>
<text x="176" y="30" text-anchor="middle">本機：Miniforge</text>
<use class="local" xlink:href="#i-terminal" x="40" y="70" width="64" height="64"/>
<text class="mono" x="72" y="162" text-anchor="middle" data-s="=1">(base) &gt;</text>
<text class="mono bad" x="72" y="162" text-anchor="middle" data-s="=2">(base) &gt;</text>
<text class="mono ok" x="72" y="162" text-anchor="middle" data-s="3">&gt;</text>
<text class="sub ok" x="72" y="182" text-anchor="middle" data-s="3">沒有 (base)</text>
<rect class="box" x="170" y="70" width="140" height="110" rx="6" data-hl="2"/>
<text x="240" y="94" text-anchor="middle">base 環境</text>
<text class="sub" x="240" y="172" text-anchor="middle">conda 預設環境</text>
<g data-s="=2">
<path class="arrow bad flow" d="M108 102 H 210" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-box" x="216" y="104" width="48" height="48"/>
<text class="sub bad" x="176" y="206" text-anchor="middle">套件誤裝進 base</text>
</g>
<text class="sub ok" x="176" y="232" text-anchor="middle" data-s="3">auto_activate false</text>
<path class="arrow ok" d="M340 90 H 490" marker-end="url(#a-arrow-ok)" data-hl="1"/>
<text class="sub" x="415" y="80" text-anchor="middle">預設頻道</text>
<use class="remote" xlink:href="#i-cloud" x="500" y="46" width="64" height="64"/>
<text x="532" y="128" text-anchor="middle">conda-forge</text>
<use class="remote" xlink:href="#i-cloud" x="500" y="160" width="64" height="64"/>
<text x="532" y="244" text-anchor="middle">Anaconda 頻道</text>
<g data-s="=4">
<path class="arrow bad" d="M340 192 H 490" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="399" y="150" width="32" height="32"/>
<text class="sub bad" x="415" y="214" text-anchor="middle">沒接受服務條款</text>
</g>
<g data-s="5">
<path class="arrow ok" d="M340 192 H 490" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-ok" x="399" y="150" width="32" height="32"/>
<text class="sub ok" x="415" y="214" text-anchor="middle">conda tos accept</text>
</g>
</svg>
<ol class="anim-steps">
<li>裝 Miniforge：免費發行版，預設連 <b>conda-forge</b> 頻道。</li>
<li>conda 預設一開終端機就啟用 <code>(base)</code>，套件容易誤裝進去。</li>
<li>設 <code>auto_activate false</code>，開新終端機就不再進 base。</li>
<li>用到 Anaconda 的頻道又沒接受服務條款，就報錯（原文未驗證）。</li>
<li>執行 <code>conda tos accept</code> 接受服務條款。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：關掉 (base) 自動啟用、開新終端機，遇到服務條款錯誤時執行 conda tos accept">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#202020"/>
<text class="t-dim" x="640" y="22">—</text><text class="t-dim" x="666" y="22">☐</text><text class="t-dim" x="692" y="22">✕</text>
<rect class="t-bg" x="8" y="6" width="160" height="29" rx="4" data-s="1-2"/>
<use xlink:href="#i-terminal" x="18" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="42" y="16" width="90" height="8" rx="2" style="fill:#767676"/>
<g data-s="3">
<rect class="t-bg" x="170" y="6" width="160" height="29" rx="4"/>
<use xlink:href="#i-terminal" x="180" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="204" y="16" width="90" height="8" rx="2" style="fill:#767676"/>
</g>
<text class="t" x="346" y="25" text-anchor="middle" style="font-size:16px" data-at="1:-162,0 2:-162,0">+</text>
<g data-s="1-2">
<text class="t-prompt" x="16" y="64">(base)</text><text class="t" x="62" y="64">&gt;</text>
<rect class="t-caret" x="76" y="54" width="7" height="13" data-s="=1"/>
<text class="t" x="76" y="64" data-s="=2">conda config --set auto_activate false</text>
<text class="t-prompt" x="16" y="86" data-s="=2">(base)</text><text class="t" x="62" y="86" data-s="=2">&gt;</text>
<rect class="t-caret" x="76" y="76" width="7" height="13" data-s="=2"/>
<rect x="11" y="50" width="48" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="1"/>
</g>
<g data-s="3">
<text class="t" x="16" y="64">&gt;</text>
<rect class="t-caret" x="30" y="54" width="7" height="13" data-s="=3"/>
<rect x="30" y="56" width="130" height="9" rx="2" style="fill:#cccccc" data-s="4"/>
<text class="t-err" x="16" y="86" data-s="4">CondaToSNonInteractiveError: Terms of Service have not been accepted</text>
<rect x="10" y="72" width="482" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-s="5">
<text class="t" x="16" y="130">&gt;</text><text class="t" x="30" y="130">conda tos accept</text>
<rect x="26" y="116" width="120" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="5"/>
<rect x="16" y="144" width="220" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="16" y="166" width="160" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="16" y="196">&gt;</text>
<rect class="t-caret" x="30" y="186" width="7" height="13"/>
</g>
</g>
<g data-s="=3"><circle class="v-click" cx="346" cy="20" r="12"/></g>
<g data-at="1:-100,-64 2:160,-62 3:206,-118 4:60,-44">
<path class="v-cursor" transform="translate(140,138)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>開終端機：提示字元前面出現 <code>(base)</code>。</li>
<li>打<code>conda config --set auto_activate false</code>。</li>
<li>開新終端機：<code>(base)</code> 不見了。</li>
<li>出現紅字 <code>CondaToSNonInteractiveError</code>（原文未驗證）。</li>
<li>執行 <code>conda tos accept</code> 接受服務條款。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>終端機｜剛開啟｜框提示字元前的 (base)</div>

<div class="shot-todo"><b>②</b>終端機｜出現 CondaToSNonInteractiveError｜框錯誤行</div>

## 說明

conda（另一套環境管理）能裝非 Python 的函式庫，環境和 Rhino 的 Python 不相通。Miniforge 是免費發行版，預設連 conda-forge，免商業授權 [W11]。

| 你看到 | 原因 | 怎麼辦 |
|---|---|---|
| 每個終端機前面都有 `(base)` | conda 預設一開終端機就啟用 base（conda 的預設環境），套件容易誤裝進去 | 執行下方第一個指令，開新終端機生效；舊名 `auto_activate_base` 仍可用 [W13] |
| `CondaToSNonInteractiveError: Terms of Service have not been accepted`（原文未驗證） | 用到 Anaconda 的頻道，還沒接受服務條款 | 執行下方第二個指令 [W16] |

```powershell
conda config --set auto_activate false
```

```powershell
conda tos accept
```

## 常見狀況

- [running scripts is disabled（venv、conda 啟用失敗）](../win/win-exec-policy.md)
- [使用者名稱是中文，Rhino Python 或 conda 起不來](../win/win-zh-username.md)
- [三個 Python，與 venv、uv、conda 怎麼選](py-three.md)

## 來源

- [W11] Anaconda：Legal；conda-forge：Miniforge — <https://www.anaconda.com/legal>、<https://github.com/conda-forge/miniforge>（官方）
- [W13] conda Docs：Configuration — <https://docs.conda.io/projects/conda/en/latest/configuration.html>（官方）
- [W16] Anaconda Docs：Terms of Service plugin — <https://www.anaconda.com/docs/getting-started/tos-plugin>（官方）
