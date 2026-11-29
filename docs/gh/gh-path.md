---
slug: gh-path
type: problem
title: "#load、# env: 找不到檔：路徑寫法"
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L2, RH4, RH6]
priority: P1
related: [gh-link, gh-unchanged, proj-path, gh-script-errors]
---

# #load、# env: 找不到檔：路徑寫法

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="元件裡的腳本沒有自己的資料夾，相對路徑找不到檔；改成完整路徑就找得到">
<rect class="zone" x="16" y="40" width="250" height="190" rx="6" data-hl="1"/>
<text x="141" y="30" text-anchor="middle">元件裡的腳本</text>
<text class="sub" x="141" y="252" text-anchor="middle">不是一個檔</text>
<rect class="zone" x="464" y="40" width="240" height="190" rx="6" data-hl="2"/>
<text x="584" y="30" text-anchor="middle">repo 的 src 資料夾</text>
<text class="sub" x="584" y="252" text-anchor="middle">要寫完整路徑</text>
<use class="bad" xlink:href="#i-gh-comp" x="30" y="56" width="64" height="64" data-s="1-2"/>
<use class="ok" xlink:href="#i-gh-comp" x="30" y="56" width="64" height="64" data-s="3"/>
<g data-s="1-2">
<use class="mute" xlink:href="#i-folder" x="116" y="58" width="56" height="56"/>
<use class="bad" xlink:href="#i-no" x="146" y="84" width="32" height="32"/>
<text class="sub" x="190" y="136" text-anchor="middle">沒有自己的資料夾</text>
</g>
<text class="mono bad" x="28" y="170" data-s="1-2">#load "..\src\Helpers.cs"</text>
<text class="mono ok" x="28" y="170" data-s="3">#load "C:\…\src\Helpers.cs"</text>
<g data-s="4">
<text class="mono ok" x="28" y="196"># env: C:/…/src</text>
<text class="mono" x="28" y="216">import mymodule</text>
</g>
<use class="local" xlink:href="#i-file" x="556" y="60" width="56" height="56"/>
<text class="sub" x="584" y="134" text-anchor="middle">Helpers.cs</text>
<g data-s="=1">
<path class="arrow bad" d="M190 90 H 540" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="345" y="70" width="40" height="40"/>
<text class="sub bad" x="365" y="130" text-anchor="middle">找不到檔</text>
</g>
<g data-s="2">
<rect class="box" x="476" y="156" width="216" height="30" rx="3"/>
<text class="mono" x="484" y="176" style="font-size:11px">C:\gh-projects\my-project\src</text>
<text class="sub" x="584" y="208" text-anchor="middle">路徑列 Ctrl+C 複製</text>
</g>
<g data-s="=3">
<path class="arrow mute flow" d="M470 172 C 400 172, 330 168, 244 166" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="360" y="160" text-anchor="middle">貼上</text>
</g>
<g data-s="3">
<path class="arrow ok flow" d="M100 90 H 540" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="365" y="80" text-anchor="middle">找得到</text>
</g>
</svg>
<ol class="anim-steps">
<li>腳本沒有自己的資料夾，<code>..\</code> 沒有起點，找不到檔（Rhino 9 未驗證）。</li>
<li>到檔案總管，複製 repo 裡放程式那個資料夾的完整路徑。</li>
<li><code>#load</code> 改成完整路徑＋檔名，元件就找得到檔。</li>
<li>Python 的 <code># env:</code> 也寫完整路徑，<code>\</code> 改成 <code>/</code>，再 <code>import</code>。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Grasshopper 操作：C# Script 元件因相對路徑變紅，從檔案總管複製完整路徑貼進 #load，Python 的 # env: 也寫完整路徑">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="gh-canvas" x="0.5" y="30" width="719" height="389.5"/>
<path class="gh-grid" d="M0.5 90H719.5M0.5 150H719.5M0.5 210H719.5M0.5 270H719.5M0.5 330H719.5M0.5 390H719.5M60 30V419.5M120 30V419.5M180 30V419.5M240 30V419.5M300 30V419.5M360 30V419.5M420 30V419.5M480 30V419.5M540 30V419.5M600 30V419.5M660 30V419.5"/>
<rect class="gh-comp" x="40" y="130" width="110" height="70" rx="6" data-hl="4"/>
<rect class="gh-comp-err" x="40" y="130" width="110" height="70" rx="6" data-s="1-3" data-hl="1"/>
<circle class="gh-port" cx="40" cy="150" r="4"/><circle class="gh-port" cx="40" cy="180" r="4"/>
<circle class="gh-port" cx="150" cy="165" r="4"/>
<rect class="v-code" x="48" y="146" width="14" height="8" rx="2"/><rect class="v-code" x="48" y="176" width="14" height="8" rx="2"/><rect class="v-code" x="128" y="161" width="14" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-cs" x="71" y="141" width="48" height="48"/>
<g data-s="1-3">
<path class="gh-bubble" d="M124 121 L 118 132 L 136 121"/>
<rect class="gh-bubble" x="110" y="96" width="96" height="26" rx="4" data-hl="1"/>
<rect class="fill-bad" x="118" y="103" width="12" height="12" rx="6"/>
<rect class="v-code" x="136" y="103" width="60" height="5" rx="2"/><rect class="v-code" x="136" y="111" width="44" height="5" rx="2"/>
</g>
<rect class="gh-comp" x="40" y="270" width="110" height="70" rx="6" data-hl="5"/>
<circle class="gh-port" cx="40" cy="290" r="4"/><circle class="gh-port" cx="40" cy="320" r="4"/>
<circle class="gh-port" cx="150" cy="305" r="4"/>
<rect class="v-code" x="48" y="286" width="14" height="8" rx="2"/><rect class="v-code" x="48" y="316" width="14" height="8" rx="2"/><rect class="v-code" x="128" y="301" width="14" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-py" x="71" y="281" width="48" height="48"/>
<rect class="v-frame" x="300" y="44" width="408" height="200" rx="4"/>
<rect class="v-bar" x="300.5" y="44.5" width="407" height="24"/>
<rect class="v-code" x="454" y="52" width="100" height="8" rx="2"/>
<text class="v-dim" x="690" y="61">✕</text>
<text class="v-dim" x="324" y="92" text-anchor="end">1</text>
<text class="v-dim" x="324" y="112" text-anchor="end">2</text>
<text class="v-dim" x="324" y="132" text-anchor="end">3</text>
<text class="v-dim" x="324" y="152" text-anchor="end">4</text>
<text class="v-dim" x="324" y="172" text-anchor="end">5</text>
<text class="v-dim" x="324" y="192" text-anchor="end">6</text>
<g data-s="1-4">
<rect class="v-row" x="330" y="77" width="370" height="20" data-hl="1-3"/>
<text class="mono" x="334" y="92" data-s="1-2">#load "..\src\Helpers.cs"</text>
<text class="mono" x="334" y="92" data-s="3-4">#load "C:\gh-projects\my-project\src\Helpers.cs"</text>
<rect class="v-code" x="334" y="124" width="220" height="8" rx="2"/>
<rect class="v-code" x="334" y="144" width="260" height="8" rx="2"/>
<rect class="v-code" x="334" y="164" width="180" height="8" rx="2"/>
</g>
<line class="v-caret" x1="663" y1="80" x2="663" y2="95" data-s="=3"/>
<g data-s="5">
<rect class="v-row" x="330" y="97" width="370" height="20" data-hl="5"/>
<text class="mono" x="334" y="92">#! python 3</text>
<text class="mono" x="334" y="112"># env: C:/gh-projects/my-project/src</text>
<text class="mono" x="334" y="132">import mymodule</text>
<rect class="v-code" x="334" y="164" width="200" height="8" rx="2"/>
<rect class="v-code" x="334" y="184" width="240" height="8" rx="2"/>
</g>
<g data-s="2">
<rect class="v-frame" x="300" y="256" width="408" height="150" rx="4"/>
<rect class="v-bar" x="300.5" y="256.5" width="407" height="24"/>
<rect class="v-code" x="454" y="264" width="100" height="8" rx="2"/>
<rect class="v-input" x="310" y="288" width="388" height="24" rx="2" data-hl="2"/>
<rect class="m-sel" x="315" y="291" width="208" height="18" data-s="=2"/>
<text x="318" y="304" style="fill:#1f1f1f">C:\gh-projects\my-project\src</text>
<rect class="v-side" x="300.5" y="320" width="90" height="85.5"/>
<rect class="v-code" x="312" y="334" width="60" height="7" rx="2"/><rect class="v-code" x="312" y="352" width="50" height="7" rx="2"/><rect class="v-code" x="312" y="370" width="64" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="402" y="327" width="17" height="17"/>
<text x="424" y="340">Helpers.cs</text>
<use class="v-icon" xlink:href="#i-file" x="402" y="351" width="17" height="17"/>
<rect class="v-code" x="424" y="357" width="70" height="7" rx="2"/>
</g>
<g data-s="=2">
<rect class="m-box" x="618" y="330" width="70" height="24" rx="3"/>
<text class="m-t" x="653" y="346" text-anchor="middle">Ctrl+C</text>
</g>
<g data-s="=2"><circle class="v-click" cx="480" cy="300" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="666" cy="88" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="95" cy="305" r="14"/></g>
<g data-at="1:65,-193 2:385,-5 3:571,-217 4:0,-140">
<path class="v-cursor" transform="translate(95,305)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>C# 元件變紅，氣泡說找不到檔案（原文未驗證）：<code>#load</code> 用了相對路徑。</li>
<li>在<b>檔案總管</b>點上方路徑列，按 <code>Ctrl+C</code> 複製完整路徑。</li>
<li>把 <code>#load</code> 改成完整路徑＋檔名，前後加雙引號。</li>
<li>回 GH 讓元件重算，紅色消失。</li>
<li>Python：<code># env:</code> 貼資料夾路徑、<code>\</code> 改成 <code>/</code>，下一行 <code>import</code>。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>C# Script 元件｜#load 用相對路徑失敗｜框錯誤氣泡</div>

