---
slug: gh-autocomplete
type: problem
title: VS Code 裡沒有 Rhino 的自動完成
area: gh
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH20, V12]
priority: P1
related: [gh-link, vsc-settings, vsc-extensions, git-ignore, py-no-module]
---

# VS Code 裡沒有 Rhino 的自動完成

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="VS Code 不認得 Rhino 的名稱；ScriptEditor 產生 stubs 目錄檔，用 extraPaths 指給 VS Code 後就有提示">
<rect class="zone" x="16" y="40" width="234" height="190" rx="6" data-hl="1"/>
<text x="133" y="30" text-anchor="middle">VS Code</text>
<rect class="zone" x="280" y="40" width="160" height="190" rx="6" data-hl="2"/>
<text x="360" y="30" text-anchor="middle">Rhino／GH</text>
<rect class="zone" x="470" y="40" width="234" height="190" rx="6" data-hl="3"/>
<text x="587" y="30" text-anchor="middle">.rhinocode 資料夾</text>
<use class="local" xlink:href="#i-editor" x="93" y="62" width="80" height="80"/>
<g data-s="1-4">
<path d="M105 160 q4 -5 8 0 t8 0 t8 0 t8 0 t8 0 t8 0 t8 0" style="fill:none;stroke:#b8943a;stroke-width:2"/>
<text class="sub" x="133" y="184" text-anchor="middle">畫黃線、沒提示</text>
<use class="bad" xlink:href="#i-no" x="166" y="52" width="30" height="30"/>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-ok" x="166" y="52" width="30" height="30"/>
<text class="sub ok" x="100" y="184" text-anchor="middle">有補完提示</text>
</g>
<use xlink:href="#i-gh-comp" x="324" y="70" width="72" height="72"/>
<text class="sub" x="360" y="160" text-anchor="middle">Script 元件</text>
<g data-s="2">
<use class="ok" xlink:href="#i-ok" x="392" y="56" width="30" height="30"/>
<text class="sub ok" x="360" y="190" text-anchor="middle">照樣能跑</text>
</g>
<use class="local" xlink:href="#i-folder" x="559" y="70" width="56" height="56"/>
<g data-s="3">
<path class="arrow local flow" d="M400 106 H 552" marker-end="url(#a-arrow-local)"/>
<text class="sub" x="476" y="94" text-anchor="middle">自動產生</text>
<text class="mono" x="587" y="150" text-anchor="middle" style="font-size:12px">site-stubs</text>
<text class="sub" x="587" y="172" text-anchor="middle">只列名稱的目錄檔</text>
</g>
<g data-s="4">
<path class="arrow local flow" d="M587 196 C 560 282, 260 282, 234 208" marker-end="url(#a-arrow-local)"/>
<text class="mono" x="400" y="290" text-anchor="middle" style="font-size:12px">extraPaths</text>
</g>
</svg>
<ol class="anim-steps">
<li>VS Code 不認得 Rhino 的名稱，<code>import Rhino</code> 畫黃線。</li>
<li>腳本在 GH 照樣能跑，只是 VS Code 不知道有哪些名稱。</li>
<li>ScriptEditor 會產生 stubs：只列名稱與型別的目錄檔（未驗證）。</li>
<li>在 <code>python.analysis.extraPaths</code> 填 stubs 路徑（未驗證）。</li>
<li>黃線消失、打字有提示；C# 則要靠 <code>.csproj</code>（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：.py 有黃線，用命令面板打開使用者設定 JSON，加入 python.analysis.extraPaths 後出現補完清單">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-bar" x="46.5" y="30" width="253.5" height="28"/>
<rect x="46.5" y="30" width="120" height="28" style="fill:#ffffff"/>
<rect class="v-row" x="48" y="32" width="116" height="24" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="54" y="36" width="16" height="16"/>
<rect class="v-code" x="76" y="40" width="44" height="8" rx="2"/>
<text x="124" y="48">.py</text>
<rect class="v-row" x="70" y="68" width="200" height="20" data-hl="1"/>
<text class="v-dim" x="64" y="80" text-anchor="end">1</text><rect class="v-code2" x="74" y="72" width="110" height="9" rx="2"/>
<path d="M74 87 q3 -3 6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0" style="fill:none;stroke:#b8943a;stroke-width:1.4" data-s="1-3"/>
<text class="v-dim" x="64" y="100" text-anchor="end">2</text><rect class="v-code2" x="74" y="92" width="150" height="9" rx="2"/>
<text class="v-dim" x="64" y="120" text-anchor="end">3</text>
<text class="v-dim" x="64" y="140" text-anchor="end">4</text><rect class="v-code" x="74" y="132" width="160" height="9" rx="2"/>
<text class="v-dim" x="64" y="160" text-anchor="end">5</text><rect class="v-code" x="90" y="152" width="120" height="9" rx="2"/>
<text class="v-dim" x="64" y="180" text-anchor="end">6</text><rect class="v-code" x="90" y="172" width="180" height="9" rx="2"/>
<text class="v-dim" x="64" y="200" text-anchor="end">7</text>
<text class="v-dim" x="64" y="220" text-anchor="end">8</text><rect class="v-code" x="74" y="212" width="130" height="9" rx="2"/>
<text class="v-dim" x="64" y="240" text-anchor="end">9</text><rect class="v-code" x="90" y="232" width="100" height="9" rx="2"/>
<g data-s="5">
<text class="v-dim" x="64" y="260" text-anchor="end">10</text><rect class="v-code" x="90" y="252" width="40" height="9" rx="2"/>
<line class="v-caret" x1="134" y1="249" x2="134" y2="264"/>
<rect class="m-box" x="90" y="268" width="190" height="92"/>
<rect class="m-sel" x="91" y="269" width="188" height="23"/>
<rect class="v-code" x="102" y="277" width="110" height="8" rx="2"/>
<rect class="v-code" x="102" y="300" width="90" height="8" rx="2"/>
<rect class="v-code" x="102" y="323" width="130" height="8" rx="2"/>
<rect class="v-code" x="102" y="346" width="70" height="8" rx="2"/>
</g>
<g data-s="3">
<line x1="300" y1="30" x2="300" y2="396" style="stroke:#e5e5e5"/>
<rect class="v-bar" x="300" y="30" width="419.5" height="28"/>
<rect x="300" y="30" width="150" height="28" style="fill:#ffffff"/>
<rect class="v-code" x="312" y="40" width="100" height="8" rx="2"/>
<rect class="v-row" x="328" y="87" width="384" height="58" data-hl="3"/>
<text class="v-dim" x="322" y="80" text-anchor="end">1</text>
<text x="332" y="80" style="font-family:Consolas,monospace">{</text>
<text class="v-dim" x="322" y="100" text-anchor="end">2</text>
<text x="346" y="100" style="font-family:Consolas,monospace">"python.analysis.extraPaths": [</text>
<text class="v-dim" x="322" y="120" text-anchor="end">3</text>
<text x="360" y="120" style="font-family:Consolas,monospace">"C:/Users/…/py39-rh8/site-stubs/rhino3d-&lt;版號&gt;"</text>
<text class="v-dim" x="322" y="140" text-anchor="end">4</text>
<text x="346" y="140" style="font-family:Consolas,monospace">]</text>
<text class="v-dim" x="322" y="160" text-anchor="end">5</text>
<text x="332" y="160" style="font-family:Consolas,monospace">}</text>
</g>
<g data-s="=2">
<rect class="m-box" x="180" y="36" width="400" height="84"/>
<rect class="v-input" x="188" y="44" width="384" height="24" rx="2"/>
<text x="196" y="61">Preferences: Open User Settings</text>
<rect class="m-sel" x="181" y="74" width="398" height="23"/>
<text class="m-t" x="196" y="90">Preferences: Open User Settings (JSON)</text>
<rect class="v-code" x="196" y="105" width="200" height="8" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=2"><circle class="v-click" cx="420" cy="86" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="680" cy="116" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="100" cy="44" r="12"/></g>
<g data-at="1:-160,-244 2:130,-244 3:390,-214 4:-190,-286">
<path class="v-cursor" transform="translate(290,330)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打開 <code>.py</code>，<code>import Rhino</code> 那一行畫黃線。</li>
<li>按 Ctrl+Shift+P，打開使用者設定的 JSON（未驗證）。</li>
<li>加 <code>python.analysis.extraPaths</code> 與路徑（未驗證）。</li>
<li>存檔後重開 <code>.py</code> 檔，看黃線有沒有消失（未驗證）。</li>
<li>打字時跳出補完清單（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 編輯器｜import Rhino 那一行有黃線｜框黃線</div>

