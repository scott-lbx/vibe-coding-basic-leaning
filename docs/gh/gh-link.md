---
slug: gh-link
type: concept
title: "VS Code 與 GH 的連接"
area: gh
rhino: [8]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [L2, RH4, RH6, RH9]
priority: P1
related: [gh-path, gh-unchanged, gh-r-pkg, gh-autocomplete, gh-rhinocode, git-what, git-ignore, git-conflict-gh]
---

# VS Code 與 GH 的連接

**程式碼放 repo（被 Git 記錄的資料夾），用 VS Code 寫；Script 元件只留載入那幾行，指到同一個檔。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="VS Code 存檔到 repo 資料夾，C# Script 用 #load、Python 3 Script 用 # env: 讀同一個檔">
<rect class="zone" x="16" y="40" width="180" height="190" rx="6" data-hl="1"/>
<text x="106" y="30" text-anchor="middle">VS Code</text>
<text class="sub" x="106" y="252" text-anchor="middle">寫程式、存檔</text>
<rect class="zone" x="226" y="40" width="200" height="190" rx="6" data-hl="4"/>
<text x="326" y="30" text-anchor="middle">repo 資料夾</text>
<text class="sub" x="326" y="252" text-anchor="middle">程式碼都在這裡</text>
<rect class="zone" x="504" y="40" width="200" height="190" rx="6"/>
<text x="604" y="30" text-anchor="middle">GH</text>
<text class="sub" x="604" y="252" text-anchor="middle">元件只留載入那幾行</text>
<use class="local" xlink:href="#i-editor" x="66" y="76" width="80" height="80"/>
<use class="local" xlink:href="#i-file" x="236" y="56" width="44" height="44"/>
<text class="mono" x="284" y="84">src/Helpers.cs</text>
<use class="local" xlink:href="#i-file" x="236" y="116" width="44" height="44"/>
<text class="mono" x="284" y="144">src/mymodule.py</text>
<g data-s="=1">
<path class="arrow local flow" d="M150 104 C 190 104, 200 80, 232 78" marker-end="url(#a-arrow-local)"/>
<path class="arrow local flow" d="M150 120 C 190 120, 200 138, 232 138" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="190" y="176" text-anchor="middle">存檔</text>
</g>
<use xlink:href="#i-cs" x="516" y="54" width="48" height="48"/>
<text class="sub" x="570" y="82">C# Script</text>
<use xlink:href="#i-py" x="516" y="114" width="48" height="48"/>
<text class="sub" x="570" y="142">Python 3 Script</text>
<g data-s="2">
<path class="arrow ok" d="M408 78 H 510" marker-end="url(#a-arrow-ok)"/>
<text class="mono ok" x="459" y="70" text-anchor="middle">#load</text>
</g>
<g data-s="3">
<path class="arrow ok" d="M418 138 H 510" marker-end="url(#a-arrow-ok)"/>
<text class="mono ok" x="464" y="130" text-anchor="middle"># env:</text>
<text class="sub ok" x="464" y="158" text-anchor="middle">再 import</text>
</g>
<g data-s="4">
<use class="mute" xlink:href="#i-file-gh" x="516" y="172" width="44" height="44"/>
<text class="sub ok" x="570" y="200">.gh 不用改</text>
<text class="sub ok" x="326" y="206" text-anchor="middle">Git 看得出改了什麼</text>
</g>
</svg>
<ol class="anim-steps">
<li>在 VS Code 寫程式、存檔，檔案都放在 repo 資料夾。</li>
<li><b>C# Script</b> 元件用 <code>#load</code> 把 Helpers.cs 讀進來。</li>
<li><b>Python 3 Script</b> 元件用 <code># env:</code> 加路徑，再 <code>import</code>。</li>
<li>改程式只動 repo 裡的文字檔，.gh 不用改，Git 看得出改了什麼。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code＋Grasshopper）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 與 Grasshopper 並排：Python 3 Script 用 # env: 加 import、C# Script 用 #load，都讀 repo 裡同一個檔">
<rect class="v-frame" x="8" y="8" width="292" height="404" rx="6"/>
<rect class="v-bar" x="8.5" y="8.5" width="291" height="26"/>
<text class="v-dim" x="154" y="26" text-anchor="middle">my-project</text>
<rect class="v-side" x="8.5" y="34.5" width="32" height="353.5"/>
<use class="v-icon-on" xlink:href="#i-file" x="14" y="44" width="20" height="20"/>
<use class="v-icon" xlink:href="#i-search" x="14" y="80" width="20" height="20"/>
<rect class="v-side" x="40.5" y="34.5" width="120" height="353.5"/>
<rect class="v-code" x="50" y="46" width="60" height="7" rx="2"/>
<text class="v-dim" x="48" y="76">⌄</text>
<text x="60" y="76">src</text>
<rect class="v-row" x="42" y="83" width="117" height="20" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="60" y="85" width="15" height="15"/>
<text x="79" y="97">Helpers.cs</text>
<rect class="v-row" x="42" y="105" width="117" height="20" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="60" y="107" width="15" height="15"/>
<text x="79" y="119">mymodule.py</text>
<rect class="v-code" x="50" y="136" width="70" height="7" rx="2"/><rect class="v-code" x="50" y="154" width="54" height="7" rx="2"/>
<rect class="v-bar" x="160.5" y="34.5" width="139" height="24"/>
<rect x="160.5" y="34.5" width="96" height="24" style="fill:#ffffff"/>
<text x="168" y="51" style="font-size:11px">mymodule.py</text>
<rect class="v-code2" x="172" y="74" width="70" height="8" rx="2"/>
<rect class="v-code" x="172" y="94" width="110" height="8" rx="2"/>
<rect class="v-code" x="184" y="114" width="96" height="8" rx="2"/>
<rect class="v-code" x="184" y="134" width="80" height="8" rx="2"/>
<rect class="v-code2" x="172" y="164" width="60" height="8" rx="2"/>
<rect class="v-code" x="184" y="184" width="100" height="8" rx="2"/>
<rect class="v-status" x="8.5" y="388" width="291" height="23.5"/>
<rect class="v-frame" x="312" y="8" width="400" height="404" rx="6"/>
<rect class="v-bar" x="312.5" y="8.5" width="399" height="26"/>
<rect class="v-code" x="462" y="18" width="100" height="8" rx="2"/>
<rect class="gh-canvas" x="312.5" y="34.5" width="399" height="377"/>
<path class="gh-grid" d="M312.5 94H711.5M312.5 154H711.5M312.5 214H711.5M312.5 274H711.5M312.5 334H711.5M312.5 394H711.5M372 34.5V411.5M432 34.5V411.5M492 34.5V411.5M552 34.5V411.5M612 34.5V411.5M672 34.5V411.5"/>
<rect class="gh-comp" x="360" y="60" width="110" height="56" rx="6" data-hl="4"/>
<circle class="gh-port" cx="360" cy="78" r="4"/><circle class="gh-port" cx="360" cy="98" r="4"/><circle class="gh-port" cx="470" cy="88" r="4"/>
<use class="v-icon" xlink:href="#i-cs" x="397" y="70" width="36" height="36"/>
<rect class="gh-comp" x="540" y="60" width="110" height="56" rx="6" data-hl="2"/>
<circle class="gh-port" cx="540" cy="78" r="4"/><circle class="gh-port" cx="540" cy="98" r="4"/><circle class="gh-port" cx="650" cy="88" r="4"/>
<use class="v-icon" xlink:href="#i-py" x="577" y="70" width="36" height="36"/>
<g data-s="2">
<rect class="v-frame" x="324" y="140" width="376" height="260" rx="4"/>
<rect class="v-bar" x="324.5" y="140.5" width="375" height="24"/>
<rect class="v-code" x="462" y="148" width="100" height="8" rx="2"/>
<text class="v-dim" x="682" y="157">✕</text>
</g>
<g data-s="2-3">
<rect class="v-row" x="350" y="174" width="344" height="82" data-hl="3"/>
<text class="v-dim" x="344" y="188" text-anchor="end">1</text><text class="mono" x="356" y="188">#! python 3</text>
<text class="v-dim" x="344" y="208" text-anchor="end">2</text><text class="mono" x="356" y="208"># env: C:/gh-projects/my-project/src</text>
<text class="v-dim" x="344" y="228" text-anchor="end">3</text><text class="mono" x="356" y="228">#r: numpy</text>
<text class="v-dim" x="344" y="248" text-anchor="end">4</text><text class="mono" x="356" y="248">import mymodule</text>
</g>
<g data-s="4">
<rect class="v-row" x="350" y="174" width="344" height="42" data-hl="4"/>
<text class="v-dim" x="344" y="188" text-anchor="end">1</text><text class="mono" x="356" y="188">#load "C:\gh-projects\my-project\src\Helpers.cs"</text>
<text class="v-dim" x="344" y="208" text-anchor="end">2</text><text class="mono" x="356" y="208">#r "nuget: 名稱, 版本"</text>
</g>
<g data-s="5">
<path class="gh-wire flow" d="M158 93 C 250 93, 280 78, 350 78"/>
<path d="M349 73 L 358 78 L 349 83 z" style="fill:#3a3a3a"/>
<path class="gh-wire flow" d="M158 115 C 300 130, 480 130, 530 101"/>
<path d="M536 98 L 530.7 106.8 L 525.7 98.2 z" style="fill:#3a3a3a"/>
</g>
<g data-s="=1"><circle class="v-click" cx="110" cy="116" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="595" cy="88" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="415" cy="88" r="14"/></g>
<g data-at="1:-120,-84 2:365,-112 3:370,30 4:185,-112">
<path class="v-cursor" transform="translate(230,200)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 VS Code 打開 repo，在 <b>src</b> 裡改 mymodule.py、存檔。</li>
<li>到 GH，雙擊 <b>Python 3 Script</b> 元件打開編輯器。</li>
<li>編輯器只留載入那幾行：<code># env:</code> 指到 src，再 <code>import mymodule</code>。</li>
<li>雙擊 <b>C# Script</b> 元件：用 <code>#load</code> 指到 Helpers.cs。</li>
<li>兩個元件讀的都是 repo 裡的檔；之後只在 VS Code 改。</li>
</ol>
</div>
</figure>

