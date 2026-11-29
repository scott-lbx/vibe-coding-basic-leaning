---
slug: win-start
type: concept
title: "開始之前的準備（VS Code、終端機、GitHub 帳號）"
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V30, V31, V32, V33, V34, V6, G90, W17]
priority: P1
related: [win-terminal, vsc-open-folder, git-setup, vsc-trust, win-not-found]
---

# 開始之前的準備（VS Code、終端機、GitHub 帳號）

**先備好三樣：VS Code、終端機（打字下指令的視窗）、GitHub 帳號。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="開始之前的四件事：裝 VS Code、開專案資料夾、打開終端機、註冊 GitHub 帳號">
<rect class="zone" x="11" y="50" width="146" height="190" rx="6" data-hl="1"/>
<rect class="zone" x="195" y="50" width="146" height="190" rx="6" data-hl="2"/>
<rect class="zone" x="379" y="50" width="146" height="190" rx="6" data-hl="3"/>
<rect class="zone" x="563" y="50" width="146" height="190" rx="6" data-hl="4"/>
<text x="84" y="38" text-anchor="middle">裝 VS Code</text>
<text x="268" y="38" text-anchor="middle">開專案資料夾</text>
<text x="452" y="38" text-anchor="middle">打開終端機</text>
<text x="636" y="38" text-anchor="middle">註冊 GitHub 帳號</text>
<use class="local" xlink:href="#i-editor" x="56" y="72" width="56" height="56"/>
<use class="local" xlink:href="#i-folder" x="240" y="72" width="56" height="56"/>
<use class="local" xlink:href="#i-terminal" x="424" y="72" width="56" height="56"/>
<use class="remote" xlink:href="#i-user" x="608" y="72" width="56" height="56"/>
<text class="mono" x="84" y="154" text-anchor="middle">User Installer</text>
<text class="sub" x="84" y="180" text-anchor="middle">寫程式用的編輯器</text>
<text class="mono" x="268" y="154" text-anchor="middle">File &gt; Open Folder</text>
<text class="sub" x="268" y="180" text-anchor="middle">檔案列在 Explorer</text>
<text class="mono" x="452" y="154" text-anchor="middle">New Terminal</text>
<text class="sub" x="452" y="180" text-anchor="middle">提示字元開頭是 PS</text>
<text class="mono" x="636" y="154" text-anchor="middle">github.com/signup</text>
<text class="sub" x="636" y="180" text-anchor="middle">過程中驗證 email</text>
<path class="arrow" d="M161 145 H 189" marker-end="url(#a-arrow)"/>
<path class="arrow" d="M345 145 H 373" marker-end="url(#a-arrow)"/>
<path class="arrow" d="M529 145 H 557" marker-end="url(#a-arrow)"/>
<use class="ok" xlink:href="#i-ok" x="123" y="56" width="28" height="28" data-s="2"/>
<use class="ok" xlink:href="#i-ok" x="307" y="56" width="28" height="28" data-s="3"/>
<use class="ok" xlink:href="#i-ok" x="491" y="56" width="28" height="28" data-s="4"/>
<use class="ok" xlink:href="#i-ok" x="675" y="56" width="28" height="28" data-s="5"/>
<g data-s="5">
<text class="sub" x="84" y="220" text-anchor="middle">只做一次</text>
<text class="sub" x="268" y="220" text-anchor="middle">每次開工都做</text>
<text class="sub" x="452" y="220" text-anchor="middle">每次開工都做</text>
<text class="sub" x="636" y="220" text-anchor="middle">只做一次</text>
</g>
</svg>
<ol class="anim-steps">
<li>裝 VS Code（寫程式用的編輯器）：下載 <b>User Installer</b> 執行。</li>
<li>用 <b>File &gt; Open Folder</b> 開專案資料夾，檔案列在 <b>Explorer</b>。</li>
<li>點 <b>Terminal &gt; New Terminal</b> 打開終端機，提示字元開頭是 <code>PS</code>。</li>
<li>到 <code>github.com/signup</code> 註冊 GitHub 帳號，過程中要驗證 email。</li>
<li>裝 VS Code 和註冊帳號只做一次；開資料夾、開終端機每次開工都做。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code：用 File、Open Folder 開專案資料夾，再用 Terminal、New Terminal 打開終端機">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-row" x="50" y="5" width="36" height="20" rx="3" data-hl="2"/>
<text x="58" y="20">File</text>
<rect class="v-code" x="96" y="12" width="30" height="7" rx="2"/>
<rect class="v-code" x="136" y="12" width="44" height="7" rx="2"/>
<rect class="v-code" x="190" y="12" width="30" height="7" rx="2"/>
<rect class="v-code" x="230" y="12" width="20" height="7" rx="2"/>
<rect class="v-code" x="260" y="12" width="24" height="7" rx="2"/>
<rect class="v-row" x="292" y="5" width="64" height="20" rx="3" data-hl="4"/>
<text x="298" y="20">Terminal</text>
<rect class="v-code" x="366" y="12" width="30" height="7" rx="2"/>
<rect class="v-code" x="470" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect x="0.5" y="36" width="2.5" height="36" style="fill:#005fb8"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="209.5" height="366"/>
<text class="v-head" x="60" y="50">EXPLORER</text>
<g data-s="1-2">
<rect class="v-code" x="60" y="66" width="150" height="7" rx="2"/>
<rect class="v-code" x="60" y="80" width="110" height="7" rx="2"/>
</g>
<g data-s="3">
<text class="v-dim" x="58" y="76">⌄</text>
<text x="72" y="76" style="font-weight:700;font-size:11px">my-project</text>
<rect class="v-row" x="50" y="84" width="202" height="70" data-hl="3"/>
<use class="v-icon" xlink:href="#i-folder" x="66" y="88" width="17" height="17"/>
<rect class="v-code" x="88" y="93" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="110" width="17" height="17"/>
<rect class="v-code" x="88" y="115" width="90" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="132" width="17" height="17"/>
<rect class="v-code" x="88" y="137" width="60" height="8" rx="2"/>
</g>
<rect class="v-bar" x="256" y="30" width="463.5" height="30"/>
<rect x="256" y="30" width="140" height="30" style="fill:#ffffff"/>
<rect class="v-code" x="270" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="280" y="84" width="120" height="9" rx="2"/>
<rect class="v-code" x="280" y="104" width="260" height="9" rx="2"/>
<rect class="v-code" x="280" y="124" width="200" height="9" rx="2"/>
<rect class="v-code" x="280" y="144" width="300" height="9" rx="2"/>
<rect class="v-code2" x="280" y="174" width="90" height="9" rx="2"/>
<rect class="v-code" x="280" y="194" width="240" height="9" rx="2"/>
<g data-s="5">
<rect class="v-bar" x="256" y="260" width="463.5" height="26"/>
<rect class="v-code" x="270" y="269" width="60" height="8" rx="2"/>
<rect x="266" y="283" width="68" height="2" style="fill:#005fb8"/>
<rect class="t-bg" x="256" y="286" width="463.5" height="110"/>
<rect class="v-row" x="264" y="293" width="216" height="19" style="fill:none" data-hl="5"/>
<text class="t" x="270" y="306">PS C:\gh-projects\my-project&gt;</text>
<rect class="t-caret" x="468" y="295" width="7" height="14"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="=2">
<rect class="m-box" x="50" y="30" width="190" height="100" rx="4"/>
<rect class="v-code" x="62" y="42" width="90" height="7" rx="2"/>
<rect class="v-code" x="62" y="64" width="110" height="7" rx="2"/>
<rect class="m-sel" x="51" y="78" width="188" height="22"/>
<text class="m-t" x="62" y="93">Open Folder</text>
<line class="m-sep" x1="56" y1="106" x2="234" y2="106"/>
<rect class="v-code" x="62" y="114" width="80" height="7" rx="2"/>
<circle class="v-click" cx="120" cy="89" r="12"/>
</g>
<g data-s="=4">
<rect class="m-box" x="292" y="30" width="190" height="78" rx="4"/>
<rect class="m-sel" x="293" y="34" width="188" height="22"/>
<text class="m-t" x="304" y="49">New Terminal</text>
<rect class="v-code" x="304" y="66" width="90" height="7" rx="2"/>
<line class="m-sep" x1="298" y1="80" x2="476" y2="80"/>
<rect class="v-code" x="304" y="90" width="110" height="7" rx="2"/>
<circle class="v-click" cx="360" cy="45" r="12"/>
</g>
<g data-at="1:20,-130 2:-360,-241 3:-330,-200 4:-120,-285">
<path class="v-cursor" transform="translate(480,330)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>VS Code 剛開，還沒開資料夾。</li>
<li>點 <b>File &gt; Open Folder</b>，選專案資料夾。</li>
<li>資料夾裡的檔案列在左側的 <b>Explorer</b>。</li>
<li>點 <b>Terminal &gt; New Terminal</b>。</li>
<li>編輯區下方出現終端機面板，提示字元開頭是 <code>PS</code>。</li>
</ol>
</div>
</figure>

