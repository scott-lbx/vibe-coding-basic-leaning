---
slug: gh-script
type: concept
title: Script 元件：放上畫布、開編輯器、改輸入輸出
area: gh
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH2, RH4]
priority: P1
related: [gh-runtime, gh-script-errors, gh-link, gh-r-pkg]
---

# Script 元件：放上畫布、開編輯器、改輸入輸出

**Script 元件是能自己寫內容的電池：從 Maths 分頁拉出來，雙擊開編輯器。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Script 元件從 Maths 分頁拉到畫布，雙擊打開編輯器，輸入端可一次拿一個、一串或整棵資料樹">
<rect class="zone" x="16" y="40" width="210" height="190" rx="6" data-hl="1"/>
<text x="121" y="30" text-anchor="middle">Maths 分頁</text>
<text class="sub" x="121" y="252" text-anchor="middle">Script 面板</text>
<rect class="zone" x="250" y="40" width="220" height="190" rx="6" data-hl="4"/>
<text x="360" y="30" text-anchor="middle">畫布</text>
<text class="sub" x="360" y="252" text-anchor="middle">能自己寫內容的電池</text>
<rect class="zone" x="494" y="40" width="210" height="190" rx="6" data-hl="3"/>
<text x="599" y="30" text-anchor="middle">編輯器</text>
<text class="sub" x="599" y="252" text-anchor="middle">ScriptEditor</text>
<use class="local" xlink:href="#i-cs" x="36" y="62" width="48" height="48"/>
<text x="92" y="92">C# Script</text>
<use class="local" xlink:href="#i-py" x="36" y="132" width="48" height="48"/>
<text x="92" y="162">Python 3 Script</text>
<g data-s="=2">
<path class="arrow local flow" d="M196 122 C 240 122, 260 106, 304 106" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="252" y="140" text-anchor="middle">拉出來</text>
</g>
<use class="local" xlink:href="#i-gh-comp" x="312" y="58" width="96" height="96" data-s="2"/>
<g data-s="=3">
<path class="arrow mute flow" d="M410 106 H 548" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="470" y="96" text-anchor="middle">雙擊</text>
</g>
<g data-s="3">
<use xlink:href="#i-editor" x="559" y="62" width="80" height="80"/>
<text class="mono" x="599" y="172" text-anchor="middle">#! python 3</text>
<text class="sub" x="599" y="194" text-anchor="middle">第一行指定 Python 3</text>
</g>
<g data-s="4">
<circle class="node local" cx="276" cy="186" r="6"/>
<text class="sub" x="276" y="214" text-anchor="middle">Item</text>
<circle class="node local" cx="320" cy="186" r="6"/><circle class="node local" cx="338" cy="186" r="6"/><circle class="node local" cx="356" cy="186" r="6"/>
<text class="sub" x="338" y="214" text-anchor="middle">List</text>
<path class="thin" d="M396 186 L 414 174 M396 186 L 414 198"/>
<circle class="node local" cx="396" cy="186" r="5"/>
<circle class="node local" cx="414" cy="174" r="5"/><circle class="node local" cx="430" cy="174" r="5"/>
<circle class="node local" cx="414" cy="198" r="5"/><circle class="node local" cx="430" cy="198" r="5"/>
<text class="sub" x="413" y="222" text-anchor="middle">Tree</text>
</g>
</svg>
<ol class="anim-steps">
<li>Script 元件在 <b>Maths</b> 分頁的 <b>Script</b> 面板，有 C# 和 Python 3。</li>
<li>拉到畫布上，它就是一顆能自己寫內容的電池。</li>
<li>雙擊元件打開編輯器；Python 第一行寫 <code>#! python 3</code>。</li>
<li>輸入端一次拿一個值、一串，還是整棵資料樹，跟電池吃資料一樣。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Grasshopper 操作：Maths 分頁拉出 Python 3 Script，雙擊開 ScriptEditor，點加號增加輸入端，右鍵選 Access">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-bar" x="0.5" y="30" width="719" height="22"/>
<rect class="v-code" x="14" y="38" width="34" height="7" rx="2"/><rect class="v-code" x="60" y="38" width="34" height="7" rx="2"/><rect class="v-code" x="106" y="38" width="34" height="7" rx="2"/>
<rect class="v-row" x="150" y="32" width="54" height="19" rx="2" data-hl="1"/>
<text x="177" y="46" text-anchor="middle" style="font-weight:700">Maths</text>
<rect class="v-code" x="216" y="38" width="34" height="7" rx="2"/><rect class="v-code" x="262" y="38" width="34" height="7" rx="2"/>
<rect class="v-side" x="0.5" y="52" width="719" height="68"/>
<rect class="v-code" x="20" y="62" width="28" height="28" rx="3"/><rect class="v-code" x="56" y="62" width="28" height="28" rx="3"/><rect class="v-code" x="92" y="62" width="28" height="28" rx="3"/>
<rect class="v-code" x="40" y="104" width="60" height="7" rx="2"/>
<rect class="v-code" x="150" y="62" width="28" height="28" rx="3"/><rect class="v-code" x="186" y="62" width="28" height="28" rx="3"/><rect class="v-code" x="222" y="62" width="28" height="28" rx="3"/>
<rect class="v-code" x="170" y="104" width="60" height="7" rx="2"/>
<rect class="v-row" x="312" y="58" width="80" height="40" rx="3" data-hl="2"/>
<use class="v-icon" xlink:href="#i-cs" x="318" y="60" width="34" height="34"/>
<use class="v-icon" xlink:href="#i-py" x="356" y="60" width="34" height="34"/>
<text class="v-dim" x="352" y="113" text-anchor="middle">Script</text>
<rect class="v-code" x="440" y="62" width="28" height="28" rx="3"/><rect class="v-code" x="476" y="62" width="28" height="28" rx="3"/>
<rect class="v-code" x="452" y="104" width="40" height="7" rx="2"/>
<g data-s="=2">
<rect class="m-box" x="390" y="96" width="112" height="22" rx="3"/>
<text class="m-t" x="398" y="111">Python 3 Script</text>
</g>
<rect class="gh-canvas" x="0.5" y="120" width="719" height="299.5"/>
<path class="gh-grid" d="M0.5 180H719.5M0.5 240H719.5M0.5 300H719.5M0.5 360H719.5M60 120V419.5M120 120V419.5M180 120V419.5M240 120V419.5M300 120V419.5M360 120V419.5M420 120V419.5M480 120V419.5M540 120V419.5M600 120V419.5M660 120V419.5"/>
<g data-s="3">
<rect class="gh-comp" x="110" y="200" width="120" height="80" rx="6" data-hl="4"/>
<circle class="gh-port" cx="110" cy="220" r="4" data-hl="6"/><circle class="gh-port" cx="110" cy="240" r="4"/>
<circle class="gh-port" cx="230" cy="240" r="4"/>
<rect class="v-code" x="117" y="216" width="14" height="8" rx="2"/><rect class="v-code" x="117" y="236" width="14" height="8" rx="2"/><rect class="v-code" x="209" y="236" width="14" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-py" x="146" y="216" width="48" height="48"/>
</g>
<g data-s="5">
<circle class="gh-port" cx="110" cy="260" r="4"/>
<rect class="v-code" x="117" y="256" width="14" height="8" rx="2"/>
</g>
<g data-s="=5">
<text class="gh-t" x="120" y="276" style="font-size:12px">⊕</text>
<text class="gh-t" x="134" y="276" style="font-size:12px">⊖</text>
</g>
<g data-s="4">
<rect class="v-frame" x="380" y="132" width="328" height="276" rx="4"/>
<rect class="v-bar" x="380.5" y="132.5" width="327" height="26"/>
<text x="392" y="150">ScriptEditor</text>
<text class="v-dim" x="690" y="150">✕</text>
<rect class="v-bar" x="380.5" y="158.5" width="327" height="22"/>
<rect class="v-code" x="390" y="166" width="30" height="7" rx="2"/><rect class="v-code" x="430" y="166" width="30" height="7" rx="2"/><rect class="v-code" x="470" y="166" width="30" height="7" rx="2"/>
<text class="v-dim" x="404" y="204" text-anchor="end">1</text><text class="mono" x="414" y="204">#! python 3</text>
<text class="v-dim" x="404" y="222" text-anchor="end">2</text>
<text class="v-dim" x="404" y="240" text-anchor="end">3</text><rect class="v-code" x="414" y="232" width="200" height="8" rx="2"/>
<text class="v-dim" x="404" y="258" text-anchor="end">4</text><rect class="v-code" x="414" y="250" width="250" height="8" rx="2"/>
<text class="v-dim" x="404" y="276" text-anchor="end">5</text><rect class="v-code" x="414" y="268" width="160" height="8" rx="2"/>
<text class="v-dim" x="404" y="294" text-anchor="end">6</text><rect class="v-code" x="414" y="286" width="220" height="8" rx="2"/>
</g>
<g data-s="6">
<rect class="m-box" x="114" y="224" width="170" height="124" rx="3"/>
<rect class="v-input" x="122" y="230" width="154" height="18" rx="2"/>
<rect class="v-code" x="128" y="236" width="60" height="7" rx="2"/>
<line class="m-sep" x1="118" y1="254" x2="280" y2="254"/>
<rect class="v-code" x="126" y="262" width="80" height="7" rx="2"/>
<line class="m-sep" x1="118" y1="278" x2="280" y2="278"/>
<text class="m-t" x="126" y="296">Item Access</text>
<rect class="m-sel" x="116" y="302" width="166" height="18"/>
<text class="m-t" x="126" y="315">List Access</text>
<text class="m-t" x="126" y="334">Tree Access</text>
</g>
<g data-s="=1"><circle class="v-click" cx="177" cy="42" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="378" cy="76" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="170" cy="240" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="126" cy="271" r="10"/></g>
<g data-s="=6"><circle class="v-click" cx="200" cy="311" r="12"/></g>
<g data-at="1:-23,-269 2:178,-235 3:-30,-71 4:-30,-71 5:-74,-40">
<path class="v-cursor" transform="translate(200,311)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點上方的 <b>Maths</b> 分頁。</li>
<li>在 <b>Script</b> 面板按住 <b>Python 3 Script</b> 往下拖。</li>
<li>放到畫布上，元件就出現了。</li>
<li>在元件上雙擊，跳出 <b>ScriptEditor</b>；第一行寫 <code>#! python 3</code>。</li>
<li>放大元件，點輸入端旁的 <b>⊕</b> 多一個輸入端，<b>⊖</b> 是減少。</li>
<li>輸入端右鍵選 <b>Item</b>／<b>List</b>／<b>Tree Access</b>（選單位置未驗證）。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>GH 的 Maths 分頁 Script 面板｜展開｜框 C# Script 與 Python 3 Script</div>

