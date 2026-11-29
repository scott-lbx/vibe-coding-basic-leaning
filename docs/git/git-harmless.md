---
slug: git-harmless
type: problem
title: 嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器
area: git
rhino: []
errors:
  - "LF will be replaced by CRLF the next time Git touches it"
  - '"\345\261\213\351\240\202_final.gh"'
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-setup, git-conflict, win-encoding]
---

# 嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="三種嚇人畫面：CRLF 警告、中文檔名變成數字、黑底 Vim 編輯器，都不是錯誤">
<rect class="zone" x="16" y="16" width="220" height="270" rx="6" data-hl="1"/>
<text x="126" y="42" text-anchor="middle">CRLF 警告</text>
<use class="mute" xlink:href="#i-warn" x="94" y="56" width="64" height="64"/>
<text class="mono" x="126" y="145" text-anchor="middle">LF → CRLF</text>
<g data-s="1">
<text class="sub" x="126" y="175" text-anchor="middle">換行符號不同</text>
<text class="sub" x="126" y="195" text-anchor="middle">Git 自動轉換</text>
<use class="ok" xlink:href="#i-ok" x="110" y="210" width="32" height="32"/>
<text class="ok" x="126" y="266" text-anchor="middle">不用處理</text>
</g>
<rect class="zone" x="250" y="16" width="220" height="270" rx="6" data-hl="2-3"/>
<text x="360" y="42" text-anchor="middle">檔名變碼</text>
<use class="local" xlink:href="#i-file-gh" x="328" y="56" width="64" height="64"/>
<text class="mono bad" x="360" y="145" text-anchor="middle" data-s="1-2">\345\261\213…</text>
<text class="mono ok" x="360" y="145" text-anchor="middle" data-s="3">屋頂_final.gh</text>
<g data-s="2">
<text class="sub" x="360" y="175" text-anchor="middle">中文檔名被轉成</text>
<text class="sub" x="360" y="195" text-anchor="middle">編碼數字顯示</text>
</g>
<g data-s="3">
<use class="ok" xlink:href="#i-ok" x="344" y="210" width="32" height="32"/>
<text class="ok" x="360" y="266" text-anchor="middle">顯示中文</text>
</g>
<rect class="zone" x="484" y="16" width="220" height="270" rx="6" data-hl="4-5"/>
<text x="594" y="42" text-anchor="middle">黑底編輯器</text>
<use class="mute" xlink:href="#i-terminal" x="562" y="56" width="64" height="64"/>
<text class="mono" x="594" y="145" text-anchor="middle">Merge branch …</text>
<g data-s="4">
<text class="sub" x="594" y="175" text-anchor="middle">Git 開了 Vim</text>
<text class="sub" x="594" y="195" text-anchor="middle">要你確認合併訊息</text>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-ok" x="578" y="210" width="32" height="32"/>
<text class="mono ok" x="594" y="266" text-anchor="middle">:wq</text>
</g>
</svg>
<ol class="anim-steps">
<li>CRLF 警告：兩邊換行符號不同，Git 自動轉換並提醒你，不用處理。</li>
<li>檔名變成數字：中文檔名被 Git 預設轉成編碼顯示，檔案沒壞。</li>
<li>設 <code>core.quotepath false</code>，就會顯示 <code>屋頂_final.gh</code>。</li>
<li>黑底畫面是 Git 開了 Vim，要你確認合併訊息（未驗證）。</li>
<li>打 <code>:wq</code> 存好離開（未驗證）；三種都不是錯，檔案沒壞。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機：git add 出現 CRLF 警告；git status 的中文檔名變數字，設 core.quotepath 後正常；pull 後進入 Vim，打 :wq 離開">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-terminal" x="12" y="6" width="18" height="18"/>
<rect class="v-code" x="36" y="11" width="110" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="70">PS&gt;</text><text class="t" x="48" y="70">git add a.txt</text>
<text class="t-warn" x="20" y="90">warning: in the working copy of 'a.txt', LF will be replaced by CRLF the next time Git touches it</text>
<rect x="12" y="76" width="696" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="20" y="110">PS&gt;</text><text class="t" x="48" y="110">git status</text>
<rect x="20" y="121" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="20" y="150">"\345\261\213\351\240\202_final.gh"</text>
</g>
<rect x="12" y="136" width="266" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="170">PS&gt;</text><text class="t" x="48" y="170">git config --global core.quotepath false</text>
</g>
<rect x="12" y="156" width="322" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="190">PS&gt;</text><text class="t" x="48" y="190">git status</text>
<rect x="20" y="201" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="20" y="230">屋頂_final.gh</text>
</g>
<rect x="12" y="216" width="118" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-s="5">
<text class="t-prompt" x="20" y="250">PS&gt;</text><text class="t" x="48" y="250">git pull</text>
</g>
<g data-s="7">
<rect x="20" y="261" width="240" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t-prompt" x="20" y="290">PS&gt;</text><text class="t" x="48" y="290">git config --global core.editor "code --wait"</text>
</g>
<rect x="12" y="276" width="358" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="7"/>
<g data-at="1:0,-200 2:0,-140 3:0,-120 4:0,-60 5:0,-60 6:0,-60">
<text class="t-prompt" x="20" y="310">PS&gt;</text><rect class="t-caret" x="50" y="300" width="7" height="13"/>
</g>
<g data-s="5-6">
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t" x="20" y="60">Merge branch …</text>
<rect x="12" y="46" width="118" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<rect x="20" y="91" width="300" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="20" y="111" width="260" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="20" y="131" width="180" height="9" rx="2" style="fill:#3a3a3a"/>
<rect class="t-caret" x="125" y="48" width="7" height="13" data-s="=5"/>
<text class="t" x="20" y="405" data-s="=6">:wq</text>
<rect class="t-caret" x="44" y="395" width="7" height="13" data-s="=6"/>
</g>
<g data-at="1:-40,-192 2:-90,-140 3:-34,-120 4:-240,-60 5:-245,-230 6:-320,106">
<path class="v-cursor" transform="translate(370,286)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><code>git add</code> 出現 CRLF 警告：不用處理，照常 commit。</li>
<li><code>git status</code> 裡的中文檔名變成一串數字。</li>
<li>打 <code>git config --global core.quotepath false</code>。</li>
<li>再打 <code>git status</code>，顯示 <code>屋頂_final.gh</code>。</li>
<li>pull 之後變成黑底的 Vim，第一行是 <code>Merge branch …</code>（未驗證）。</li>
<li>按 <code>Esc</code>，打 <code>:wq</code>，按 <code>Enter</code>，存好離開（未驗證）。</li>
<li>設 <code>core.editor "code --wait"</code>，以後改用 VS Code（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜git add｜框 LF will be replaced</div>

