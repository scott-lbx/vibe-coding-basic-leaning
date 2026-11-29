---
slug: git-still-tracked
type: problem
title: 寫進 .gitignore 了，檔案還在變更清單
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G3, L3]
priority: P1
related: [git-ignore, git-secret, git-too-large]
---

# 寫進 .gitignore 了，檔案還在變更清單

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label=".gitignore 只擋還沒被追蹤的檔；已追蹤的 .env 要先 git rm --cached 才擋得住">
<rect class="zone" x="16" y="40" width="250" height="200" rx="6"/>
<text x="141" y="30" text-anchor="middle">只在電腦上</text>
<rect class="zone" x="290" y="40" width="140" height="200" rx="6" data-hl="1"/>
<text x="360" y="30" text-anchor="middle">門口</text>
<rect class="zone" x="454" y="40" width="250" height="200" rx="6" data-hl="2"/>
<text x="579" y="30" text-anchor="middle">Git 追蹤中</text>
<use xlink:href="#i-door" x="330" y="66" width="60" height="60"/>
<text class="sub" x="360" y="146" text-anchor="middle">.gitignore</text>
<g data-s="=1">
<use class="mute" xlink:href="#i-file" x="90" y="150" width="44" height="44"/>
<text class="sub" x="112" y="212" text-anchor="middle">新檔</text>
<path class="thin" d="M138 172 C 220 172, 280 140, 322 118" marker-end="url(#a-arrow-mute)"/>
<text class="sub" x="360" y="176" text-anchor="middle">擋住沒被管的檔</text>
</g>
<g class="local" data-at="1:470,0 2:470,0">
<use xlink:href="#i-file" x="90" y="70" width="56" height="56"/>
<text class="sub" x="118" y="144" text-anchor="middle">.env</text>
</g>
<g data-s="=2">
<text class="big bad" x="632" y="92">M</text>
<text class="sub bad" x="588" y="170" text-anchor="middle">照樣被追蹤</text>
</g>
<g data-s="=3">
<path class="arrow local flow" d="M560 196 C 460 226, 260 226, 160 160" marker-end="url(#a-arrow-local)"/>
<text class="mono" x="360" y="196" text-anchor="middle">rm --cached</text>
<text class="sub" x="118" y="176" text-anchor="middle">檔案還在</text>
</g>
<g data-s="4">
<path class="thin" d="M150 98 H 320" marker-end="url(#a-arrow-mute)"/>
<text class="sub ok" x="235" y="88" text-anchor="middle">擋住了</text>
<use class="ok" xlink:href="#i-ok" x="394" y="58" width="28" height="28"/>
<text class="sub ok" x="579" y="110" text-anchor="middle">不再列 .env</text>
</g>
</svg>
<ol class="anim-steps">
<li><code>.gitignore</code> 像門口的名單，只擋還沒被 Git 管的檔。</li>
<li><code>.env</code> 之前 commit 過，早就在 Git 裡，照樣被追蹤、標 <b>M</b>。</li>
<li><code>git rm --cached .env</code>：Git 不再追蹤，檔案本身留在電腦上。</li>
<li>commit 之後，<code>.gitignore</code> 才擋得住 <code>.env</code>，清單不再列它。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：開終端機停止追蹤 .env，確認 .gitignore 後 commit，再用 check-ignore 確認">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="40" y="11" width="26" height="8" rx="2"/>
<rect class="v-code" x="76" y="11" width="26" height="8" rx="2"/>
<rect class="v-code" x="112" y="11" width="40" height="8" rx="2"/>
<rect class="v-code" x="162" y="11" width="26" height="8" rx="2"/>
<rect class="v-code" x="198" y="11" width="26" height="8" rx="2"/>
<rect class="v-row" x="235" y="7" width="64" height="18" rx="3" data-hl="2"/>
<text x="240" y="20">Terminal</text>
<rect class="v-code" x="300" y="11" width="26" height="8" rx="2"/>
<rect class="v-code" x="420" y="11" width="100" height="9" rx="2"/>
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
<rect class="v-side" x="46.5" y="30" width="213.5" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="190" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="110" height="8" rx="2"/>
<text class="v-dim" x="58" y="118">⌄</text>
<rect class="v-code" x="72" y="111" width="60" height="8" rx="2"/>
<g data-s="1-5">
<rect class="v-row" x="50" y="128" width="206" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="130" width="17" height="17"/>
<text x="88" y="143">.env</text>
<text class="v-m" x="248" y="143" text-anchor="end" data-s="1-2">M</text>
</g>
<rect class="v-bar" x="260" y="30" width="459.5" height="30"/>
<g data-s="4">
<rect x="260" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="268" y="37" width="16" height="16"/>
<text x="290" y="50">.gitignore</text>
<text class="v-dim" x="286" y="88" text-anchor="end">1</text><rect class="v-code" x="298" y="80" width="90" height="9" rx="2"/>
<rect class="v-row" x="262" y="95" width="454" height="20" data-hl="4"/>
<text class="v-dim" x="286" y="109" text-anchor="end">2</text><text x="298" y="109">.env</text>
<text class="v-dim" x="286" y="130" text-anchor="end">3</text>
</g>
<g data-s="3">
<rect class="t-bg" x="260" y="230" width="459.5" height="166"/>
<text class="t-prompt" x="272" y="256">$</text><text class="t" x="286" y="256">git rm --cached .env</text>
<rect x="272" y="266" width="120" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="5">
<text class="t-prompt" x="272" y="292">$</text><text class="t" x="286" y="292">git add .gitignore</text>
<text class="t-prompt" x="272" y="310">$</text><text class="t" x="286" y="310">git commit -m "停止追蹤 .env"</text>
<rect x="272" y="320" width="220" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="6">
<text class="t-prompt" x="272" y="346">$</text><text class="t" x="286" y="346">git check-ignore -v .env</text>
<text class="t-ok" x="272" y="364">.gitignore:…:.env  .env</text>
<rect class="t-caret" x="272" y="374" width="7" height="13"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=2">
<rect class="m-box" x="236" y="30" width="180" height="92" rx="4"/>
<rect class="m-sel" x="240" y="35" width="172" height="22" rx="3"/>
<text class="m-t" x="252" y="50">New Terminal</text>
<line class="m-sep" x1="244" y1="64" x2="408" y2="64"/>
<rect class="v-code" x="252" y="76" width="100" height="8" rx="2"/>
<rect class="v-code" x="252" y="98" width="80" height="8" rx="2"/>
</g>
<g data-s="=2"><circle class="v-click" cx="300" cy="46" r="12"/></g>
<g data-at="1:-330,-226 2:-180,-320 3:-60,-104 4:-140,-258 5:0,-54">
<path class="v-cursor" transform="translate(480,366)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>Source Control 還列出 <code>.env</code>，旁邊標 <b>M</b>。</li>
<li>上方選單按 <b>Terminal</b> &gt; <b>New Terminal</b>。</li>
<li>打 <code>git rm --cached .env</code>：Git 不再追蹤，檔案留在電腦上。</li>
<li>用 VS Code 打開 <code>.gitignore</code>，確認有一行 <code>.env</code>，存檔。</li>
<li>打 <code>git add .gitignore</code> 和 <code>git commit</code>。</li>
<li>打 <code>git check-ignore -v .env</code>，印出擋住它的那一行。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>Source Control｜.env 已列在 .gitignore｜框仍顯示 M 的檔</div>

