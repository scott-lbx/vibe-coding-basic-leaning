---
slug: gh-rhinocode
type: concept
title: rhinocode：從終端機叫 Rhino 跑腳本
area: gh
rhino: [8]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH8]
priority: P2
related: [gh-link, win-not-found, win-terminal]
---

# rhinocode：從終端機叫 Rhino 跑腳本

**rhinocode 是 Rhino 8 內建的指令，讓終端機叫開著的 Rhino 跑腳本。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Rhino 開好 StartScriptServer，終端機用 rhinocode list 找到 Rhino，再用 rhinocode script 把腳本交給它跑">
<rect class="zone" x="16" y="40" width="220" height="190" rx="6" data-hl="2"/>
<text x="126" y="30" text-anchor="middle">終端機</text>
<text class="sub" x="126" y="252" text-anchor="middle">例如 VS Code 的終端機</text>
<rect class="zone" x="464" y="40" width="240" height="190" rx="6" data-hl="1"/>
<text x="584" y="30" text-anchor="middle">Rhino 8</text>
<text class="sub" x="584" y="252" text-anchor="middle">腳本在這裡跑</text>
<use class="local" xlink:href="#i-terminal" x="90" y="62" width="72" height="72"/>
<use class="local" xlink:href="#i-cube" x="548" y="62" width="72" height="72"/>
<text class="sub" x="584" y="152" text-anchor="middle">開著的 Rhino</text>
<use class="ok" xlink:href="#i-gear" x="630" y="50" width="36" height="36" data-s="1"/>
<g data-s="=1">
<text class="mono" x="584" y="182" text-anchor="middle" style="font-size:12px">StartScriptServer</text>
<text class="sub" x="584" y="204" text-anchor="middle">每次開 Rhino 都要打</text>
</g>
<g data-s="2">
<use class="local" xlink:href="#i-folder" x="40" y="136" width="36" height="36"/>
<text class="sub" x="82" y="159">System 加進 PATH</text>
</g>
<g data-s="=3">
<path class="arrow" d="M170 90 H 540" marker-end="url(#a-arrow)"/>
<text class="mono" x="350" y="80" text-anchor="middle" style="font-size:12px">rhinocode list</text>
<path class="arrow local" d="M540 122 H 170" marker-end="url(#a-arrow-local)"/>
<text class="sub" x="350" y="142" text-anchor="middle">回傳 Rhino 的 ID</text>
</g>
<g data-s="4">
<path class="arrow ok flow" d="M170 100 H 540" marker-end="url(#a-arrow-ok)"/>
<text class="mono" x="350" y="88" text-anchor="middle" style="font-size:12px">rhinocode script 路徑.py</text>
<use class="ok" xlink:href="#i-py" x="484" y="176" width="44" height="44" data-at="4:-300,0"/>
</g>
<g data-s="5">
<use class="mute" xlink:href="#i-gh-comp" x="632" y="150" width="44" height="44"/>
<use class="bad" xlink:href="#i-no" x="664" y="140" width="24" height="24"/>
<text class="sub" x="654" y="214" text-anchor="middle">不是 GH 元件</text>
</g>
</svg>
<ol class="anim-steps">
<li>在 Rhino 指令列打 <code>StartScriptServer</code>，開好服務。</li>
<li>把 Rhino 8 的 System 資料夾加進 PATH，終端機才找得到。</li>
<li>打 <code>rhinocode list</code>，列出開著的 Rhino 與它的 ID。</li>
<li>打 <code>rhinocode script 路徑.py</code>，把腳本交給 Rhino 跑。</li>
<li>它跑的是 Rhino 的腳本，不是 GH 的 Script 元件。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Rhino＋終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Rhino 指令列打 StartScriptServer，再在 VS Code 終端機打 rhinocode list 與 rhinocode script">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<rect class="v-side" x="0.5" y="30" width="719" height="64"/>
<rect class="v-code" x="12" y="44" width="200" height="8" rx="2" data-s="=1"/>
<g data-s="2">
<rect class="v-row" x="8" y="38" width="300" height="20" rx="2" data-hl="2"/>
<rect class="v-code" x="12" y="44" width="280" height="8" rx="2"/>
</g>
<rect class="v-input" x="8" y="62" width="520" height="24" rx="2" data-hl="1"/>
<rect class="v-code" x="16" y="70" width="44" height="8" rx="2"/>
<text x="70" y="79" style="font-family:Consolas,monospace" data-s="=1">StartScriptServer</text>
<line class="v-caret" x1="186" y1="67" x2="186" y2="82" data-s="=1"/>
<rect x="0.5" y="94" width="719" height="108" style="fill:#dcdcdc"/>
<rect class="v-bar" x="0.5" y="206" width="719" height="24"/>
<rect class="v-code" x="12" y="214" width="70" height="8" rx="2"/>
<rect class="t-bg" x="0.5" y="230" width="719" height="189.5"/>
<g data-s="3">
<text class="t-prompt" x="14" y="254">&gt;</text>
<text class="t" x="28" y="254">rhinocode list</text>
</g>
<g data-s="4">
<rect x="28" y="266" width="100" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="160" y="266" width="60" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="28" y="286" width="110" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="160" y="286" width="150" height="8" rx="2" style="fill:#555555"/>
<rect x="152" y="279" width="166" height="22" rx="3" style="fill:none;stroke:#3a3a3a" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="14" y="326">&gt;</text>
<text class="t" x="28" y="326">rhinocode script C:\gh-projects\my-project\src\test.py</text>
<rect x="20" y="312" width="400" height="22" rx="3" style="fill:none;stroke:#3a3a3a" data-hl="5"/>
</g>
<g data-s="=1"><circle class="v-click" cx="300" cy="74" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="520" cy="380" r="12"/></g>
<g data-at="1:-220,-306 2:-190,-332">
<path class="v-cursor" transform="translate(520,380)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 Rhino 指令列打 <code>StartScriptServer</code>。</li>
<li>指令列出現回應，服務開好了；每次開 Rhino 都要打。</li>
<li>在 VS Code 終端機打 <code>rhinocode list</code>。</li>
<li>輸出列出開著的 Rhino 與它的 ID。</li>
<li>打 <code>rhinocode script</code> 加腳本路徑，Rhino 就跑它。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Rhino 指令列｜執行 StartScriptServer 後的回應｜框回應文字</div>

