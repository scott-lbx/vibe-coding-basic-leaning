---
slug: vsc-trust
type: problem
title: VS Code 或 Claude Code 問「信任這個資料夾嗎」
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V5, A6, A7]
priority: P1
related: [vsc-open-folder, vsc-settings, ai-permissions]
---

# VS Code 或 Claude Code 問「信任這個資料夾嗎」

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="資料夾裡的設定檔可能自動執行程式，第一次開會先問；信任才生效，不信任進 Restricted Mode">
<rect class="zone" x="16" y="40" width="210" height="210" rx="6" data-hl="1"/>
<text x="121" y="30" text-anchor="middle">資料夾</text>
<use class="local" xlink:href="#i-folder" x="93" y="56" width="56" height="56"/>
<text class="mono" x="121" y="146" text-anchor="middle">.vscode/</text>
<text class="mono" x="121" y="172" text-anchor="middle">.claude/settings.json</text>
<text class="sub" x="121" y="200" text-anchor="middle">可能自動執行程式</text>
<g data-s="5">
<use class="ok" xlink:href="#i-search" x="162" y="60" width="40" height="40"/>
<text class="sub ok" x="121" y="232" text-anchor="middle">先逐行看過</text>
</g>
<rect class="zone" x="250" y="40" width="170" height="210" rx="6" data-hl="2"/>
<text x="335" y="30" text-anchor="middle">第一次開</text>
<g data-s="2">
<use class="local" xlink:href="#i-user" x="307" y="60" width="56" height="56"/>
<text class="big" x="335" y="160" text-anchor="middle">信任嗎？</text>
<text class="sub" x="335" y="190" text-anchor="middle">VS Code、Claude Code</text>
</g>
<rect class="box ok" x="444" y="40" width="260" height="95" rx="6" data-hl="4"/>
<text class="ok" x="460" y="64">信任</text>
<rect class="box bad" x="444" y="155" width="260" height="95" rx="6" data-hl="3"/>
<text class="bad" x="460" y="180">不信任</text>
<path class="arrow ok" d="M392 100 L 438 82" marker-end="url(#a-arrow-ok)" data-s="4"/>
<path class="arrow bad" d="M392 170 L 438 192" marker-end="url(#a-arrow-bad)" data-s="3"/>
<g data-s="3">
<use class="bad" xlink:href="#i-lock" x="644" y="166" width="44" height="44"/>
<text class="mono bad" x="460" y="210">Restricted Mode</text>
<text class="sub" x="460" y="234">終端機與部分設定被擋</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="644" y="52" width="44" height="44"/>
<text class="sub" x="460" y="92">設定與 hooks 生效</text>
<text class="sub" x="460" y="116">自己建立的專案</text>
</g>
</svg>
<ol class="anim-steps">
<li>資料夾裡的設定檔可能自動執行程式，或替 AI 放行權限。</li>
<li>所以第一次開，VS Code 和 Claude Code 會先問你。</li>
<li>不信任：VS Code 進 <b>Restricted Mode</b>，終端機等被擋。</li>
<li>自己建立的專案就信任：設定與 hooks 才會生效。</li>
<li>別人的 repo：先不信任，逐行看過設定檔再信任。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code Workspace Trust 對話框，按不信任後進 Restricted Mode，再從橫幅的 Manage 改成信任">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="360" y="20" text-anchor="middle">my-project</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="179.5" height="366"/>
<rect class="v-code" x="60" y="44" width="70" height="7" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="60" y="64" width="17" height="17"/>
<text x="82" y="77">.vscode</text>
<use class="v-icon" xlink:href="#i-folder" x="60" y="86" width="17" height="17"/>
<text x="82" y="99">.claude</text>
<use class="v-icon" xlink:href="#i-file" x="60" y="108" width="17" height="17"/>
<rect class="v-code" x="82" y="113" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="60" y="130" width="17" height="17"/>
<rect class="v-code" x="82" y="135" width="60" height="8" rx="2"/>
<rect class="v-bar" x="226" y="30" width="493.5" height="30"/>
<rect x="226" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="234" y="37" width="16" height="16"/>
<rect class="v-code" x="256" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="250" y="110" width="120" height="9" rx="2"/>
<rect class="v-code" x="250" y="130" width="260" height="9" rx="2"/>
<rect class="v-code" x="270" y="150" width="200" height="9" rx="2"/>
<rect class="v-code" x="270" y="170" width="300" height="9" rx="2"/>
<rect class="v-code2" x="250" y="200" width="90" height="9" rx="2"/>
<rect class="v-code" x="270" y="220" width="240" height="9" rx="2"/>
<g data-s="3-4">
<rect x="226" y="60" width="493.5" height="28" style="fill:#eef0f3;stroke:#d0d7de"/>
<text x="238" y="78" style="font-weight:700">Restricted Mode</text>
<rect class="v-code" x="350" y="70" width="200" height="8" rx="2"/>
<rect class="v-row" x="602" y="64" width="60" height="20" rx="3" style="fill:none" data-hl="4"/>
<text class="g-link" x="612" y="78">Manage</text>
</g>
<g data-s="5">
<rect x="226" y="60" width="493.5" height="336" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-lock" x="250" y="100" width="40" height="40"/>
<rect class="v-code2" x="304" y="112" width="200" height="12" rx="2"/>
<rect class="v-code" x="304" y="136" width="320" height="8" rx="2"/>
<rect class="v-code" x="304" y="152" width="260" height="8" rx="2"/>
<rect class="v-btn" x="310" y="180" width="120" height="28" rx="2"/>
<rect x="340" y="190" width="60" height="8" rx="2" style="fill:#7aa6d4"/>
<rect class="v-code" x="304" y="230" width="300" height="8" rx="2"/>
<rect class="v-code" x="304" y="246" width="240" height="8" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="1-2">
<rect class="m-box" x="160" y="90" width="400" height="230" rx="6"/>
<use class="v-icon" xlink:href="#i-lock" x="176" y="104" width="36" height="36"/>
<rect class="v-code2" x="222" y="114" width="300" height="10" rx="2"/>
<rect class="v-code" x="222" y="140" width="310" height="8" rx="2"/>
<rect class="v-code" x="222" y="156" width="270" height="8" rx="2"/>
<rect class="v-code" x="222" y="172" width="290" height="8" rx="2"/>
<rect class="v-code" x="222" y="188" width="200" height="8" rx="2"/>
<rect class="v-btn" x="176" y="234" width="368" height="30" rx="2" data-hl="1"/>
<text class="v-btn-t" x="360" y="254" text-anchor="middle">Yes, I trust the authors</text>
<rect class="g-btn2" x="176" y="272" width="368" height="30" rx="2" data-hl="2"/>
<text x="360" y="292" text-anchor="middle">No, I don't trust the authors</text>
</g>
<g data-s="=2"><circle class="v-click" cx="360" cy="285" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="630" cy="74" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="370" cy="194" r="14"/></g>
<g data-at="1:90,56 2:-10,91 3:-40,-110 4:260,-120">
<path class="v-cursor" transform="translate(370,194)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>對話框：自己的專案按 <b>Yes, I trust the authors</b>。</li>
<li>別人的資料夾先按 <b>No, I don't trust the authors</b>。</li>
<li>進 <b>Restricted Mode</b>：頂端出現橫幅，終端機被擋。</li>
<li>看過 <code>.vscode/</code> 的設定後，點橫幅的 <b>Manage</b>。</li>
<li>在信任設定頁改成信任，橫幅消失。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code Workspace Trust 對話框｜第一次開｜框兩個按鈕</div>