<div class="shot-todo"><b>②</b>merge 後的 Vim｜框第一行與狀態列</div>

下面三種都不是錯誤，檔案沒有壞：

```text
warning: in the working copy of 'a.txt', LF will be replaced by CRLF the next time Git touches it
```

```text
"\345\261\213\351\240\202_final.gh"
```

第三種：merge 或 pull 之後，終端機突然變成黑底的文字編輯畫面，第一行是 `Merge branch …`，不知道怎麼離開（未驗證）。

## 原因

Windows 和 Mac／Linux 的換行符號（每行結尾看不見的字元）不同，Git 會自動轉換並提醒你；中文檔名被 Git 預設轉成編碼數字顯示。黑底畫面是 Git 開了 Vim（一種終端機裡的編輯器），要你確認合併訊息（未驗證）。

## 解法

1. **CRLF 警告**：不用處理，照常 commit。
2. **檔名變成一串數字**：打下面第一行，之後 `git status` 就會顯示 `屋頂_final.gh` 這樣的中文檔名。
3. **卡在 Vim**：按一下 `Esc`，打 `:wq`（冒號、w、q），再按 `Enter`，就會存好合併訊息離開（未驗證）。
4. **以後不想再進 Vim**：打下面第二行，改用 VS Code 當 Git 的編輯器（未驗證）。

```powershell
git config --global core.quotepath false
git config --global core.editor "code --wait"
```

## 預防

裝 Git 時把編輯器選成 VS Code，並先設 `core.quotepath false`，見 [裝好 Git 先設](git-setup.md)。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash；Vim 段未實測）— 本機草稿
