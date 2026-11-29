---
slug: gh-init-failed
type: problem
title: Python 3 failed initialization／environment is corrupted
area: gh
rhino: [8, 9]
errors:
  - "is not yet ready or failed initialization（未驗證）"
  - "Environment \"default\" is corrupted"
  - "Error Initializing Python 3"
  - "Value cannot be null. (Parameter 'source')"
verified: untested
verified_env: ""
verified_date: ""
sources: [RH5, RH14, RH15, RH16]
priority: P1
related: [gh-runtime, win-zh-username, proj-path, py-conda]
---

# Python 3 failed initialization／environment is corrupted

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Rhino 第一次用 Python 3 要上網架環境；被防火牆擋或設定干擾就失敗，重設或刪掉 .rhinocode 後重建">
<rect class="zone" x="16" y="40" width="284" height="190" rx="6" data-hl="4"/>
<text x="158" y="30" text-anchor="middle">Rhino</text>
<text class="sub" x="158" y="252" text-anchor="middle">第一次用 Python 3 時架環境</text>
<rect class="zone" x="544" y="40" width="160" height="190" rx="6" data-hl="1"/>
<text x="624" y="30" text-anchor="middle">網路</text>
<text class="sub" x="624" y="252" text-anchor="middle">pip 下載執行環境</text>
<use class="local" xlink:href="#i-py" x="40" y="70" width="56" height="56"/>
<text class="sub" x="68" y="142" text-anchor="middle">Python 3</text>
<use class="local" xlink:href="#i-folder" x="180" y="70" width="56" height="56"/>
<text class="sub" x="208" y="142" text-anchor="middle">.rhinocode</text>
<use class="bad" xlink:href="#i-no" x="224" y="56" width="30" height="30" data-s="2-4"/>
<use class="ok" xlink:href="#i-ok" x="224" y="56" width="30" height="30" data-s="5"/>
<use class="remote" xlink:href="#i-globe" x="596" y="84" width="56" height="56"/>
<path class="arrow local flow" d="M596 112 H 246" marker-end="url(#a-arrow-local)" data-s="=1"/>
<g data-s="2-3">
<path class="arrow bad" d="M596 106 H 452" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-lock" x="398" y="82" width="48" height="48"/>
<text class="sub bad" x="422" y="152" text-anchor="middle">防火牆／SSL 檢查</text>
</g>
<g data-s="=3">
<text class="sub bad" x="158" y="178" text-anchor="middle">資料夾名稱有特殊字元</text>
<text class="sub bad" x="158" y="198" text-anchor="middle">被 OneDrive 重新導向</text>
<text class="sub bad" x="158" y="218" text-anchor="middle">Anaconda 留下的設定</text>
</g>
<g data-s="=4">
<use class="local" xlink:href="#i-undo" x="56" y="160" width="40" height="40"/>
<text class="sub" x="76" y="220" text-anchor="middle">重設 Runtime</text>
<use class="bad" xlink:href="#i-trash" x="188" y="160" width="40" height="40"/>
<text class="sub" x="208" y="220" text-anchor="middle">刪 .rhinocode</text>
</g>
<g data-s="5">
<path class="arrow ok flow" d="M596 112 H 246" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="158" y="196" text-anchor="middle">環境重建好</text>
</g>
</svg>
<ol class="anim-steps">
<li>第一次用 Python 3，Rhino 要上網用 pip 架好執行環境。</li>
<li>防火牆或學校網路的 SSL 檢查擋下來，初始化就失敗。</li>
<li>資料夾名稱有特殊字元、OneDrive 重導向、Anaconda 殘留，也會失敗。</li>
<li>重設執行環境；不行就刪掉 <code>.rhinocode</code> 讓它重建。</li>
<li>環境重建好，Python 3 就能用。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（ScriptEditor）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Rhino 與 ScriptEditor 操作：初始化錯誤，指令列打 _RhinoCodeLogs，再從 Tools、Advanced 點 Reset Python 3 (CPython) Runtime">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<rect class="v-side" x="0.5" y="30" width="719" height="56"/>
<rect class="v-code" x="12" y="40" width="260" height="8" rx="2"/>
<rect class="v-input" x="8" y="56" width="520" height="24" rx="2" data-hl="2"/>
<rect class="v-code" x="16" y="64" width="44" height="8" rx="2"/>
<text x="70" y="73" style="font-family:Consolas,monospace" data-s="=2">_RhinoCodeLogs</text>
<line class="v-caret" x1="166" y1="61" x2="166" y2="76" data-s="=2"/>
<rect x="0.5" y="86" width="719" height="333.5" style="fill:#dcdcdc"/>
<rect class="v-frame" x="100" y="96" width="520" height="308" rx="4"/>
<rect class="v-bar" x="100" y="96" width="520" height="26"/>
<text class="v-dim" x="360" y="113" text-anchor="middle">ScriptEditor</text>
<text class="v-dim" x="604" y="114" text-anchor="middle">✕</text>
<rect class="v-bar" x="100" y="122" width="520" height="22"/>
<rect class="v-code" x="112" y="129" width="30" height="8" rx="2"/>
<rect class="v-code" x="152" y="129" width="30" height="8" rx="2"/>
<rect class="v-row" x="190" y="124" width="46" height="18" rx="2" data-hl="3"/>
<text x="196" y="137">Tools</text>
<rect class="v-code" x="246" y="129" width="30" height="8" rx="2"/>
<text class="v-dim" x="124" y="168" text-anchor="end">1</text><rect class="v-code" x="134" y="160" width="110" height="9" rx="2"/>
<text class="v-dim" x="124" y="188" text-anchor="end">2</text><rect class="v-code2" x="134" y="180" width="160" height="9" rx="2"/>
<text class="v-dim" x="124" y="208" text-anchor="end">3</text>
<text class="v-dim" x="124" y="228" text-anchor="end">4</text><rect class="v-code" x="134" y="220" width="220" height="9" rx="2"/>
<text class="v-dim" x="124" y="248" text-anchor="end">5</text><rect class="v-code" x="150" y="240" width="180" height="9" rx="2"/>
<text class="v-dim" x="124" y="268" text-anchor="end">6</text><rect class="v-code" x="150" y="260" width="120" height="9" rx="2"/>
<rect class="v-side" x="100.5" y="296" width="519" height="107.5"/>
<rect class="v-row" x="108" y="312" width="300" height="24" rx="2" data-hl="1"/>
<g data-s="1-4">
<text x="116" y="328" style="font-family:Consolas,monospace;fill:#b4474a">Environment "default" is corrupted</text>
</g>
<g data-s="5">
<rect class="v-code" x="116" y="320" width="200" height="8" rx="2"/>
</g>
<g data-s="3-4">
<rect class="m-box" x="190" y="144" width="150" height="92"/>
<rect class="v-code" x="202" y="152" width="80" height="8" rx="2"/>
<rect class="v-code" x="202" y="175" width="96" height="8" rx="2"/>
<rect class="m-sel" x="191" y="190" width="148" height="23"/>
<text class="m-t" x="202" y="206">Advanced</text>
<text class="m-t" x="326" y="206">›</text>
<rect class="v-code" x="202" y="221" width="70" height="8" rx="2"/>
<rect class="m-box" x="340" y="186" width="250" height="72"/>
<rect class="v-code" x="352" y="194" width="120" height="8" rx="2"/>
<rect class="m-sel" x="341" y="209" width="248" height="23" data-s="=4"/>
<text class="m-t" x="352" y="225">Reset Python 3 (CPython) Runtime</text>
<rect class="v-code" x="352" y="240" width="90" height="8" rx="2"/>
</g>
<g data-s="=2"><circle class="v-click" cx="300" cy="70" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="260" cy="202" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="470" cy="221" r="12"/></g>
<g data-at="1:-50,70 2:-170,-200 3:-210,-68 4:0,-49">
<path class="v-cursor" transform="translate(470,270)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>開 <b>ScriptEditor</b> 就跳出紅字：Python 3 初始化失敗。</li>
<li>在 Rhino 指令列打 <code>_RhinoCodeLogs</code>，複製有 Error 的行。</li>
<li>在 ScriptEditor 點 <b>Tools</b> &gt; <b>Advanced</b>。</li>
<li>點 <b>Reset Python 3 (CPython) Runtime</b>。</li>
<li>重開 ScriptEditor，讓它重新架好環境。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>ScriptEditor｜Python 3 初始化失敗｜框訊息</div>

