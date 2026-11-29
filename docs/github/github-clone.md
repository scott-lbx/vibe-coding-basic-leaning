---
slug: github-clone
type: concept
title: "複製 repo（clone）"
area: github
rhino: []
errors:
  - "fatal: destination path 'site-copy' already exists and is not an empty directory."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G56, G58, V1, V29]
priority: P1
related: [github-remote, github-fork, proj-path, git-repo-not-found, git-login]
---

# 複製 repo（clone）

**clone 把 GitHub 上的 repo 連同全部歷史複製到電腦，並自動設好 origin。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="clone 觀念：下載 ZIP 只有檔案；git clone 把檔案和全部歷史複製下來並設好 origin">
<rect class="zone" x="16" y="40" width="280" height="170" rx="6" data-hl="1"/>
<text x="156" y="30" text-anchor="middle">GitHub</text>
<rect class="zone" x="424" y="40" width="280" height="170" rx="6" data-hl="3"/>
<text x="564" y="30" text-anchor="middle">你的電腦</text>
<use class="remote" xlink:href="#i-cloud" x="34" y="58" width="68" height="68"/>
<text class="remote" x="68" y="146" text-anchor="middle">site</text>
<path class="line" d="M126 92 H 282"/>
<circle class="node remote" cx="146" cy="92" r="9"/>
<circle class="node remote" cx="204" cy="92" r="9"/>
<circle class="node remote" cx="262" cy="92" r="9"/>
<text class="sub" x="204" y="124" text-anchor="middle">檔案＋歷史</text>
<g data-s="=2">
<path class="arrow mute flow" d="M300 100 H 418" marker-end="url(#a-arrow-mute)"/>
<use class="mute" xlink:href="#i-box" x="444" y="60" width="60" height="60"/>
<text class="sub" x="474" y="140" text-anchor="middle">ZIP 壓縮檔</text>
<text class="sub" x="610" y="96" text-anchor="middle">只有這一刻的檔案</text>
<text class="sub" x="610" y="118" text-anchor="middle">沒有歷史</text>
</g>
<g data-s="3">
<path class="arrow local flow" d="M300 100 H 418" marker-end="url(#a-arrow-local)" data-s="3-4"/>
<use class="local" xlink:href="#i-folder" x="444" y="58" width="64" height="64"/>
<text class="local" x="476" y="146" text-anchor="middle">site</text>
<path class="line" d="M540 92 H 690"/>
<circle class="node local" cx="560" cy="92" r="9"/>
<circle class="node local" cx="616" cy="92" r="9"/>
<circle class="node local" cx="672" cy="92" r="9"/>
<text class="sub" x="616" y="124" text-anchor="middle">檔案＋全部歷史</text>
</g>
<g data-s="5">
<text class="sub ok" x="616" y="160" text-anchor="middle">origin 已設好</text>
<path class="arrow ok flow" d="M420 170 H 302" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="160" text-anchor="middle">push</text>
</g>
<text class="mono" x="360" y="244" text-anchor="middle" data-s="=1">https://github.com/&lt;帳號&gt;/site.git</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=1">repo 頁 Code 鈕裡的 HTTPS 網址</text>
<text class="mono" x="360" y="244" text-anchor="middle" data-s="=2">Code → Download ZIP</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=2">要新版只能重新下載</text>
<text class="mono local" x="360" y="244" text-anchor="middle" data-s="=3">git clone https://github.com/&lt;帳號&gt;/site.git</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=3">建一個 site 資料夾，檔案和全部歷史都複製下來</text>
<g data-s="=4">
<use class="bad" xlink:href="#i-warn" x="240" y="222" width="30" height="30"/>
<text class="bad" x="380" y="244" text-anchor="middle">不要 clone 到雲端同步資料夾</text>
<text class="sub" x="380" y="272" text-anchor="middle">Google 雲端硬碟、OneDrive 可能把 .git 弄壞</text>
</g>
<text class="mono ok" x="360" y="244" text-anchor="middle" data-s="5">origin  https://github.com/&lt;帳號&gt;/site.git</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="5">改完 commit 就能 push 回去（要有寫入權限）</text>
</svg>
<ol class="anim-steps">
<li>GitHub 上的 repo：檔案加上一串 commit（歷史）。</li>
<li>按 <b>Code</b> → <b>Download ZIP</b>：只拿到這一刻的檔案，沒有歷史。</li>
<li><code>git clone &lt;網址&gt;</code>：建一個同名資料夾，檔案和全部歷史都複製下來。</li>
<li>不要 clone 到 Google 雲端硬碟、OneDrive 這類同步資料夾。</li>
<li>clone 會自動設好 origin；有寫入權限就能直接 push 回去。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：沒開資料夾時在 Source Control 面板按 Clone Repository，貼上網址，選本機資料夾，打開後看到檔案">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2" data-s="1-3"/>
<text class="v-dim" x="360" y="20" text-anchor="middle" data-s="4">site</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24" data-s="1-3"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24" data-s="4"/>
<rect x="0.5" y="36" width="2.5" height="36" style="fill:#005fb8" data-s="4"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="138" width="36" height="38" rx="4" data-hl="1"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8" data-s="1-3"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<g data-s="1-3">
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-code" x="60" y="68" width="220" height="8" rx="2"/>
<rect class="v-code" x="60" y="84" width="180" height="8" rx="2"/>
<rect class="v-btn" x="58" y="104" width="230" height="28" rx="2"/>
<rect x="133" y="114" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<rect class="v-btn" x="58" y="142" width="230" height="28" rx="2" data-hl="2"/>
<text class="v-btn-t" x="173" y="160" text-anchor="middle">Clone Repository</text>
<rect class="v-code" x="60" y="190" width="210" height="8" rx="2"/>
<rect class="v-code" x="60" y="206" width="150" height="8" rx="2"/>
</g>
<g data-s="4">
<text class="v-head" x="60" y="50">EXPLORER</text>
<text class="v-dim" x="58" y="76">⌄</text>
<text x="72" y="76" style="font-weight:700;font-size:11px">site</text>
<rect class="v-row" x="50" y="84" width="246" height="22" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="86" width="17" height="17"/>
<text x="88" y="99">README.md</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30" data-s="4"/>
<g data-s="4">
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">README.md</text>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code" x="336" y="80" width="120" height="9" rx="2"/>
</g>
<g data-s="=2">
<rect class="m-box" x="180" y="34" width="440" height="100" rx="6"/>
<rect class="v-input" x="190" y="42" width="420" height="26" rx="2" data-hl="2"/>
<text x="198" y="60" style="fill:#1f1f1f">https://github.com/&lt;帳號&gt;/site.git</text>
<line class="v-caret" x1="420" y1="48" x2="420" y2="63"/>
<text class="m-t" x="198" y="92">Clone from GitHub</text>
<rect class="v-code" x="198" y="110" width="200" height="8" rx="2"/>
</g>
<g data-s="=3">
<rect class="m-box" x="160" y="90" width="440" height="240" rx="6"/>
<rect class="v-code" x="176" y="102" width="160" height="9" rx="2"/>
<line class="m-sep" x1="161" y1="122" x2="599" y2="122"/>
<rect class="v-code" x="176" y="140" width="80" height="8" rx="2"/>
<rect class="v-code" x="176" y="164" width="70" height="8" rx="2"/>
<rect class="v-code" x="176" y="188" width="90" height="8" rx="2"/>
<line class="m-sep" x1="280" y1="126" x2="280" y2="276"/>
<use class="v-icon" xlink:href="#i-folder" x="294" y="134" width="18" height="18"/><rect class="v-code" x="320" y="139" width="110" height="8" rx="2"/>
<rect class="m-sel" x="288" y="160" width="300" height="24" rx="3"/>
<use class="v-icon" xlink:href="#i-folder" x="294" y="163" width="18" height="18"/><rect class="v-code" x="320" y="168" width="90" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="294" y="194" width="18" height="18"/><rect class="v-code" x="320" y="199" width="130" height="8" rx="2"/>
<rect class="v-input" x="176" y="290" width="260" height="24" rx="2"/>
<rect class="v-btn" x="470" y="290" width="114" height="26" rx="2" data-hl="3"/>
<rect x="497" y="299" width="60" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412" data-s="4">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="173" cy="156" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="527" cy="303" r="13"/></g>
<g data-at="1:-197,59 2:-47,58 3:307,205">
<path class="v-cursor" transform="translate(220,98)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>還沒開資料夾時，點左邊的 <b>Source Control</b> 圖示。</li>
<li>按 <b>Clone Repository</b>，上方輸入框貼上網址，或選 <b>Clone from GitHub</b> 登入後挑。</li>
<li>選一個本機資料夾放 repo（不要選雲端同步資料夾）。</li>
<li>打開 clone 下來的 site 資料夾：看得到 README.md，左下角顯示 main。</li>
</ol>
</div>
</figure>

