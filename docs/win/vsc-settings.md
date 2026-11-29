---
slug: vsc-settings
type: concept
title: 使用者設定與工作區設定（.vscode/settings.json）
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V7]
priority: P2
related: [vsc-trust, vsc-extensions, win-encoding, gh-autocomplete]
---

# 使用者設定與工作區設定（.vscode/settings.json）

**使用者設定套用到你所有專案；工作區設定跟著專案走，兩邊衝突時工作區優先。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="使用者設定套用到每個專案；專案 B 有自己的工作區設定，衝突時工作區優先">
<rect class="zone" x="16" y="40" width="220" height="220" rx="6" data-hl="1"/>
<text x="126" y="30" text-anchor="middle">使用者設定</text>
<use class="local" xlink:href="#i-gear" x="98" y="56" width="56" height="56"/>
<text class="sub" x="126" y="134" text-anchor="middle">%APPDATA%\Code\User</text>
<text class="local" x="126" y="166" text-anchor="middle">主題：亮色</text>
<text class="sub" x="126" y="240" text-anchor="middle" data-s="4">不進 Git</text>
<path class="arrow local flow" d="M236 150 H 274" marker-end="url(#a-arrow-local)"/>
<rect class="zone" x="280" y="40" width="424" height="220" rx="6"/>
<text x="492" y="30" text-anchor="middle">專案</text>
<use class="local" xlink:href="#i-folder" x="316" y="60" width="48" height="48"/>
<text class="sub" x="340" y="126" text-anchor="middle">專案 A</text>
<text class="local" x="340" y="156" text-anchor="middle">亮色</text>
<use class="local" xlink:href="#i-folder" x="468" y="60" width="48" height="48"/>
<text class="sub" x="492" y="126" text-anchor="middle">專案 B</text>
<text class="local" x="492" y="156" text-anchor="middle" data-s="1-2">亮色</text>
<text class="ok" x="492" y="156" text-anchor="middle" data-s="3">深色</text>
<g data-s="2">
<rect class="thin" x="412" y="50" width="160" height="204" rx="6" data-hl="2-3"/>
<use xlink:href="#i-gear" x="474" y="168" width="36" height="36"/>
<text class="sub" x="492" y="224" text-anchor="middle">.vscode\settings.json</text>
</g>
<text class="sub ok" x="492" y="246" text-anchor="middle" data-s="4">共用的可進 Git</text>
<use class="local" xlink:href="#i-folder" x="620" y="60" width="48" height="48"/>
<text class="sub" x="644" y="126" text-anchor="middle">專案 C</text>
<text class="local" x="644" y="156" text-anchor="middle">亮色</text>
</svg>
<ol class="anim-steps">
<li>使用者設定（User）套用到你開的每一個專案。</li>
<li>工作區設定存在專案的 <code>.vscode\settings.json</code>。</li>
<li>兩邊衝突時工作區優先：專案 B 用深色。</li>
<li>使用者設定不進 Git；工作區設定大家共用的可以進。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 設定頁：切換 User 與 Workspace 分頁，搜尋 workbench.colorTheme">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-gear" x="11" y="360" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="179.5" height="366"/>
<rect class="v-code" x="60" y="44" width="70" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="60" y="60" width="17" height="17"/>
<text x="82" y="73">.vscode</text>
<rect class="v-row" x="50" y="80" width="172" height="22" data-hl="5"/>
<use class="v-icon" xlink:href="#i-file" x="72" y="82" width="17" height="17"/>
<text x="94" y="95">settings.json</text>
<use class="v-icon" xlink:href="#i-file" x="60" y="108" width="17" height="17"/>
<rect class="v-code" x="82" y="113" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="60" y="130" width="17" height="17"/>
<rect class="v-code" x="82" y="135" width="60" height="8" rx="2"/>
<rect class="v-bar" x="226" y="30" width="493.5" height="30"/>
<rect x="226" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-gear" x="234" y="37" width="16" height="16"/>
<text x="256" y="50">Settings</text>
<rect class="v-input" x="246" y="74" width="454" height="26" rx="2"/>
<rect class="v-code" x="256" y="83" width="160" height="8" rx="2" data-s="1-3"/>
<text x="256" y="92" style="fill:#1f1f1f" data-s="4">workbench.colorTheme</text>
<line class="v-caret" x1="398" y1="80" x2="398" y2="95" data-s="=4"/>
<rect class="v-row" x="244" y="114" width="44" height="22" rx="3" data-hl="2"/>
<text x="252" y="129">User</text>
<rect class="v-row" x="290" y="114" width="74" height="22" rx="3" data-hl="3"/>
<text x="296" y="129">Workspace</text>
<rect x="246" y="136" width="40" height="2" style="fill:#005fb8" data-s="1-2"/>
<rect x="292" y="136" width="70" height="2" style="fill:#005fb8" data-s="3"/>
<line x1="246" y1="142" x2="700" y2="142" style="stroke:#e5e5e5"/>
<g data-s="1-3">
<rect class="v-code2" x="250" y="164" width="140" height="10" rx="2"/>
<rect class="v-code" x="250" y="184" width="320" height="8" rx="2"/>
<rect class="v-input" x="250" y="198" width="200" height="22" rx="2"/>
<rect class="v-code2" x="250" y="244" width="120" height="10" rx="2"/>
<rect class="v-code" x="250" y="264" width="280" height="8" rx="2"/>
<rect class="v-input" x="250" y="278" width="200" height="22" rx="2"/>
</g>
<g data-s="4">
<rect class="v-code2" x="250" y="164" width="160" height="10" rx="2"/>
<rect class="v-code" x="250" y="184" width="300" height="8" rx="2"/>
<rect class="v-input" x="250" y="200" width="220" height="24" rx="2" data-hl="4"/>
<rect class="v-code" x="260" y="208" width="100" height="8" rx="2"/>
<text class="v-dim" x="456" y="216">⌄</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="=3"><circle class="v-click" cx="326" cy="125" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="360" cy="212" r="12"/></g>
<g data-at="1:350,208 2:120,42 3:176,33 4:210,120">
<path class="v-cursor" transform="translate(150,92)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>按 <code>Ctrl+,</code> 開設定頁（<b>Settings</b>）。</li>
<li>頂端 <b>User</b> 分頁：改的設定套用到所有專案。</li>
<li>點 <b>Workspace</b> 分頁：改的設定只管這個專案。</li>
<li>搜尋欄打 <code>workbench.colorTheme</code>，選主題。</li>
<li>工作區設定存在專案的 <code>.vscode\settings.json</code>。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Settings 頁｜User 分頁｜框 User 與 Workspace 切換處</div>

