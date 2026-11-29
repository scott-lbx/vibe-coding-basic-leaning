---
slug: git-init
type: concept
title: "建立 repo（init）"
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G2, V4, V20]
priority: P1
related: [git-setup, git-status, git-commit, vsc-open-folder, git-first-push]
---

# 建立 repo（init）

**`git init` 在資料夾裡建一個 `.git`，Git 從此開始記錄這個資料夾。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="git init：資料夾裡多一個 .git，之後再 init 一次歷史不變">
<rect class="zone" x="16" y="40" width="330" height="180" rx="6" data-hl="2"/>
<text x="181" y="30" text-anchor="middle">專案資料夾 my-project</text>
<use class="local" xlink:href="#i-file" x="56" y="74" width="56" height="56"/>
<text class="sub" x="84" y="148" text-anchor="middle">README.md</text>
<g data-s="2">
<use class="ok" xlink:href="#i-folder" x="216" y="74" width="56" height="56"/>
<text class="sub" x="244" y="148" text-anchor="middle">.git</text>
<text class="sub ok" x="244" y="170" text-anchor="middle">存歷史的地方</text>
</g>
<rect class="zone" x="370" y="40" width="334" height="180" rx="6" data-hl="3-4"/>
<text x="537" y="30" text-anchor="middle">Git 的紀錄</text>
<g data-s="=1">
<use class="mute" xlink:href="#i-no" x="515" y="74" width="44" height="44"/>
<text x="537" y="148" text-anchor="middle">還不是 repo</text>
<text class="sub" x="537" y="170" text-anchor="middle">Git 不管這個資料夾</text>
</g>
<g data-s="2-3">
<text class="mono" x="537" y="110" text-anchor="middle">No commits yet</text>
<text class="sub" x="537" y="140" text-anchor="middle">主線 main，還沒有 commit</text>
</g>
<g data-s="4">
<path class="line" d="M420 110 H 654"/>
<circle class="node ok" cx="537" cy="110" r="12"/>
<text class="mono ok" x="537" y="145" text-anchor="middle">3e193f9</text>
<text class="sub" x="537" y="165" text-anchor="middle">初始版本</text>
<text class="sub ok" x="537" y="200" text-anchor="middle">再 init 一次，歷史還在</text>
</g>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="=1">git status</text>
<text class="sub bad" x="360" y="282" text-anchor="middle" data-s="=1">fatal: not a git repository …</text>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="=2">git init</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=2">Initialized empty Git repository in …/.git/</text>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="=3">git branch --show-current</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=3">main</text>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="4">git init</text>
<text class="sub ok" x="360" y="282" text-anchor="middle" data-s="4">Reinitialized existing Git repository in …/.git/</text>
</svg>
<ol class="anim-steps">
<li>普通資料夾：<code>git status</code> 回 <code>not a git repository</code>。</li>
<li>打 <code>git init</code>：資料夾裡多一個 <code>.git</code>，歷史都存在這裡。</li>
<li>主線叫 <code>main</code>，還沒有任何 commit（<code>No commits yet</code>）。</li>
<li>commit 過再打一次 <code>git init</code>：只印 <code>Reinitialized</code>，歷史還在。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Source Control 面板按 Initialize Repository，檔案出現在 Changes、標 U">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="360" y="20" text-anchor="middle">my-project</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="138" width="36" height="38" rx="4" data-hl="1"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<g data-s="1-2">
<rect class="v-code" x="62" y="66" width="210" height="8" rx="2"/>
<rect class="v-code" x="62" y="82" width="170" height="8" rx="2"/>
<rect class="v-btn" x="58" y="104" width="230" height="28" rx="2" data-hl="2"/>
<text class="v-btn-t" x="173" y="122" text-anchor="middle">Initialize Repository</text>
<rect class="v-code" x="62" y="150" width="200" height="8" rx="2"/>
<rect class="v-code" x="62" y="166" width="150" height="8" rx="2"/>
<rect class="g-btn2" x="58" y="186" width="230" height="28" rx="2"/>
<rect class="v-code" x="128" y="196" width="90" height="8" rx="2"/>
</g>
<g data-s="3">
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Changes</text>
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="3"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">README.md</text>
<text class="v-m" x="280" y="175" text-anchor="end">U</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code2" x="336" y="120" width="120" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="250" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412" data-s="4" data-hl="4">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="173" cy="118" r="14"/></g>
<g data-at="1:-150,39 4:-120,240">
<path class="v-cursor" transform="translate(173,118)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 VS Code 開好專案資料夾，點左邊的 <b>Source Control</b> 圖示。</li>
<li>資料夾還不是 repo，面板上有 <b>Initialize Repository</b>，按下去。</li>
<li>面板換成一般畫面，資料夾裡的檔出現在 <b>Changes</b>，標 <code>U</code>（還沒追蹤）。</li>
<li>左下狀態列顯示目前的主線名稱 <code>main</code>。</li>
</ol>
</div>
</figure>

## 說明

repo（被 Git 記錄的資料夾）就是多了 `.git` 的普通資料夾，每個專案只要 init 一次。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 新專案第一次 | 開好資料夾，**Source Control** 面板按 **Initialize Repository**；沒有這個按鈕就開 **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列），執行 **Git: Initialize Repository** [V4] | `git init` | `Initialized empty Git repository in …/.git/`，資料夾多一個 `.git` |
| 確認主線名稱 | 左下狀態列顯示目前的 branch（分支）[V20] | `git branch --show-current` | 印出 `main` 就對了；印出 `master`，或 init 時出現 `hint: Using 'master' as the name for the initial branch.`，表示還沒照 [Git 安裝與初次設定](git-setup.md) 設主線名稱 |
| 不確定是不是 repo | **Source Control** 面板出現 **Initialize Repository** 就還不是 | `git status` | 不是 repo：`fatal: not a git repository …`；是 repo：`On branch main` |
| 已經是 repo 又打一次 | — | `git init` | `Reinitialized existing Git repository in …`；安全，不會蓋掉既有的東西，commit 都還在 [G2] |

```text
$ git init
Initialized empty Git repository in …/my-project/.git/
$ ls .git
HEAD
config
description
hooks
info
objects
refs
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

```text
$ git log --oneline
3e193f9 初始版本
$ git init
Reinitialized existing Git repository in …/my-project/.git/
$ git log --oneline
3e193f9 初始版本
```

!!! warning "不要在 repo 裡的子資料夾再 init"
    子資料夾會變成另一個 repo，外層只看到一行 `?? sub/`。只在最外層的專案資料夾 init 一次。

## 常見狀況

- [開錯資料夾（not a git repository）](../win/vsc-open-folder.md)
- [Git 安裝與初次設定（版本、編輯器、身分）](git-setup.md)
- [第一次 push 失敗（src refspec、unrelated histories）](../github/git-first-push.md)
- [檔案狀態與差異（status、diff）](git-status.md)

## 來源

- [G2] Git：git-init — <https://git-scm.com/docs/git-init>（官方）
- [V4] VS Code：Source Control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [V20] VS Code：Git branches and worktrees in VS Code — <https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees>（官方）