## 說明

clone（複製整個 repo）建一個以 repo 命名的資料夾，檔案、歷史、origin 一次備好 [G56]。不要放在雲端同步資料夾，見[專案路徑的問題](../proj/proj-path.md)。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 第一次把 GitHub 上的 repo 拿到電腦 | 沒開資料夾時，**Source Control** 面板的 **Clone Repository**；或 **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）的 **Git: Clone** [V29] | `git clone <網址>` | `Cloning into '<repo 名>'...`，多一個同名資料夾 |
| 想自己取資料夾名 | — | `git clone <網址> site-copy` | `Cloning into 'site-copy'...` |
| 確認 origin 指向哪裡 | — | 進資料夾後 `git remote -v` | origin 就是剛才 clone 的網址，見 [遠端 repo](github-remote.md) |
| 同名資料夾已經存在 | — | 換個資料夾名，或到別處再 clone | `fatal: destination path '…' already exists and is not an empty directory.` |

| | clone | 下載 ZIP |
|---|---|---|
| 怎麼做 | `git clone` 或 **Clone Repository** | repo 頁檔案清單上方的 **Code** → **Download ZIP** [G58] |
| 歷史 | 全部 commit 都在 | 只有這一刻的檔案，沒有歷史 [G58] |
| 之後 | `git pull` 拿新版；有寫入權限才能 push [V1] | 要新版只能重新下載 |
| 權限 | 公開 repo 通常不用登入；clone 不給寫入權限，沒權限就先 [fork](../branch/github-fork.md) [V1] | — |

實測輸出（節錄；實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git clone https://github.com/<帳號>/<repo>.git
Cloning into '<repo>'...
done.
$ ls
<repo>
$ git remote -v
origin	https://github.com/<帳號>/<repo>.git (fetch)
origin	https://github.com/<帳號>/<repo>.git (push)
$ git status
On branch main
Your branch is up to date with 'origin/main'.

$ git clone https://github.com/<帳號>/<repo>.git site-copy
fatal: destination path 'site-copy' already exists and is not an empty directory.
```

## 常見狀況

- [專案路徑的問題（雲端、中文、過深）](../proj/proj-path.md)
- [找不到遠端 repo（Repository not found）](git-repo-not-found.md)
- [push 登入問題](git-login.md)

## 來源

- [G56] git-clone — <https://git-scm.com/docs/git-clone>（官方）
- [G58] GitHub Docs：Downloading source code archives — <https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [V29] VS Code：Working with GitHub — <https://code.visualstudio.com/docs/sourcecontrol/github>（官方）