## 說明

| | 使用者設定（User） | 工作區設定（Workspace） |
|---|---|---|
| 套用到 | 你開的每一個專案 | 只有這個專案 |
| 存在哪 | `%APPDATA%\Code\User\settings.json` | 專案裡的 `.vscode\settings.json` |
| 進 Git 嗎 | 不進 | 大家共用的設定可以進；寫死 `C:\Users\你的名字\...` 的不要進 |
| 直接開 JSON 檔（按 `Ctrl+Shift+P` 開 Command Palette，即打指令名稱的輸入列） | `Preferences: Open User Settings (JSON)` | `Preferences: Open Workspace Settings (JSON)` |

點 **File > Preferences > Settings**（`Ctrl+,`）開設定頁，頂端切換 User 與 Workspace 分頁。換亮色或深色主題：在設定頁搜尋欄打 `workbench.colorTheme` 選主題；本手冊截圖是亮色，內容和深色相同。

## 常見狀況

- [VS Code 或 Claude Code 問「信任這個資料夾嗎」](vsc-trust.md)：不信任時，部分工作區設定不會套用。
- [中文變亂碼或檔案讀不了](win-encoding.md)：`files.autoGuessEncoding` 在這裡開。
- [VS Code 裡沒有 Rhino 的自動完成](../gh/gh-autocomplete.md)：路徑寫在使用者設定，不進 Git。

## 來源

- [V7] VS Code：Settings — <https://code.visualstudio.com/docs/configure/settings>（官方）
