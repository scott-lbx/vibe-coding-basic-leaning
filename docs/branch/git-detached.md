---
slug: git-detached
type: problem
title: "左下只剩代號的 detached 狀態"
area: branch
rhino: []
errors:
  - "HEAD detached at"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V2, L1, L5]
priority: P2
related: [git-branch, git-commit, git-undo]
---

# 左下只剩代號的 detached 狀態

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="平常站在 main 上；切到舊 commit 本身就不在任何 branch 上，左下角只剩代號；先建新 branch 再改">
<path class="line" d="M100 120 H 460"/>
<circle class="node" cx="100" cy="120" r="10"/>
<circle class="node" cx="220" cy="120" r="10" data-hl="2"/>
<circle class="node" cx="340" cy="120" r="10"/>
<circle class="node local" cx="460" cy="120" r="11"/>
<text class="mono" x="220" y="155" text-anchor="middle">76ee3ed</text>
<rect class="box local" x="430" y="60" width="60" height="26" rx="4"/>
<text class="local" x="460" y="78" text-anchor="middle">main</text>
<path class="thin" d="M460 86 V 109"/>
<g data-s="3">
<path class="thin" d="M220 120 C 260 120, 280 220, 329 220"/>
<circle class="node bad" cx="340" cy="220" r="11" data-s="=3"/>
<circle class="node ok" cx="340" cy="220" r="11" data-s="4"/>
<text class="sub bad" x="340" y="258" text-anchor="middle" data-s="=3">切走後很難找回</text>
</g>
<g data-s="4">
<path class="thin" d="M351 220 H 380"/>
<rect class="box ok" x="380" y="207" width="100" height="26" rx="4"/>
<text class="mono ok" x="430" y="225" text-anchor="middle">&lt;新名字&gt;</text>
</g>
<g data-at="1:120,-148 2:-120,-100">
<use class="local" xlink:href="#i-user" x="322" y="170" width="36" height="36"/>
</g>
<rect class="box" x="16" y="252" width="230" height="34" rx="4"/>
<text class="sub" x="28" y="274">左下角</text>
<text class="mono local" x="80" y="274" data-s="=1">main</text>
<text class="mono bad" x="80" y="274" data-s="2-3">76ee3ed</text>
<text class="mono ok" x="80" y="274" data-s="4">&lt;新名字&gt;</text>
<g data-s="=2">
<use class="bad" xlink:href="#i-warn" x="580" y="130" width="64" height="64"/>
<text class="bad" x="612" y="222" text-anchor="middle">不在任何 branch</text>
</g>
<g data-s="=3">
<use class="bad" xlink:href="#i-no" x="580" y="130" width="64" height="64"/>
<text class="bad" x="612" y="222" text-anchor="middle">很難找回</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="580" y="130" width="64" height="64"/>
<text class="ok" x="612" y="222" text-anchor="middle">接到新 branch</text>
</g>
</svg>
<ol class="anim-steps">
<li>平常你在 <code>main</code> 這條 branch 上，左下角顯示 <code>main</code>。</li>
<li>切到舊 commit 本身：不在任何 branch 上，左下角只剩代號。</li>
<li>在這裡 commit，切走之後很難找回（未驗證）。</li>
<li>先打 <code>git switch -c &lt;新名字&gt;</code>，接到一條新 branch 再改。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code：在 Graph 對舊 commit 選 Checkout (Detached)，左下角變成代號；在終端機打 git switch main 後變回 main">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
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
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<text class="v-dim" x="58" y="76">⌄</text>
<text class="v-head" x="72" y="76">GRAPH</text>
<rect class="v-row" x="50" y="139" width="246" height="22" data-hl="1"/>
<line class="v-line" x1="70" y1="100" x2="70" y2="204"/>
<circle class="v-node" cx="70" cy="100" r="5"/><rect class="v-code" x="86" y="95" width="130" height="9" rx="2"/>
<circle class="v-node" cx="70" cy="126" r="5"/><rect class="v-code" x="86" y="121" width="100" height="9" rx="2"/>
<circle class="v-node" cx="70" cy="150" r="5"/><rect class="v-code" x="86" y="145" width="110" height="9" rx="2"/>
<text class="v-dim" x="280" y="154" text-anchor="end">76ee3ed</text>
<circle class="v-node" cx="70" cy="176" r="5"/><rect class="v-code" x="86" y="171" width="90" height="9" rx="2"/>
<circle class="v-node" cx="70" cy="202" r="5"/><rect class="v-code" x="86" y="197" width="120" height="9" rx="2"/>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="138" height="30" style="fill:#ffffff"/>
<rect class="v-code" x="312" y="41" width="100" height="9" rx="2"/>
<rect class="v-code2" x="336" y="80" width="120" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="120" width="210" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="300" height="9" rx="2"/>
<rect class="v-code2" x="336" y="180" width="90" height="9" rx="2"/>
<rect class="v-code" x="336" y="200" width="240" height="9" rx="2"/>
<rect class="t-bg" x="300" y="270" width="419.5" height="126"/>
<rect x="312" y="278" width="80" height="8" rx="2" style="fill:#3a3a3a"/>
<g data-s="4">
<text class="t-prompt" x="312" y="310">PS&gt;</text><text class="t" x="340" y="310">git switch main</text>
<rect x="312" y="321" width="200" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="304" y="296" width="160" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-at="1:0,-40 2:0,-40 3:0,-40">
<text class="t-prompt" x="312" y="350">PS&gt;</text><rect class="t-caret" x="342" y="340" width="7" height="13"/>
</g>
<g data-s="1-2">
<rect class="m-box" x="146" y="156" width="190" height="110" rx="4"/>
<rect class="m-sel" x="150" y="217" width="182" height="22" rx="3" data-s="=2"/>
<rect class="v-code" x="160" y="172" width="110" height="8" rx="2"/>
<rect class="v-code" x="160" y="194" width="90" height="8" rx="2"/>
<line class="m-sep" x1="150" y1="208" x2="332" y2="208"/>
<text class="m-t" x="160" y="232">Checkout (Detached)</text>
<rect class="v-code" x="160" y="250" width="100" height="8" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412" data-s="1-2">⎇ main</text>
<text class="v-status-t" x="14" y="412" data-s="3-4">76ee3ed</text>
<text class="v-status-t" x="14" y="412" data-s="5">⎇ main</text>
<rect x="5" y="398" width="66" height="19" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<rect x="5" y="398" width="66" height="19" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<g data-s="=1"><circle class="v-click" cx="140" cy="152" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="220" cy="228" r="12"/></g>
<g data-at="1:82,-246 2:162,-170 4:394,-102">
<path class="v-cursor" transform="translate(58,398)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 <b>Source Control</b> 的 Graph，對舊 commit 按右鍵。</li>
<li>選 <b>Checkout (Detached)</b>，切到那個 commit 本身。</li>
<li>左下角從 <code>main</code> 變成 <code>76ee3ed</code>：不在任何 branch 上。</li>
<li>只想看舊版：看完在終端機打 <code>git switch main</code>。</li>
<li>左下角變回 <code>main</code>，就恢復了。</li>
</ol>
</div>
</figure>

