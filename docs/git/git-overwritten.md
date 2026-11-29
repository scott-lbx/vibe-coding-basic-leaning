---
slug: git-overwritten
type: problem
title: pull 說 local changes would be overwritten
area: git
rhino: []
errors:
  - "error: Your local changes to the following files would be overwritten by merge:"
  - "Please commit your changes or stash them before you merge."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-rejected, git-conflict, git-publish]
---

# pull 說 local changes would be overwritten

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="pull 會蓋掉還沒 commit 的改動時 Git 會停下；先 commit，或先 stash 收起來，pull 完再拿回來">
<rect class="zone" x="16" y="40" width="300" height="140" rx="6"/>
<text x="166" y="30" text-anchor="middle">你的電腦</text>
<text class="sub" x="166" y="200" text-anchor="middle">一旁（stash）</text>
<rect class="zone" x="16" y="208" width="300" height="80" rx="6" data-hl="4"/>
<rect class="zone" x="420" y="40" width="284" height="140" rx="6"/>
<text x="562" y="30" text-anchor="middle">GitHub</text>
<g class="local" data-at="4:0,148">
<use xlink:href="#i-file" x="138" y="62" width="56" height="56"/>
<text class="sub" x="166" y="136" text-anchor="middle">f.txt</text>
</g>
<text class="sub" x="166" y="162" text-anchor="middle" data-s="1-3">改過、還沒 commit</text>
<g class="remote">
<use xlink:href="#i-file" x="534" y="62" width="56" height="56"/>
<text class="sub" x="562" y="136" text-anchor="middle">f.txt（新版）</text>
</g>
<g data-s="=2">
<path class="arrow bad" d="M526 90 H 202" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="344" y="100" width="32" height="32"/>
<text class="mono bad" x="360" y="80" text-anchor="middle">Aborting</text>
</g>
<g data-s="=3">
<use class="ok" xlink:href="#i-camera" x="70" y="66" width="44" height="44"/>
<text class="sub ok" x="92" y="128" text-anchor="middle">先 Commit</text>
<path class="arrow ok flow" d="M526 90 H 202" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="80" text-anchor="middle">再 pull</text>
</g>
<g data-s="=4">
<text class="mono local" x="250" y="250" text-anchor="middle">git stash</text>
<text class="sub" x="250" y="272" text-anchor="middle">先收起來</text>
</g>
<g data-s="5">
<path class="arrow ok flow" d="M526 90 H 202" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="80" text-anchor="middle">pull，再 pop</text>
<use class="ok" xlink:href="#i-ok" x="196" y="56" width="28" height="28"/>
<text class="sub ok" x="166" y="162" text-anchor="middle">新版＋你的改動</text>
</g>
</svg>
<ol class="anim-steps">
<li>你改了 f.txt 還沒 commit；GitHub 上的新版本也改了同一個檔。</li>
<li>直接 pull 會蓋掉你的改動，Git 停下來（<code>Aborting</code>），什麼都沒動。</li>
<li>改動要留：先 <b>Commit</b>，再 pull 一次。</li>
<li>還沒想好要不要留：<code>git stash</code> 先把改動收到一旁。</li>
<li><code>git pull</code> 拿到新版，再 <code>git stash pop</code> 把改動拿回來。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：pull 被擋下後用 git stash 收起改動，pull 成功再 git stash pop 拿回來">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="0.5" y="20" width="719" height="14" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<use xlink:href="#i-terminal" x="16" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="38" y="17" width="90" height="7" rx="2" style="fill:#555555"/>
<text class="t-dim" x="640" y="23">—</text><text class="t-dim" x="666" y="23">☐</text><text class="t-dim" x="692" y="23">✕</text>
<text class="t-prompt" x="16" y="60">$</text><text class="t" x="30" y="60">git pull</text>
<text class="t-err" x="16" y="80">error: Your local changes to the following files would be overwritten by merge:</text>
<text class="t" x="44" y="100">f.txt</text>
<text class="t" x="16" y="120">Please commit your changes or stash them before you merge.</text>
<text class="t" x="16" y="140">Aborting</text>
<rect x="10" y="66" width="584" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<rect x="38" y="86" width="48" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
<rect x="10" y="126" width="72" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="16" y="160">$</text><text class="t" x="30" y="160">git stash</text>
<rect x="16" y="172" width="300" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="200">$</text><text class="t" x="30" y="200">git pull</text>
<rect x="16" y="212" width="160" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="16" y="240">Fast-forward</text>
<rect x="10" y="226" width="100" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="4"/>
<rect x="16" y="252" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="280">$</text><text class="t" x="30" y="280">git stash pop</text>
<rect x="16" y="292" width="260" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t-prompt" x="16" y="320">$</text><text class="t" x="30" y="320">git status</text>
<rect x="16" y="332" width="90" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="120" y="340">f.txt</text>
<rect x="114" y="326" width="48" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="5"/>
<rect class="t-caret" x="16" y="356" width="7" height="13"/>
</g>
<g data-at="1:390,-260 2:-84,-242 3:-60,-182 4:-58,-102">
<path class="v-cursor" transform="translate(170,344)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git pull</code>，出現 <code>Your local changes …</code> 錯誤。</li>
<li>下一行 <code>f.txt</code> 是你還沒 commit 的檔；<code>Aborting</code>：什麼都沒動。</li>
<li>還沒想好要不要留：打 <code>git stash</code> 先收起來。</li>
<li>再打 <code>git pull</code>，出現 <code>Fast-forward</code> 就是成功。</li>
<li>打 <code>git stash pop</code> 拿回改動，<code>git status</code> 會再列出你的改動。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜pull 失敗｜框檔名與建議</div>

```text
error: Your local changes to the following files would be overwritten by merge:
	f.txt
Please commit your changes or stash them before you merge.
Aborting
```

第二行是你改過、還沒 commit 的檔名。

## 原因

你手上有還沒 commit 的改動，而 GitHub 上的新版本也改了同一個檔，直接 pull 進來會蓋掉你的改動，所以 Git 停下來（`Aborting`），什麼都沒動。

## 解法

1. **改動要留**：在 Source Control 寫好訊息按 **Commit**（或打下面第一組指令），再 pull 一次。
2. **還沒想好要不要留**：用 `git stash`（先把改動收到一旁）收起來，pull 完再 `git stash pop` 拿回來。
3. 看到 `Already up to date.` 或 `Fast-forward` 就是 pull 成功；`git stash pop` 之後 `git status` 會再列出你的改動。
4. pull 之後出現 `CONFLICT`，照 [文字檔衝突](git-conflict.md) 處理。

```powershell
# 改動要留：先 commit
git add f.txt
git commit -m "說明改了什麼"
git pull

# 還沒想好：先收起來
git stash
git pull
git stash pop
```

## 預防

開工第一件事先按 **Sync Changes**（或 `git pull`），再開始改。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
