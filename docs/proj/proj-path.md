---
slug: proj-path
type: problem
title: 專案放雲端、中文或太深的路徑就出怪事
area: proj
rhino: [9]
errors:
  - "bad object refs/desktop.ini（未驗證）"
  - "Filename too long（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G1, G24, W14, RH14, L1, L3]
priority: P1
related: [proj-layout, gh-init-failed, win-zh-username]
---

# 專案放雲端、中文或太深的路徑就出怪事

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="雲端同步資料夾一個檔一個檔同步 .git 和 .venv，塞進 desktop.ini 讓 Git 出錯；搬到 C:\gh-projects 後靠 push 備份">
<rect class="zone" x="16" y="50" width="330" height="200" rx="6" data-hl="1"/>
<text x="16" y="40">雲端同步資料夾</text>
<use class="local" xlink:href="#i-folder" x="32" y="90" width="64" height="64"/>
<text class="mono" x="64" y="176" text-anchor="middle">my-project</text>
<path class="thin" d="M96 122 H 112 M112 92 V 172 M112 92 H 128 M112 172 H 128"/>
<use class="mute" xlink:href="#i-folder" x="130" y="70" width="44" height="44" data-hl="3"/>
<text class="mono" x="152" y="130" text-anchor="middle">.git</text>
<use class="mute" xlink:href="#i-folder" x="130" y="150" width="44" height="44" data-hl="2"/>
<text class="mono" x="152" y="210" text-anchor="middle">.venv</text>
<text class="sub" x="152" y="230" text-anchor="middle" data-s="2">上萬個小檔</text>
<use class="remote" xlink:href="#i-cloud" x="250" y="100" width="72" height="72"/>
<text class="sub remote" x="286" y="190" text-anchor="middle">一個檔一個檔同步</text>
<g data-s="2">
<path class="arrow remote flow" d="M178 92 C 220 92, 230 118, 248 126" marker-end="url(#a-arrow-remote)"/>
<path class="arrow remote flow" d="M178 172 C 220 172, 230 150, 248 146" marker-end="url(#a-arrow-remote)"/>
</g>
<g data-s="3">
<use class="bad" xlink:href="#i-file" x="196" y="58" width="24" height="24"/>
<text class="sub bad" x="224" y="76">desktop.ini</text>
<text class="mono bad" x="181" y="278" text-anchor="middle">bad object refs/desktop.ini</text>
</g>
<g data-s="4">
<path class="arrow ok" d="M346 150 H 396" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="372" y="140" text-anchor="middle">搬出來</text>
<rect class="zone" x="400" y="50" width="304" height="200" rx="6"/>
<text class="mono" x="552" y="40" text-anchor="middle">C:\gh-projects\my-project\</text>
<use class="ok" xlink:href="#i-folder" x="430" y="90" width="64" height="64"/>
<text class="mono ok" x="462" y="176" text-anchor="middle">my-project</text>
<path class="arrow ok flow" d="M500 122 H 594" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="546" y="112" text-anchor="middle">push 備份</text>
<use class="remote" xlink:href="#i-cloud" x="600" y="86" width="72" height="72"/>
<text class="sub" x="636" y="176" text-anchor="middle">GitHub</text>
<text class="sub" x="552" y="230" text-anchor="middle">英文名稱、不在同步資料夾</text>
</g>
</svg>
<ol class="anim-steps">
<li>專案放在 Google 雲端硬碟或 OneDrive 裡，裡面有 <code>.git</code> 和 <code>.venv</code>。</li>
<li>同步一個檔一個檔傳；<code>.venv</code> 一建就上萬個小檔，同步轉不停。</li>
<li>同步可能把 <code>desktop.ini</code> 塞進 <code>.git</code>，Git 指令失敗。</li>
<li>搬到 <code>C:\gh-projects\my-project\</code>，備份靠 push 到 GitHub。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：OneDrive 裡的專案 Git 出現 bad object 錯誤，改到 C:\gh-projects 重新 clone，必要時設定 core.longpaths">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<text class="t" x="20" y="25">PowerShell</text>
<text class="t-dim" x="160" y="25">✕</text>
<text class="t-dim" x="196" y="25">+</text>
<text class="t-dim" x="640" y="22">—</text><text class="t-dim" x="666" y="22">☐</text><text class="t-dim" x="692" y="22">✕</text>
<text class="t-prompt" x="16" y="70">PS …\OneDrive\my-project&gt;</text>
<text class="t" x="188" y="70">git</text>
<rect x="214" y="61" width="90" height="10" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="80" width="230" height="22" rx="3" style="fill:none;stroke:none;stroke-width:2" data-hl="2"/>
<text class="t-err" x="16" y="96" data-s="2">…bad object refs/desktop.ini</text>
<g data-s="3">
<text class="t-prompt" x="16" y="130">PS C:\gh-projects&gt;</text>
<text class="t" x="142" y="130">git clone</text>
<rect x="208" y="121" width="180" height="10" rx="2" style="fill:#3a3a3a"/>
<rect x="16" y="142" width="260" height="8" rx="2" style="fill:#2e2e2e"/>
<rect x="16" y="158" width="220" height="8" rx="2" style="fill:#2e2e2e"/>
</g>
<rect x="10" y="176" width="440" height="24" rx="3" style="fill:none;stroke:none;stroke-width:2" data-hl="4"/>
<g data-s="4">
<text class="t-prompt" x="16" y="193">PS C:\gh-projects\my-project&gt;</text>
<text class="t" x="214" y="193">git config core.longpaths true</text>
<text class="t-prompt" x="16" y="216">PS C:\gh-projects\my-project&gt;</text>
<rect class="t-caret" x="214" y="206" width="7" height="13"/>
</g>
<g data-s="=1"><circle class="v-click" cx="300" cy="300" r="14"/></g>
<g data-at="1:-160,110 2:-230,-100 3:-40,-60">
<path class="v-cursor" transform="translate(460,190)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>專案在 OneDrive 裡，點進終端機打 Git 指令。</li>
<li>失敗，出現紅字 <code>bad object refs/desktop.ini</code>（整行原文未驗證）。</li>
<li>在 <code>C:\gh-projects\</code> 從 GitHub 重新 <code>git clone</code>，再補回沒 push 的檔。</li>
<li>遇到 <code>Filename too long</code> 時，在專案資料夾打 <code>git config core.longpaths true</code>（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜git 指令失敗｜框 <code>bad object refs/desktop.ini</code></div>