## 你會看到

VS Code 左下角原本顯示 `main`，現在變成一串像 `76ee3ed` 的代號。這時在終端機打 `git status`，會看到 `HEAD detached at` 開頭的一行（detached HEAD：沒有接在任何 branch 上）。下面是用 `git switch --detach v1.1` 切到 tag `v1.1` 的實測輸出：

```text
$ git switch --detach v1.1
HEAD is now at 49c7508 合併屋頂
$ git status
HEAD detached at v1.1
nothing to commit, working tree clean
```

切到 commit 代號時，`at` 後面顯示什麼沒有實測（未驗證）。

## 原因

你切到了某個舊 commit 本身，例如在 Source Control Graph（歷史圖）對 commit 按右鍵選了 **Checkout (Detached)** [V2]，或打了 `git checkout <代號>`。這時你不在任何 branch 上，在這裡做的 commit 切走之後很難找回（未驗證）。

## 解法

1. **只是想看舊版**：看完打下面第一行，左下角變回 `main` 就恢復了。
2. **想從這個舊版開始改**：先打第二行，把現在的位置變成一條新 branch（名字自己取），左下角會顯示新名字，再開始改。
3. **已經在這個狀態下 commit 了**：一樣先打第二行把它們接到新 branch，再切回 main，不要直接切走。

```powershell
git switch main
git switch -c <新名字>
```

## 預防

想看舊版的某個檔，不必切過去；想回到舊版改，先看 [回到之前的版本](../git/git-undo.md)。

## 來源

- [V2] VS Code：Source Control history（Graph） — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
- [L1] Git 章草稿實測紀錄（`git switch` 的用法）— 本機草稿
- [L5] 實測紀錄 `test-logs/git_p2_2026-11-29.log` 第 170–175 行（`git switch --detach v1.1` 後 `git status` 印出 `HEAD detached at v1.1`；Git for Windows 2.46.2，Git Bash）— 本機草稿