<div class="shot-todo"><b>②</b>Claude Code 信任提示｜預設選 No｜框路徑</div>

- VS Code 第一次開某個資料夾時，跳出 Workspace Trust 對話框，按鈕是 **Yes, I trust the authors** 與 **No, I don't trust the authors**。
- Claude Code 第一次在某個資料夾啟動時，問你信不信任這個資料夾，選項有 **Yes, I trust this folder**，預設停在 **No, exit**（未驗證）。

## 原因

資料夾裡的設定檔可能自動執行程式或替 AI 放行權限，所以第一次開會先問你。VS Code 選不信任會進 Restricted Mode（限制模式），終端機與部分工作區設定被擋；Claude Code 要信任後，專案 `.claude/settings.json` 裡的放行規則與 hooks（自動觸發的指令）才會生效。

## 解法

1. 自己建立的專案：VS Code 按 **Yes, I trust the authors**，Claude Code 選 **Yes, I trust this folder**。
2. 別人的 repo 或網路下載的資料夾：先選不信任，打開 `.vscode/` 與 `.claude/settings.json` 逐行看過，看不懂的先找人看過或刪掉，再信任。
3. VS Code 按錯成不信任：點頂端 Restricted Mode 橫幅的 **Manage**（或 **Manage Workspace Trust**），改成信任。
4. Claude Code 每次都問：多半是在使用者家目錄（`C:\Users\你的名字`）啟動，那裡按信任不會記住 [A6]；先 `cd` 到專案資料夾再打 `claude`，問一次就會記住。

```powershell
cd C:\gh-projects\my-project
claude
```

不要把家目錄設成信任，那等於信任底下所有資料夾。

## 預防

專案都放在固定的專案資料夾，從那裡用 **File > Open Folder** 開、從那裡啟動 Claude Code。

## 來源

- [V5] VS Code：Workspace Trust — <https://code.visualstudio.com/docs/editor/workspace-trust>（官方）
- [A6] Claude Code：Security — <https://code.claude.com/docs/en/security>（官方）
- [A7] Claude Code：Permissions — <https://code.claude.com/docs/en/permissions>（官方）