## 說明

| 要做的事 | 點哪裡 | 會看到什麼 |
|---|---|---|
| 裝 VS Code（寫程式用的編輯器） | 到 <https://code.visualstudio.com/download> 下載 Windows 的 **User Installer**（裝給自己的帳號，不需要系統管理員權限），執行下載的 `VSCodeUserSetup-{version}.exe`；安裝精靈 **Select Additional Tasks** 那一步的 **Add to PATH** 要勾選 | 裝完後，開始選單找得到 VS Code（未驗證） |
| 開專案資料夾 | 在 VS Code 點 **File > Open Folder**，選專案資料夾（例如 `C:\gh-projects\my-project`），不要選單一檔案 | 資料夾裡的檔案列在左側的 **Explorer** |
| 打開終端機（在 VS Code 裡） | 點 **Terminal > New Terminal**（快捷鍵 <code>Ctrl+Shift+&#96;</code>）；**View > Terminal**（<code>Ctrl+&#96;</code>）是開關終端機面板 | 編輯區下方出現終端機面板，位置已經在你開的資料夾；提示字元（等你打指令的那串字）開頭是 `PS`，代表 PowerShell |
| 打開終端機（從 Windows 開始選單） | 開始選單打 `Windows PowerShell`，選它再按「開啟」[W17]（中文按鈕名未驗證） | 一個獨立的 PowerShell 視窗，提示字元開頭也是 `PS` |
| 註冊 GitHub 帳號（GitHub 是放專案的網站） | 瀏覽器開 <https://github.com/signup>，照畫面提示建立個人帳號；從 github.com 首頁按 **Sign up** 也會到這一頁（未驗證） | 過程中會要你驗證 email；完成後你有一個 username（帳號名稱）與個人頁面 |

