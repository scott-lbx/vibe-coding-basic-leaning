---
slug: git-index-lock
type: problem
title: "index.lock: File exists"
area: git
rhino: []
errors:
  - "index.lock': File exists."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo，手動留下 index.lock；紀錄 test-logs/git_repro_2026-11-29）"
verified_date: 2026-11-29
sources: [L1]
priority: P2
related: [proj-path, git-commit]
---

# index.lock: File exists

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Git 做事時先建 index.lock，做完刪掉；中斷後鎖檔留下，下個指令就失敗；刪掉鎖檔後重做成功">
<rect class="zone" x="16" y="16" width="280" height="270" rx="6"/>
<text x="156" y="42" text-anchor="middle">你的 repo</text>
<use class="local" xlink:href="#i-folder" x="36" y="74" width="96" height="96"/>
<text class="mono" x="84" y="194" text-anchor="middle">.git</text>
<g data-s="=1">
<use class="local" xlink:href="#i-lock" x="170" y="80" width="80" height="80"/>
<text class="mono local" x="210" y="194" text-anchor="middle">index.lock</text>
</g>
<text class="sub" x="210" y="125" text-anchor="middle" data-s="=2">鎖檔已刪</text>
<g data-s="3-4">
<use class="bad" xlink:href="#i-lock" x="170" y="80" width="80" height="80" data-hl="3"/>
<text class="mono bad" x="210" y="194" text-anchor="middle">index.lock</text>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-trash" x="178" y="88" width="64" height="64"/>
<text class="sub ok" x="210" y="194" text-anchor="middle">刪掉了</text>
</g>
<rect class="zone" x="320" y="16" width="384" height="270" rx="6"/>
<text x="512" y="42" text-anchor="middle">Git 指令</text>
<path class="arrow local flow" d="M470 110 H 262" marker-end="url(#a-arrow-local)" data-s="=1"/>
<path class="arrow bad" d="M470 110 H 262" marker-end="url(#a-arrow-bad)" data-s="=4"/>
<g data-s="=1">
<use class="local" xlink:href="#i-gear" x="480" y="70" width="64" height="64"/>
<text class="local" x="512" y="165" text-anchor="middle">Git 正在改</text>
<text class="sub" x="512" y="190" text-anchor="middle">先建鎖檔：別人先等</text>
</g>
<g data-s="=2">
<use class="ok" xlink:href="#i-ok" x="480" y="70" width="64" height="64"/>
<text class="ok" x="512" y="165" text-anchor="middle">做完了</text>
<text class="sub" x="512" y="190" text-anchor="middle">自動刪掉鎖檔</text>
</g>
<g data-s="=3">
<use class="bad" xlink:href="#i-warn" x="480" y="70" width="64" height="64"/>
<text class="bad" x="512" y="165" text-anchor="middle">被中斷</text>
<text class="sub" x="512" y="190" text-anchor="middle">鎖檔留了下來</text>
</g>
<g data-s="=4">
<use class="bad" xlink:href="#i-no" x="480" y="70" width="64" height="64"/>
<text class="mono bad" x="512" y="165" text-anchor="middle">File exists.</text>
<text class="sub" x="512" y="190" text-anchor="middle">下一個指令進不去</text>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-ok" x="480" y="70" width="64" height="64"/>
<text class="ok" x="512" y="165" text-anchor="middle">重做成功</text>
<text class="sub" x="512" y="190" text-anchor="middle">先關其他工具、刪鎖檔</text>
</g>
</svg>
<ol class="anim-steps">
<li>Git 做事時先建 <code>index.lock</code>：「我正在改，別人先等」。</li>
<li>做完就自動刪掉鎖檔。</li>
<li>上一次 Git 被中斷，鎖檔留了下來（未驗證）。</li>
<li>下一個指令看到鎖檔就停：<code>File exists.</code></li>
<li>關掉其他工具、刪掉 <code>index.lock</code>，重做就成功。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機：git pull 出現 index.lock File exists，刪掉 .git\index.lock 後重做成功">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-terminal" x="12" y="6" width="18" height="18"/>
<rect class="v-code" x="36" y="11" width="110" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="70">PS&gt;</text><text class="t" x="48" y="70">git pull</text>
<text class="t-err" x="20" y="90">fatal: Unable to create 'C:/.../你的repo/.git/index.lock': File exists.</text>
<rect x="12" y="76" width="506" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<text class="t" x="20" y="130">Another git process seems to be running in this repository, e.g.</text>
<text class="t" x="20" y="150">an editor opened by 'git commit'. Please make sure all processes</text>
<text class="t" x="20" y="170">are terminated then try again. If it still fails, a git process</text>
<text class="t" x="20" y="190">may have crashed in this repository earlier:</text>
<text class="t" x="20" y="210">remove the file manually to continue.</text>
<rect x="12" y="116" width="470" height="100" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="230">PS&gt;</text><text class="t" x="48" y="230">Remove-Item .git\index.lock</text>
</g>
<rect x="12" y="216" width="234" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="250">PS&gt;</text><text class="t" x="48" y="250">git pull</text>
<rect x="20" y="261" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="12" y="236" width="240" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-at="1:0,-60 2:0,-60 3:0,-40">
<text class="t-prompt" x="20" y="290">PS&gt;</text><rect class="t-caret" x="50" y="280" width="7" height="13"/>
</g>
<g data-at="1:405,-160 2:353,-80 3:131,-20">
<path class="v-cursor" transform="translate(115,246)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><code>git pull</code> 失敗：<code>…index.lock': File exists.</code></li>
<li>先關掉另一個 VS Code 視窗、跑到一半的 git、AI 工具，再試一次。</li>
<li>還是一樣：打 <code>Remove-Item .git\index.lock</code>。</li>
<li>重做 <code>git pull</code>；這次沒有錯誤就好了。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜操作中斷後｜框錯誤路徑</div>

commit、pull 或切 branch 時失敗，訊息如下（實測）：

```text
fatal: Unable to create 'C:/.../你的repo/.git/index.lock': File exists.

Another git process seems to be running in this repository, e.g.
an editor opened by 'git commit'. Please make sure all processes
are terminated then try again. If it still fails, a git process
may have crashed in this repository earlier:
remove the file manually to continue.
```

## 原因

Git 做事時會先建一個 `index.lock`（鎖檔，表示「我正在改，別人先等」），做完自動刪掉；上一次 Git 被中斷或當掉，這個檔就留了下來（未驗證）。也可能真的有另一個程式正在用這個 repo，雲端硬碟、OneDrive 的同步程式也會和 `.git` 互相鎖檔 [L1]。

## 解法

1. 先關掉可能正在用這個 repo 的東西：另一個 VS Code 視窗、終端機裡跑到一半的 git、正在動手的 AI 工具，等幾秒再重試一次。
2. 還是一樣：在 repo 資料夾的終端機打下面的指令，刪掉錯誤訊息裡那個 `index.lock`。
3. 重做剛剛失敗的操作；這次沒有錯誤就好了。
4. repo 放在雲端同步資料夾的話，搬到本機資料夾，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

```powershell
Remove-Item .git\index.lock
```

## 預防

不要同時用兩個工具對同一個 repo 下 Git 指令，例如 VS Code 按 Commit 的同時讓 AI 也在 commit。

## 來源

- [L1] Git 章草稿（雲端同步程式會和 `.git` 互相鎖檔）— 本機草稿