## 說明

| 要接什麼 | C# | Python |
|---|---|---|
| 程式碼放哪 | repo 資料夾，見 [Git、GitHub 與 VS Code 的分工](../git/git-what.md) | 同左 |
| 自己的程式碼 | `#load "絕對路徑"`（[路徑寫法](gh-path.md)） | `# env: 資料夾`＋`import`（[路徑寫法](gh-path.md)） |
| 外部套件 | `#r "nuget: 名稱, 版本"`（NuGet：C# 的套件庫）[RH9] | `#r:`、`#venv:`（[套件](gh-r-pkg.md)） |
| VS Code 自動完成 | 見 [自動完成](gh-autocomplete.md) | 見 [自動完成](gh-autocomplete.md) |
| 從終端機叫 Rhino 跑 | — | [rhinocode](gh-rhinocode.md) |

改程式只動 repo 裡的文字檔，.gh 檔不用跟著改，Git 也看得出每次改了什麼。存檔後 GH 不一定馬上讀到新版，見下面「改了卻沒變」。

=== "C#"

    ```csharp
    #load "C:\gh-projects\my-project\src\Helpers.cs"
    #r "nuget: 名稱, 版本"
    ```

=== "Python"

    ```python
    #! python 3
    # env: C:/gh-projects/my-project/src
    #r: numpy
    import mymodule
    ```

## 常見狀況

- [#load 與 # env: 的路徑](gh-path.md)
- [VS Code 修改沒反映到 GH](gh-unchanged.md)
- [GH 的 Python 套件（No module named 'numpy'）](gh-r-pkg.md)
- [VS Code 裡的 Rhino 自動完成](gh-autocomplete.md)
- [.gitignore 排除清單](../git/git-ignore.md)（.gh 檔進 Git、備份檔不進）
- [.gh 檔衝突（Cannot merge binary files）](../conflict/git-conflict-gh.md)（兩個人都改了同一個 .gh）

## 來源

- [L2] 11 月回顧：長期教學文件建議（`#load` 絕對路徑在 Rhino 8 實測）— 本機草稿
- [RH4] Rhino Developer：Scripting Component — <https://developer.rhino3d.com/guides/scripting/scripting-component>（官方）
- [RH6] Rhino Developer：Python Packages — <https://developer.rhino3d.com/guides/rhinopython/python-packages>（官方）
- [RH9] Rhino Developer：Scripting C# — <https://developer.rhino3d.com/guides/scripting/scripting-csharp>（官方）
