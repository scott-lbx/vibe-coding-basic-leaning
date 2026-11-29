---
slug: git-what
type: concept
title: Git、GitHub、VS Code 差在哪（repo 與 .git）
area: git
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L1]
priority: P1
related: [git-commit, git-setup, git-publish, vsc-open-folder]
---

# Git、GitHub、VS Code 差在哪（repo 與 .git）

**Git 是電腦上的存檔程式，GitHub 是放 repo 的網站，VS Code 是按鈕版 Git；三者管的是同一個 `.git`。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Git、VS Code、AI 工具都管同一個 .git；push 之後 GitHub 才有歷史">
<rect class="zone" x="16" y="40" width="470" height="230" rx="6"/>
<text x="251" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="510" y="40" width="194" height="230" rx="6" data-hl="5"/>
<text x="607" y="30" text-anchor="middle">GitHub（網路上）</text>
<g class="local">
<use xlink:href="#i-folder" x="296" y="62" width="100" height="100"/>
<text x="346" y="174" text-anchor="middle">repo</text>
<rect class="box local" x="314" y="196" width="64" height="30" rx="4" data-hl="1"/>
<text class="mono local" x="346" y="216" text-anchor="middle">.git</text>
<text class="sub" x="346" y="250" text-anchor="middle">全部歷史</text>
</g>
<g class="local" data-s="2">
<use xlink:href="#i-terminal" x="34" y="52" width="48" height="48" data-hl="2"/>
<text x="90" y="74">Git</text>
<text class="sub" x="90" y="92">存檔程式</text>
<path class="arrow local" d="M165 76 C 240 76, 262 200, 308 206" marker-end="url(#a-arrow-local)"/>
</g>
<g class="local" data-s="3">
<use xlink:href="#i-editor" x="34" y="124" width="48" height="48" data-hl="3"/>
<text x="90" y="146">VS Code</text>
<text class="sub" x="90" y="164">按鈕版 Git</text>
<path class="arrow local" d="M165 148 C 240 148, 262 210, 308 211"  marker-end="url(#a-arrow-local)"/>
</g>
<g class="local" data-s="4">
<use xlink:href="#i-robot" x="34" y="196" width="48" height="48" data-hl="4"/>
<text x="90" y="218">AI 工具</text>
<text class="sub" x="90" y="236">替你下指令</text>
<path class="arrow local" d="M165 220 C 220 220, 262 218, 308 216" marker-end="url(#a-arrow-local)"/>
</g>
<text class="sub ok" x="346" y="58" text-anchor="middle" data-s="4">同一個 .git，可以混用</text>
<g class="remote">
<use xlink:href="#i-cloud" x="567" y="80" width="80" height="80" data-hl="5"/>
<text class="sub" x="607" y="185" text-anchor="middle">放 repo 的網站</text>
</g>
<text class="sub" x="607" y="215" text-anchor="middle" data-s="1-4">歷史還不在這裡</text>
<g data-s="5">
<path class="arrow remote flow" d="M382 211 C 470 211, 500 130, 574 126" marker-end="url(#a-arrow-remote)"/>
<text class="remote" x="452" y="240" text-anchor="middle">push</text>
<text class="sub ok" x="607" y="215" text-anchor="middle">收到你的歷史</text>
</g>
</svg>
<ol class="anim-steps">
<li>被 Git 管理的專案資料夾叫 repo，全部歷史存在隱藏的 <code>.git</code>。</li>
<li><b>Git</b> 是你電腦上的存檔程式，替專案存每一版。</li>
<li>VS Code 的 <b>Source Control</b> 是按鈕版 Git，管的是同一個 <code>.git</code>。</li>
<li>AI 工具也替你下 Git 指令；三者可以混用，它做了什麼要自己看。</li>
<li><b>GitHub</b> 是放 repo 的網站；push 之前，歷史只在你的電腦裡。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code 與 GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="左邊 VS Code 的 Source Control 與終端機，右邊 GitHub 的 repo 頁，三處是同一個 repo">
<rect class="v-frame" x="0.5" y="0.5" width="430" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="430" height="30"/>
<text class="v-dim" x="215" y="20" text-anchor="middle" data-hl="1">my-project</text>
<rect x="180" y="6" width="70" height="20" rx="3" style="fill:none;stroke:none" stroke-width="2" data-hl="5"/>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="138" width="36" height="38" rx="4" data-hl="2"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8" data-at="1:0,-98"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="153.5" height="366"/>
<g data-s="=1">
<rect class="v-code" x="58" y="44" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="58" y="62" width="16" height="16"/><rect class="v-code" x="80" y="67" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="58" y="84" width="16" height="16"/><rect class="v-code" x="80" y="89" width="90" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="58" y="106" width="16" height="16"/><rect class="v-code" x="80" y="111" width="60" height="8" rx="2"/>
</g>
<g data-s="2">
<text class="v-head" x="58" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="56" y="62" width="136" height="26" rx="2"/>
<rect class="v-code" x="64" y="72" width="70" height="7" rx="2"/>
<rect class="v-btn" x="56" y="96" width="136" height="26" rx="2"/>
<rect x="96" y="106" width="56" height="7" rx="2" style="fill:#ffffff;opacity:.7"/>
<use class="v-icon" xlink:href="#i-file" x="58" y="140" width="16" height="16"/><rect class="v-code" x="80" y="145" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="58" y="162" width="16" height="16"/><rect class="v-code" x="80" y="167" width="64" height="8" rx="2"/>
</g>
<rect class="v-bar" x="200" y="30" width="230.5" height="30"/>
<rect x="200" y="30" width="110" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="208" y="37" width="16" height="16"/>
<rect class="v-code" x="230" y="41" width="60" height="8" rx="2"/>
<rect class="v-code2" x="216" y="80" width="110" height="8" rx="2"/>
<rect class="v-code" x="216" y="100" width="180" height="8" rx="2"/>
<rect class="v-code" x="216" y="120" width="150" height="8" rx="2"/>
<rect class="v-code" x="216" y="140" width="190" height="8" rx="2"/>
<rect class="v-code2" x="216" y="170" width="80" height="8" rx="2"/>
<rect class="v-bar" x="200" y="210" width="230.5" height="22"/>
<rect class="v-code" x="210" y="217" width="60" height="7" rx="2"/>
<rect class="t-bg" x="200.5" y="232" width="230" height="164"/>
<text class="t-warn" x="210" y="252">~/my-project</text>
<rect x="206" y="240" width="96" height="16" rx="3" style="fill:none;stroke:none" stroke-width="2" data-hl="5"/>
<text class="t-prompt" x="210" y="270">$</text>
<text class="t" x="222" y="270" data-s="3">git status</text>
<rect class="t-caret" x="300" y="260" width="7" height="13" data-s="=3"/>
<g data-s="3" style="fill:#3a3a3a">
<rect x="210" y="282" width="150" height="8" rx="2"/>
<rect x="210" y="298" width="120" height="8" rx="2"/>
<rect x="210" y="314" width="170" height="8" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="430" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<rect class="v-frame" x="440.5" y="0.5" width="279" height="419" rx="6"/>
<rect class="v-bar" x="440.5" y="0.5" width="279" height="30"/>
<rect class="v-input" x="452" y="6" width="256" height="19" rx="9" data-hl="4"/>
<text class="v-dim" x="464" y="20">github.com/…/my-project</text>
<g data-s="4">
<rect class="g-head" x="441" y="31" width="278" height="56"/>
<use class="v-icon" xlink:href="#i-folder" x="452" y="46" width="20" height="20"/>
<text class="g-link" x="478" y="61" style="font-size:14px;font-weight:600">my-project</text>
<rect x="474" y="45" width="88" height="22" rx="3" style="fill:none;stroke:none" stroke-width="2" data-hl="5"/>
<rect class="g-box" x="452" y="100" width="256" height="170" rx="6"/>
<rect class="g-head" x="452" y="100" width="256" height="30" rx="6"/>
<use class="v-icon" xlink:href="#i-user" x="460" y="106" width="18" height="18"/>
<rect x="484" y="111" width="120" height="8" rx="2" style="fill:#d0d7de"/>
<use class="v-icon" xlink:href="#i-folder" x="462" y="142" width="16" height="16"/><rect x="484" y="147" width="70" height="8" rx="2" style="fill:#d0d7de"/><rect x="620" y="147" width="70" height="8" rx="2" style="fill:#e6e9ed"/>
<use class="v-icon" xlink:href="#i-file" x="462" y="176" width="16" height="16"/><rect x="484" y="181" width="90" height="8" rx="2" style="fill:#d0d7de"/><rect x="620" y="181" width="70" height="8" rx="2" style="fill:#e6e9ed"/>
<use class="v-icon" xlink:href="#i-file" x="462" y="210" width="16" height="16"/><rect x="484" y="215" width="60" height="8" rx="2" style="fill:#d0d7de"/><rect x="620" y="215" width="70" height="8" rx="2" style="fill:#e6e9ed"/>
<use class="v-icon" xlink:href="#i-file" x="462" y="242" width="16" height="16"/><rect x="484" y="247" width="80" height="8" rx="2" style="fill:#d0d7de"/><rect x="620" y="247" width="70" height="8" rx="2" style="fill:#e6e9ed"/>
<rect class="g-box" x="452" y="284" width="256" height="110" rx="6"/>
<rect x="466" y="300" width="100" height="10" rx="2" style="fill:#d0d7de"/>
<rect x="466" y="324" width="220" height="8" rx="2" style="fill:#e6e9ed"/>
<rect x="466" y="342" width="190" height="8" rx="2" style="fill:#e6e9ed"/>
<rect x="466" y="360" width="200" height="8" rx="2" style="fill:#e6e9ed"/>
</g>
<g data-s="=2"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="300" cy="300" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="600" cy="16" r="12"/></g>
<g data-at="1:-290,-44 2:-517,91 3:-240,234 4:60,-50">
<path class="v-cursor" transform="translate(540,66)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>VS Code 打開專案資料夾，標題列是 repo 的名稱 my-project。</li>
<li>點左邊的 <b>Source Control</b> 圖示：編輯器內建的按鈕版 Git。</li>
<li>在下方終端機打 <code>git status</code>：底下是同一個 Git、同一個 <code>.git</code>。</li>
<li>瀏覽器打開 <b>GitHub</b> 上的 repo 頁：push 之後這裡才看得到歷史。</li>
<li>三處框起來的是同一個 repo 名稱，可以混用。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>三格並排：終端機 git status、VS Code Source Control、github.com repo 頁｜同一個 repo｜框三處的同一個 repo 名稱</div>

## 說明

| 名字 | 是什麼 | 在哪裡 |
|---|---|---|
| Git | 版本控制程式（替專案存每一版） | 你的電腦 |
| repo | 被 Git 管理的專案資料夾 | 資料夾裡隱藏的 `.git` 存著全部歷史 |
| GitHub | 放 repo 的網站，加上協作功能 | 網路上 |
| VS Code 的 Source Control | 編輯器內建的按鈕版 Git | 你的電腦 |
| AI 工具（Claude Code 等） | 替你下 Git 指令 | 你的電腦；它做了什麼要自己看 |

終端機、VS Code、AI 工具底下都是同一個 Git、同一個 `.git`，可以混用。push（送上 GitHub）之前，歷史只在你的電腦裡。

## 常見狀況

- [開錯資料夾：not a git repository、AI 找不到檔](../win/vsc-open-folder.md)
- [裝好 Git 先設：版本、編輯器、身分（noreply）](git-setup.md)
- [commit 了 GitHub 看不到：Publish 與 Sync Changes](git-publish.md)
- [commit 與歷史（Source Control Graph）](git-commit.md)

## 來源

- [L1] Git 章草稿（Git 2.46.2，Git Bash）— 本機草稿