裝 VS Code 和註冊帳號只做一次；開資料夾、開終端機每次開工都做。終端機有三種，分辨方法見[三種終端機](win-terminal.md)。Git 要另外裝，見[Git 安裝與初次設定](../git/git-setup.md)。

## 常見狀況

- [開錯資料夾（not a git repository）](vsc-open-folder.md)
- [資料夾信任提示（Workspace Trust）](vsc-trust.md)
- [找不到指令（git、python、pip、claude、uv）](win-not-found.md)

## 來源

- [V30] VS Code：Installing VS Code on Windows — <https://code.visualstudio.com/docs/setup/windows>（官方）
- [V31] VS Code：Terminal Basics — <https://code.visualstudio.com/docs/terminal/basics>（官方）
- [V32] VS Code：What is a VS Code workspace? — <https://code.visualstudio.com/docs/editing/workspaces/workspaces>（官方）
- [V33] VS Code：User interface — <https://code.visualstudio.com/docs/getstarted/userinterface>（官方）
- [V34] VS Code：Download — <https://code.visualstudio.com/download>（官方）
- [V6] VS Code：Terminal Profiles — <https://code.visualstudio.com/docs/terminal/profiles>（官方）
- [G90] GitHub Docs：Creating an account on GitHub — <https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github>（官方）
- [W17] Microsoft Learn：Starting Windows PowerShell — <https://learn.microsoft.com/en-us/powershell/scripting/windows-powershell/starting-windows-powershell>（官方）