<div class="shot-todo"><b>②</b>Python 3 Script 元件｜# env: 用絕對路徑、import 成功｜框這兩行</div>

元件變紅，氣泡說找不到檔案；Python 則可能是 `No module named` 加上你的模組名稱（原文待實測補，未驗證）。

## 原因

GH 元件裡的腳本不是一個檔，沒有「自己所在的資料夾」可以當相對路徑的起點，所以 `#load "..\src\Helpers.cs"` 這種寫法找不到檔（Rhino 8 實測 [L2]，Rhino 9 未驗證）。`# env:` 也一樣，要寫完整路徑。

## 解法

1. 在檔案總管打開 repo 裡放程式的資料夾，點一下上方路徑列，按 Ctrl+C 複製完整路徑。
2. C#：把 `#load` 改成「完整路徑＋檔名」，前後加雙引號。
3. Python：`# env:` 後面貼資料夾路徑，把 `\` 改成 `/`（官方範例的寫法 [RH4]），下一行再 `import` 模組。
4. 回 GH 讓元件重算；搬了 repo 資料夾，這些路徑要全部重寫。

=== "C#"

    ```csharp
    #load "C:\gh-projects\my-project\src\Helpers.cs"
    ```

=== "Python"

    ```python
    #! python 3
    # env: C:/gh-projects/my-project/src
    import mymodule
    ```

路徑有中文或空格時能不能用，還沒測過（未驗證）。

## 預防

專案一開始就放在 `C:\gh-projects\英文名稱\`，之後不搬（見 [專案放雲端、中文或太深的路徑就出怪事](../proj/proj-path.md)）。

## 來源

- [L2] 11 月回顧：長期教學文件建議（`#load` 只有絕對路徑可用，Rhino 8 實測）— 本機草稿
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH6] Rhino Developer：Python Packages — <https://developer.rhino3d.com/guides/rhinopython/python-packages>（官方）