<div class="shot-todo"><b>②</b>ScriptEditor 的 Tools > Advanced 選單｜展開｜框 Reset Python 3 (CPython) Runtime</div>

開 ScriptEditor 或 Python 3 Script 元件時，出現下面其中一種（第一行前面還有版本號；原文待實測補，未驗證）：

```text
Language Python 3.9.10 ... is not yet ready or failed initialization
Environment "default" is corrupted
Error Initializing Python 3
Value cannot be null. (Parameter 'source')
```

## 原因

第一次用 Python 3 時，Rhino 要上網用 pip 架好執行環境，防火牆或公司、學校網路的 SSL 檢查會擋下來 [RH15]。使用者資料夾名稱有特殊字元或被 OneDrive 重新導向 [RH14]，或 Anaconda 留下的 `PYTHONPATH`、`pip.ini` [RH16]，也會讓它起不來。

## 解法

1. 在 Rhino 指令列打 `_RhinoCodeLogs` 與 `_SystemInfo`，把出現 Error 的那幾行複製下來，問人或問 AI 時一起貼上。
2. 在 ScriptEditor 點 **Tools** > **Advanced** > **Reset Python 3 (CPython) Runtime**，再重開 ScriptEditor [RH5]。
3. 還是不行：完全關閉所有 Rhino 視窗，在檔案總管把 `%USERPROFILE%\.rhinocode` 資料夾刪掉，再開 ScriptEditor 讓它重建 [RH14]。
4. 仍失敗：到 Windows 的「環境變數」看有沒有 `PYTHONPATH`，以及 `C:\ProgramData\pip\pip.ini` 是否存在，這兩個多半是 Anaconda 留下的 [RH16]。

```text
_RhinoCodeLogs
_SystemInfo
```

刪掉 `.rhinocode` 會一併清掉 Rhino 裡裝過的套件，之後重算時會重新下載。

## 預防

Windows 帳號用英文名稱、使用者資料夾不要被 OneDrive 重新導向（見 [使用者名稱是中文](../win/win-zh-username.md)、[專案路徑](../proj/proj-path.md)）。

## 來源

- [RH5] Rhino Developer：Python Virtual Environments — <https://developer.rhino3d.com/guides/scripting/advanced-pyvenvs>（官方）
- [RH14] McNeel 論壇：Python3 / C# failing in Rhino 9 Beta even after deleting .rhinocode — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源，未下結論）
- [RH15] McNeel 論壇：Script Editor Python 3.9.10 initialization fails — <https://discourse.mcneel.com/t/script-editor-python-3-9-10-initialization-fails/203491>（單一來源）
- [RH16] McNeel 論壇：Rhino fails to install Python runtime — <https://discourse.mcneel.com/t/rhino-fails-to-install-python-runtime/191900>（單一來源）
