---
slug: git-undo
type: problem
title: 改壞了想回到之前（自己改的、AI 改的）
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, V4, G28, A2, L4]
priority: P1
related: [git-commit, git-branch, git-publish]
---

# 改壞了想回到之前（自己改的、AI 改的）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="改壞了：還沒 commit 只能 Discard，救不回；已經 commit 用 revert 加一筆反向 commit">
<rect class="box" x="250" y="12" width="220" height="40" rx="6" data-hl="1"/>
<text x="360" y="38" text-anchor="middle">commit 了沒？</text>
<path class="thin" d="M300 52 C 270 70, 200 66, 170 84" marker-end="url(#a-arrow-mute)"/>
<path class="thin" d="M420 52 C 450 70, 500 66, 530 84" marker-end="url(#a-arrow-mute)"/>
<rect class="zone" x="16" y="88" width="300" height="190" rx="6" data-hl="2"/>
<text x="166" y="114" text-anchor="middle">還沒 commit</text>
<rect class="zone" x="344" y="88" width="360" height="190" rx="6" data-hl="3-4"/>
<text x="524" y="114" text-anchor="middle">已經 commit</text>
<use class="local" xlink:href="#i-file" x="60" y="140" width="56" height="56" data-s="=1"/>
<text class="sub" x="88" y="214" text-anchor="middle">改壞的檔</text>
<g data-s="2">
<use class="mute" xlink:href="#i-file-x" x="60" y="140" width="56" height="56"/>
<path class="arrow bad" d="M122 168 H 204" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-trash" x="210" y="140" width="56" height="56"/>
<text class="bad" x="238" y="220" text-anchor="middle">救不回</text>
<text class="sub" x="166" y="258" text-anchor="middle">Discard Changes</text>
</g>
<path class="line" d="M390 190 H 486"/>
<path class="line" d="M486 190 H 610" data-s="4"/>
<circle class="node" cx="390" cy="190" r="10"/>
<text class="sub" x="390" y="222" text-anchor="middle">之前</text>
<circle class="node bad" cx="486" cy="190" r="10" data-hl="3"/>
<text class="sub bad" x="486" y="222" text-anchor="middle">壞掉的改動</text>
<g data-s="4">
<circle class="node ok" cx="610" cy="190" r="12"/>
<text class="sub ok" x="610" y="222" text-anchor="middle">Revert</text>
<path class="arrow ok flow" d="M604 176 C 590 146, 510 146, 492 174" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="548" y="140" text-anchor="middle">反向抵銷</text>
<text class="sub" x="524" y="258" text-anchor="middle">舊歷史不會被刪</text>
</g>
</svg>
<ol class="anim-steps">
<li>先問自己：改壞的東西 commit（存成一個版本）了沒？</li>
<li>還沒 commit：按 <b>Discard Changes</b>，改動直接消失，救不回。</li>
<li>已經 commit：歷史裡有一筆壞掉的 commit。</li>
<li><code>git revert</code> 多加一筆反向 commit 把它抵銷，舊歷史不會被刪。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Changes 裡按 Discard Changes 會跳確認框；已 commit 的在 Graph 按右鍵 Revert，再 Sync Changes">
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
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2" data-hl="5"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7" data-s="1-3"/>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="4">Sync Changes</text>
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Changes</text>
<g data-s="1-2">
<text class="v-dim" x="280" y="152" text-anchor="end">1</text>
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file-gh" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">site.gh</text>
<use class="v-icon-on" xlink:href="#i-undo" x="236" y="163" width="16" height="16"/>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
</g>
<text class="v-dim" x="58" y="212">⌄</text>
<text class="v-head" x="72" y="212">GRAPH</text>
<g data-s="4">
<circle class="v-node" cx="70" cy="234" r="5"/>
<line class="v-line" x1="70" y1="239" x2="70" y2="253"/>
<text x="86" y="238">Revert "壞掉的改動"</text>
<text class="v-dim" x="290" y="238" text-anchor="end">76ee3ed</text>
</g>
<g data-at="1:0,-24 2:0,-24 3:0,-24">
<rect class="v-row" x="50" y="247" width="246" height="22" data-hl="3"/>
<circle class="v-node" cx="70" cy="258" r="5"/>
<line class="v-line" x1="70" y1="263" x2="70" y2="277"/>
<text x="86" y="262">壞掉的改動</text>
<text class="v-dim" x="290" y="262" text-anchor="end">62583bc</text>
<circle class="v-node" cx="70" cy="282" r="5"/>
<text x="86" y="286">merge: 採用 b2 的…</text>
<text class="v-dim" x="290" y="286" text-anchor="end">63da4a2</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file-gh" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="60" height="8" rx="2"/>
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code" x="336" y="120" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="190" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=2">
<rect class="m-box" x="330" y="120" width="340" height="130" rx="6"/>
<use xlink:href="#i-warn" x="350" y="138" width="34" height="34" style="color:#9a6b34"/>
<rect class="v-code" x="396" y="144" width="240" height="9" rx="2"/>
<rect class="v-code" x="396" y="162" width="180" height="9" rx="2"/>
<rect class="g-btn2" x="420" y="210" width="110" height="26" rx="2"/>
<rect class="v-code" x="450" y="219" width="50" height="8" rx="2"/>
<rect class="v-btn" x="540" y="210" width="110" height="26" rx="2" data-hl="2"/>
<rect x="570" y="219" width="50" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
</g>
<g data-s="=3">
<rect class="m-box" x="150" y="240" width="160" height="96" rx="4"/>
<rect class="v-code" x="164" y="250" width="90" height="8" rx="2"/>
<rect class="m-sel" x="154" y="266" width="152" height="22" rx="3"/>
<text class="m-t" x="166" y="281">Revert</text>
<line class="m-sep" x1="158" y1="296" x2="302" y2="296"/>
<rect class="v-code" x="164" y="306" width="110" height="8" rx="2"/>
<rect class="v-code" x="164" y="322" width="70" height="8" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="244" cy="171" r="11"/></g>
<g data-s="=2"><circle class="v-click" cx="595" cy="223" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="200" cy="277" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-at="1:71,57 2:422,109 3:27,163 4:27,124">
<path class="v-cursor" transform="translate(173,114)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>還沒 commit：在 site.gh 上按 <b>Discard Changes</b> 圖示。</li>
<li>跳出確認框：按下去改動就消失、救不回，看清楚檔名再按。</li>
<li>已經 commit：在 <b>Graph</b> 右鍵選 <b>Revert</b>（選單名稱未驗證）。</li>
<li><b>Graph</b> 最上面多一筆 <code>Revert "壞掉的改動"</code>，舊的那筆還在。</li>
<li>按 <b>Sync Changes</b> 送上 GitHub。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>Discard Changes 確認框｜框「無法復原」</div>