<div class="shot-todo"><b>②</b>VS Code 編輯器｜設好之後打 RG. 跳出清單｜框補完清單</div>

在 VS Code 打開 `.py`，`import Rhino` 那一行畫黃線；打開 `.cs` 則一堆紅線，打字時沒有任何提示。腳本在 GH 裡照樣能跑。

## 原因

VS Code 不認得 Rhino 的名稱：Python 要有 stubs（只列名稱與型別的目錄檔）才知道有哪些東西 [RH20]；C# 的擴充套件要有 `.csproj`（C# 的專案設定檔）才給補完 [V12]。

## 解法

下面兩案都還沒實測（未驗證）。

=== "Python"

    1. 先在 Rhino 開過一次 ScriptEditor，它會自動在 `%USERPROFILE%\.rhinocode\py39-rh8\site-stubs\rhino3d-<版號>\` 產生 stubs（Rhino 9 的資料夾是 `py313-rh9`，未驗證）[RH20]。
    2. 在 VS Code 按 Ctrl+Shift+P，打 **Preferences: Open User Settings (JSON)**，加入下面這段；放使用者設定，不放 `.vscode/settings.json`，路徑才不會進 Git（見 [使用者設定與工作區設定](../win/vsc-settings.md)）。
    3. 存檔後重開 `.py` 檔，看黃線有沒有消失。
    4. Rhino 更新後資料夾名稱裡的版號會變，要改成新的那個 [RH20]。

    ```json
    {
      "python.analysis.extraPaths": [
        "C:/Users/<你的帳號>/.rhinocode/py39-rh8/site-stubs/rhino3d-<版號>"
      ]
    }
    ```

    PyPI 上的 `Rhino-stubs` 套件停在 Rhino 7，不建議用（未驗證）。

=== "C#"

    1. 裝好 .NET SDK（編譯 C# 的工具組）與 C# Dev Kit 擴充套件（見 [要裝的擴充套件](../win/vsc-extensions.md)）[V12]。
    2. 請 AI 在 repo 裡建一個只給 VS Code 看的 `.csproj`，放在 `.cs` 檔所在的資料夾。
    3. 在這個 `.csproj` 加上 Rhino 與 Grasshopper 的 NuGet（C# 的套件庫）參考，存檔後等 VS Code 載入完。
    4. 在 GH 執行仍然靠 `#load`；`.csproj` 產生的 `bin/`、`obj/` 加進 `.gitignore`（見 [.gitignore](../git/git-ignore.md)）。

## 來源

- [RH20] Applicraft：Rhino Python IDE 設定 — <https://www.applicraft.com/tips/rhinoceros/rhino_pythonide>（單一來源）
- [V12] VS Code Marketplace：C# Dev Kit — <https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit>（官方）