`.gitignore` 裡明明寫了 `.env`，VS Code 的 Source Control 面板還是列出它，旁邊標 **M**（modified，已修改）。

## 原因

`.gitignore` 只擋「還沒被追蹤（Git 還沒在管）」的檔。這個檔之前已經 commit 過，Git 會照樣追蹤它，寫進 `.gitignore` 也沒用。

## 解法

1. 在 VS Code 上方選單按 **Terminal** > **New Terminal**，打下面第一行，讓 Git 不再追蹤這個檔；檔案本身會留在電腦上。
2. 用 VS Code 打開 `.gitignore`，確認有一行 `.env`，存檔；不要用 PowerShell 的 `echo ".env" >> .gitignore`，它可能把檔案寫成 UTF-16（另一種文字編碼），Git 讀不懂，規則不生效。
3. 打下面第二、三行，把「停止追蹤」和 `.gitignore` 一起 commit。
4. 打最後一行確認：印出 `.gitignore:…:.env	.env`（哪一行擋住它）就成功了，Source Control 也不再列 `.env`。

```powershell
git rm --cached .env
git add .gitignore
git commit -m "停止追蹤 .env"
git check-ignore -v .env
```

要停止追蹤整個資料夾（例如 `outputs/`），第一行改成 `git rm -r --cached outputs/`。

注意：之前那幾個 commit 裡還留著這個檔。如果是 API key 或密碼，而且已經 push 上 GitHub，照 [密鑰進了 commit](git-secret.md) 先把 key 作廢。

## 預防

開新專案第一個 commit 之前就先寫好 `.gitignore`，見 [.gitignore：什麼進 Git、什麼不進](git-ignore.md)。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G3] Git 官方文件：gitignore — <https://git-scm.com/docs/gitignore>（官方）
- [L3] 1110 AI 工具與專案開工教學大綱 — 本機草稿