<div class="shot-todo"><b>②</b>檔案總管 .venv 右鍵 &gt; 內容｜內容視窗開著｜框檔案數量</div>

專案放在 Google 雲端硬碟或 OneDrive 裡，Git 指令突然失敗、同步一直轉不停，或 Rhino Python 起不來。Git 可能出現（整行原文未驗證）：

```text
bad object refs/desktop.ini
```

路徑太深時可能出現（未驗證）：

```text
Filename too long
```

## 原因

雲端同步會一個檔一個檔同步 `.git`（Git 存歷史的隱藏資料夾）和 `.venv`（Python 環境，一建就上萬個小檔 [W14]），可能塞進 `desktop.ini` 或把 repo 弄壞，Git 官方 FAQ 也說不要這樣放 [G1][G24]。「文件」「桌面」常被 OneDrive 同步（依每台電腦設定，未驗證），路徑有中文或太深也可能讓工具出錯（未驗證）。

## 解法

1. 在 C 槽建一個 `C:\gh-projects\` 資料夾，專案用英文名稱放在底下，例如 `C:\gh-projects\my-project\`。
2. 還沒出錯：把整個專案資料夾搬到這裡 [L3]；已經出現 `desktop.ini` 錯誤：從 GitHub 重新 clone（把 repo 整個抓到本機）到這裡，再把還沒 push 的檔手動複製過來 [G24]。
3. 使用者資料夾被 OneDrive 重新導向時，Rhino Python 也可能起不來，照 [Python 3 failed initialization](../gh/gh-init-failed.md) 處理（未驗證）[RH14]。
4. 出現 `Filename too long`：在專案資料夾的終端機打下面這行，讓 Git 接受長路徑（未驗證）。

```powershell
git config core.longpaths true
```

## 預防

一開始就把專案放在 `C:\gh-projects\英文名稱\`，備份靠 push 到 GitHub。

## 來源

- [G1] Git：gitfaq — <https://git-scm.com/docs/gitfaq>（官方）
- [G24] Stack Overflow：git bad object desktop.ini — <https://stackoverflow.com/questions/74754620/git-bad-object-desktop-ini>（單一來源）
- [W14] Python Discourse：venvs silently install 25,000 files — <https://discuss.python.org/t/venvs-silently-install-25-000-files-a-real-problem-for-users-on-google-drive/106492>（單一來源）
- [RH14] McNeel 論壇：Python3/C# failing in Rhino 9 Beta — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源）
- [L1] Git 章草稿（repo 不要放在雲端同步資料夾）— 本機草稿
- [L3] 1110 AI 工具與專案開工教學大綱（專案在雲端同步資料夾就搬出來）— 本機草稿（課程）
