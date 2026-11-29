---
slug: vsc-open-folder
type: problem
title: 開錯資料夾：not a git repository、AI 找不到檔
area: win
rhino: []
errors:
  - "fatal: not a git repository (or any of the parent directories): .git"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V9, L1, A25]
priority: P1
related: [git-what, vsc-trust, proj-layout, proj-path]
---

# 開錯資料夾：not a git repository、AI 找不到檔

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="VS Code、終端機、AI 只看開著的資料夾：只開一個檔看不到 .git，開最外層才看得到整個專案">
<rect class="zone" x="16" y="40" width="170" height="210" rx="6" data-hl="1"/>
<text x="101" y="30" text-anchor="middle">工具</text>
<use class="local" xlink:href="#i-editor" x="28" y="52" width="40" height="40"/>
<text class="sub" x="76" y="77">VS Code</text>
<use class="local" xlink:href="#i-terminal" x="28" y="104" width="40" height="40"/>
<text class="sub" x="76" y="129">終端機</text>
<use class="ai" xlink:href="#i-robot" x="28" y="156" width="40" height="40"/>
<text class="sub" x="76" y="181">AI</text>
<text class="sub bad" x="101" y="234" text-anchor="middle" data-s="=2">看不到 .git</text>
<text class="sub ok" x="101" y="234" text-anchor="middle" data-s="4">看得到整個專案</text>
<rect class="zone" x="220" y="40" width="484" height="210" rx="6"/>
<text class="mono" x="462" y="30" text-anchor="middle">my-project</text>
<use class="local" xlink:href="#i-folder" x="250" y="76" width="60" height="60"/>
<text class="mono" x="280" y="160" text-anchor="middle">.git</text>
<use class="local" xlink:href="#i-folder" x="370" y="76" width="60" height="60"/>
<text class="sub" x="400" y="160" text-anchor="middle">子資料夾</text>
<use class="local" xlink:href="#i-file" x="490" y="76" width="60" height="60"/>
<text class="sub" x="520" y="160" text-anchor="middle">檔案</text>
<use class="local" xlink:href="#i-file" x="600" y="76" width="60" height="60"/>
<text class="sub" x="630" y="160" text-anchor="middle">檔案</text>
<g data-s="=2">
<rect class="arrow bad" x="478" y="66" width="84" height="108" rx="6"/>
<text class="sub bad" x="520" y="200" text-anchor="middle">只開一個檔</text>
<text class="mono bad" x="462" y="282" text-anchor="middle">not a git repository</text>
</g>
<g data-s="3">
<rect class="arrow ok" x="230" y="50" width="464" height="190" rx="6"/>
<text class="sub ok" x="462" y="222" text-anchor="middle">開最外層：有 .git 那層</text>
</g>
<text class="mono" x="462" y="282" text-anchor="middle" data-s="=3">File &gt; Open Folder</text>
<text class="sub ok" x="462" y="282" text-anchor="middle" data-s="4">Git 與 AI 都找得到檔</text>
</svg>
<ol class="anim-steps">
<li>VS Code、終端機、AI 都只看「開著的那個資料夾」。</li>
<li>只開一個檔：看不到 <code>.git</code>，Git 報錯。</li>
<li>用 <b>File &gt; Open Folder</b> 開最外層（有 <code>.git</code> 那層）。</li>
<li>整個專案都在範圍內，Git 與 AI 都找得到檔。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code：Source Control 出現 Initialize Repository，改用 File、Open Folder 開專案資料夾後列出變更">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-row" x="50" y="5" width="36" height="20" rx="3" data-hl="3"/>
<text x="58" y="20">File</text>
<rect class="v-code" x="96" y="12" width="30" height="7" rx="2"/>
<rect class="v-code" x="136" y="12" width="44" height="7" rx="2"/>
<rect class="v-code" x="190" y="12" width="30" height="7" rx="2"/>
<rect class="v-code" x="360" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="209.5" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<g data-s="1-3">
<rect class="v-code" x="60" y="64" width="180" height="7" rx="2"/>
<rect class="v-code" x="60" y="78" width="130" height="7" rx="2"/>
<rect class="v-btn" x="58" y="100" width="186" height="28" rx="2" data-hl="1"/>
<text class="v-btn-t" x="151" y="118" text-anchor="middle">Initialize Repository</text>
<rect class="v-code" x="60" y="144" width="160" height="7" rx="2"/>
<rect class="v-btn" x="58" y="160" width="186" height="28" rx="2"/>
<text class="v-btn-t" x="151" y="178" text-anchor="middle">Publish to GitHub</text>
</g>
<g data-s="4">
<text class="v-dim" x="58" y="76">⌄</text>
<rect class="v-code" x="72" y="68" width="60" height="8" rx="2"/>
<rect class="v-row" x="50" y="86" width="202" height="70" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="90" width="17" height="17"/>
<rect class="v-code" x="88" y="95" width="90" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="112" width="17" height="17"/>
<rect class="v-code" x="88" y="117" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="134" width="17" height="17"/>
<rect class="v-code" x="88" y="139" width="110" height="8" rx="2"/>
</g>
<rect class="v-bar" x="256" y="30" width="463.5" height="30"/>
<rect x="256" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="264" y="37" width="16" height="16"/>
<rect class="v-code" x="286" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="280" y="84" width="120" height="9" rx="2"/>
<rect class="v-code" x="280" y="104" width="260" height="9" rx="2"/>
<rect class="v-code" x="300" y="124" width="200" height="9" rx="2"/>
<rect class="v-code" x="300" y="144" width="300" height="9" rx="2"/>
<rect class="v-code2" x="280" y="174" width="90" height="9" rx="2"/>
<rect class="v-code" x="300" y="194" width="240" height="9" rx="2"/>
<rect class="v-bar" x="256" y="260" width="463.5" height="26"/>
<rect class="v-code" x="270" y="269" width="60" height="8" rx="2"/>
<rect x="266" y="283" width="68" height="2" style="fill:#005fb8"/>
<rect class="t-bg" x="256" y="286" width="463.5" height="110"/>
<g data-s="2-4">
<text class="t" x="270" y="306">PS C:\...&gt; git status</text>
<rect class="v-row" x="264" y="312" width="352" height="18" style="fill:none" data-hl="2"/>
<text class="t-err" x="270" y="325">fatal: not a git repository (or any of the parent…</text>
</g>
<g data-s="5">
<text class="t" x="270" y="306">PS C:\...&gt; cd C:\gh-projects\my-project</text>
<text class="t" x="270" y="325">PS C:\gh-projects\my-project&gt; git status</text>
<rect x="270" y="336" width="160" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="270" y="352" width="220" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="=3">
<rect class="m-box" x="50" y="30" width="190" height="100" rx="4"/>
<rect class="v-code" x="62" y="42" width="90" height="7" rx="2"/>
<rect class="v-code" x="62" y="64" width="110" height="7" rx="2"/>
<rect class="m-sel" x="51" y="78" width="188" height="22"/>
<text class="m-t" x="62" y="93">Open Folder</text>
<line class="m-sep" x1="56" y1="106" x2="234" y2="106"/>
<rect class="v-code" x="62" y="114" width="80" height="7" rx="2"/>
</g>
<g data-s="=3"><circle class="v-click" cx="120" cy="89" r="12"/></g>
<g data-at="1:-400,-252 2:40,-70 3:-480,-281 4:-400,-250">
<path class="v-cursor" transform="translate(600,370)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>出現 <b>Initialize Repository</b>：開錯了，先別按。</li>
<li>終端機打 <code>git status</code> 也報 <code>fatal</code>。</li>
<li>點 <b>File &gt; Open Folder</b>，選有 <code>.git</code> 的最外層資料夾。</li>
<li>Source Control 改列出檔案變更，就是開對了。</li>
<li>終端機 <code>cd</code> 進專案再打 <code>git status</code>，不再報錯。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>File 選單｜開啟中｜框 Open Folder</div>

<div class="shot-todo"><b>②</b>Explorer｜只開檔 vs 開資料夾｜①② 標差別</div>

在終端機打 Git 指令時：

```text
fatal: not a git repository (or any of the parent directories): .git
```

其他跡象：VS Code 的 Source Control 出現 **Initialize Repository** 與 **Publish to GitHub** 按鈕，而不是檔案清單；AI 說找不到你的檔案，或改到別的地方去。

## 原因

VS Code 以「資料夾」當專案單位，終端機、Git、AI 都以開著的那個資料夾為準；只開了單一檔案，或開到上一層、下一層，它們就看不到整個專案。Claude Code 也一樣，是以你啟動它時所在的資料夾為工作範圍。

## 解法

1. 在 VS Code 點 **File > Open Folder**，選專案最外層的資料夾（有隱藏 `.git` 資料夾的那一層），不要選檔案。
2. 開好後，Source Control 列出檔案變更、不再出現 **Initialize Repository**，就是開對了；開錯位置時不要按 **Initialize Repository**。
3. 在終端機先 `cd` 進專案資料夾，再打 `git status`，不再出現 `not a git repository` 就對了。
4. Claude Code 也要先 `cd` 到專案資料夾再打 `claude`；真的需要別的資料夾，再用 `/add-dir` 加進來。

```powershell
cd C:\gh-projects\my-project
git status
claude
```

## 預防

每次都用 **File > Open Folder** 開整個專案資料夾，不要直接雙擊單一檔案開。

## 來源

- [V9] VS Code：Python tutorial — <https://code.visualstudio.com/docs/python/python-tutorial>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [A25] Claude Code cheatsheet — <https://support.claude.com/en/articles/14553413-claude-code-cheatsheet>（官方）