<div class="shot-todo"><b>②</b>Script 元件的編輯器｜開啟中｜框編輯區</div>

<div class="shot-todo"><b>③</b>Script 元件輸入端右鍵選單｜展開｜框改名與 Item Access／List Access／Tree Access</div>

## 說明

| 想做什麼 | 怎麼做 |
|---|---|
| 放上畫布 | **Maths** 分頁的 **Script** 面板，拉出 **C# Script** 或 **Python 3 Script** [RH4] |
| 打開編輯器 | 在元件上雙擊，跳出 ScriptEditor（Rhino 的腳本編輯器） |
| 增減輸入輸出 | 放大元件，點輸入端或輸出端旁的 ⊕／⊖ [RH4] |
| 改輸入輸出名稱 | 在輸入端或輸出端按右鍵改名（選單位置未驗證） |
| 一次拿幾個值 | 輸入端右鍵選 **Item Access**、**List Access** 或 **Tree Access**（選單位置未驗證） |

Item／List／Tree Access 就是「這個輸入端一次拿一個值、一串、還是整棵資料樹」，跟電池吃資料的方式一樣。Python 腳本第一行寫 `#! python 3`，就指定用 Python 3 跑 [RH2]。

```python
#! python 3
```

## 常見狀況

- [元件變紅：錯誤在哪看、怎麼複製給 AI](gh-script-errors.md)
- [在 VS Code 改了，GH 結果沒變](gh-unchanged.md)
- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)

## 來源

- [RH2] Rhino Developer：Scripting Python — <https://developer.rhino3d.com/guides/scripting/scripting-python>（官方）
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