<div class="shot-todo"><b>②</b>VS Code 終端機｜rhinocode list 的輸出｜框 Rhino ID</div>

## 說明

| 步驟 | 做什麼 |
|---|---|
| ① 開服務 | 在 Rhino 指令列打 `StartScriptServer`；每次開 Rhino 都要打，不會自動開 [RH8] |
| ② 加 PATH | 把 `%PROGRAMFILES%\Rhino 8\System` 加進 PATH（系統找程式的路徑清單）[RH8] |
| ③ 找 Rhino | 終端機打 `rhinocode list`，列出開著的 Rhino 與它的 ID |
| ④ 跑腳本 | `rhinocode script 路徑.py`；同時開好幾個 Rhino 時，用 `--rhino <ID>` 指定 [RH8] |

在 VS Code 寫完腳本、不想切視窗時用。它跑的是 Rhino 的腳本，不是 GH 的 Script 元件。Rhino 9 的 System 資料夾位置，以及 8、9 並存時的行為，都還沒測過（未驗證）。

```powershell
rhinocode list
rhinocode script C:\gh-projects\my-project\src\test.py
```

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [VS Code 和 GH 怎麼接（總覽）](gh-link.md)

## 來源

- [RH8] Rhino Developer：Rhino Code CLI — <https://developer.rhino3d.com/guides/scripting/advanced-cli>（官方）