<div class="shot-todo"><b>②</b>Graph 右鍵｜框 Revert</div>

<div class="shot-todo"><b>③</b>Claude Code /rewind 選單｜框還原範圍</div>

程式跑不動了，或 AI 改了一堆檔，你想回到改之前的樣子。先問自己一題：**改壞的東西 commit（存成一個版本）了沒？**

## 原因

改動已經寫進檔案裡。有 commit 過的版本都救得回來；從來沒 commit 過的內容，Git 沒有存，回不去。

## 解法

1. **還沒 commit**：在 Source Control 的 Changes 清單，滑鼠移到檔名上，按出現的 **Discard Changes** 圖示；會跳確認框，按下去改動就消失、救不回，看清楚檔名再按。
2. **已經 commit**：在 Source Control Graph（歷史圖）對那個壞掉的 commit 按右鍵找 **Revert**（選單名稱未驗證），或在終端機先用 `git log --oneline` 找它的代號（一串 7 碼英數字），再打下面的 `git revert`；Git 會多加一筆「反向」commit 把它抵銷，舊歷史不會被刪，已經 push 過也安全。
3. 再打一次 `git log --oneline`，最上面一行出現 `Revert "…"` 就表示成功，再按 **Sync Changes** 送上 GitHub。
4. 想把 commit 整個刪掉、或上面兩招都不對：不要自己動歷史，找人或請 AI 協助，並把 `git log --oneline` 的輸出貼給對方看。

```powershell
git log --oneline
git revert --no-edit <代號>
```

實測輸出（revert 最後一個 commit）：

```text
$ git revert --no-edit HEAD
[main 76ee3ed] Revert "壞掉的改動"

$ git log --oneline -3
76ee3ed Revert "壞掉的改動"
62583bc 壞掉的改動
63da4a2 merge: 採用 b2 的 site.gh
```

**AI 工具的 checkpoint、/rewind 不是 Git**：它們只在那個對話裡有效，用終端機指令改的檔不會還原，大約 30 天後會被清掉 [A2]。真正能回去的只有 commit。

## 預防

叫 AI 動手之前先 commit 一次，或開一條 [branch](git-branch.md) 讓它在支線上改。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [V4] VS Code：Source Control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [G28] Happy Git and GitHub for the useR — <https://happygitwithr.com/>（課程）
- [A2] Claude Code：Checkpointing — <https://code.claude.com/docs/en/checkpointing>（官方）
- [L4] 1117 AI 協作實戰教學大綱 — 本機草稿
