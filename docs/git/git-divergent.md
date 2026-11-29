---
slug: git-divergent
type: problem
title: You have divergent branches
area: git
rhino: []
errors:
  - "You have divergent branches"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo，略過系統 gitconfig、未設 pull.rebase；紀錄 test-logs/git_repro_2026-11-29；照 Git for Windows 安裝預設 pull.rebase=false 時不會出現）"
verified_date: 2026-11-29
sources: [L1]
priority: P2
related: [git-rejected, git-conflict, git-setup]
---

# You have divergent branches

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="電腦和 GitHub 各多了對方沒有的 commit，設好合併方式後 pull 做出合併 commit，再送上 GitHub">
<rect class="zone" x="16" y="16" width="430" height="128" rx="6"/>
<text class="local" x="30" y="40">你的電腦</text>
<rect class="zone" x="16" y="158" width="430" height="128" rx="6"/>
<text class="remote" x="30" y="182">GitHub</text>
<path class="line" d="M100 84 H 180"/>
<path class="line" d="M180 84 H 260" data-s="2"/>
<circle class="node" cx="100" cy="84" r="10"/>
<circle class="node" cx="180" cy="84" r="10"/>
<circle class="node local" cx="260" cy="84" r="11" data-s="2" data-hl="2"/>
<text class="sub local" x="260" y="62" text-anchor="middle" data-s="2">你的 commit</text>
<g data-s="4">
<path class="thin" d="M180 84 C 210 118, 230 118, 260 118"/>
<circle class="node remote" cx="260" cy="118" r="9"/>
<path class="line" d="M271 84 H 350"/>
<path class="thin" d="M269 118 C 300 118, 320 90, 340 86"/>
<circle class="node ok" cx="350" cy="84" r="12"/>
<text class="sub ok" x="350" y="62" text-anchor="middle">合併</text>
</g>
<path class="line" d="M100 232 H 180"/>
<path class="line" d="M180 232 H 260" data-s="2"/>
<circle class="node" cx="100" cy="232" r="10"/>
<circle class="node" cx="180" cy="232" r="10"/>
<circle class="node remote" cx="260" cy="232" r="11" data-s="2" data-hl="2"/>
<text class="sub remote" x="260" y="210" text-anchor="middle" data-s="2">對方的 commit</text>
<g data-s="5">
<path class="line" d="M271 232 H 338"/>
<circle class="node ok" cx="350" cy="232" r="12"/>
<text class="sub ok" x="350" y="268" text-anchor="middle">和電腦一樣</text>
<path class="arrow ok flow" d="M366 92 C 410 130, 410 190, 368 222" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="404" y="162">push</text>
</g>
<rect class="zone" x="470" y="16" width="234" height="270" rx="6"/>
<text x="587" y="40" text-anchor="middle">git pull 的結果</text>
<g data-s="1-2">
<text x="587" y="150" text-anchor="middle" data-s="=1">兩邊歷史一樣</text>
<text x="587" y="140" text-anchor="middle" data-s="=2">各多了對方沒有的</text>
<text x="587" y="165" text-anchor="middle" data-s="=2">commit：分岔</text>
</g>
<g data-s="=3">
<use class="bad" xlink:href="#i-no" x="555" y="70" width="64" height="64"/>
<text class="bad" x="587" y="165" text-anchor="middle">pull 失敗</text>
<text class="sub" x="587" y="190" text-anchor="middle">沒設定怎麼合</text>
</g>
<g data-s="=4">
<use class="local" xlink:href="#i-gear" x="555" y="70" width="64" height="64"/>
<text class="mono local" x="587" y="165" text-anchor="middle">pull.rebase false</text>
<text class="sub" x="587" y="190" text-anchor="middle">自動做合併 commit</text>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-ok" x="555" y="70" width="64" height="64"/>
<text class="ok" x="587" y="165" text-anchor="middle">Sync Changes</text>
<text class="sub" x="587" y="190" text-anchor="middle">送上 GitHub</text>
</g>
</svg>
<ol class="anim-steps">
<li>一開始，你的電腦和 GitHub 的歷史一樣。</li>
<li>兩邊各多了對方沒有的 commit：歷史分岔了。</li>
<li><code>git pull</code> 失敗：這台 Git 沒設定 pull 時要怎麼合。</li>
<li>設 <code>pull.rebase false</code> 再 pull，自動做一個合併 commit。</li>
<li>按 <b>Sync Changes</b> 送上 GitHub，兩邊又一樣了。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：git pull 出現 divergent branches，設定 pull.rebase false 後再 pull 成功合併，最後 git push">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-terminal" x="12" y="6" width="18" height="18"/>
<rect class="v-code" x="36" y="11" width="110" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="70">PS&gt;</text><text class="t" x="48" y="70">git pull</text>
<text class="t-warn" x="20" y="90">hint: You have divergent branches and need to specify how to reconcile them.</text>
<text class="t-warn" x="20" y="110">hint:   git config pull.rebase false  # merge</text>
<text class="t-warn" x="20" y="130">hint:   git config pull.rebase true   # rebase</text>
<text class="t-warn" x="20" y="150">hint:   git config pull.ff only       # fast-forward only</text>
<text class="t-err" x="20" y="170">fatal: Need to specify how to reconcile divergent branches.</text>
<rect x="12" y="76" width="560" height="102" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="20" y="190">PS&gt;</text><text class="t" x="48" y="190">git config --global pull.rebase false</text>
</g>
<rect x="12" y="176" width="320" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="210">PS&gt;</text><text class="t" x="48" y="210">git pull</text>
<text class="t-ok" x="20" y="230">Merge made by the 'ort' strategy.</text>
</g>
<rect x="12" y="216" width="250" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="250">PS&gt;</text><text class="t" x="48" y="250">git push</text>
<rect x="20" y="261" width="260" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="20" y="281" width="200" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="12" y="236" width="110" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-at="1:0,-120 2:0,-100 3:0,-60">
<text class="t-prompt" x="20" y="310">PS&gt;</text><rect class="t-caret" x="50" y="300" width="7" height="13"/>
</g>
<g data-at="1:325,-80 2:200,-60 3:147,-20">
<path class="v-cursor" transform="translate(115,246)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git pull</code>：印出一段 <code>hint:</code>，最後一行 <code>fatal:</code>，失敗。</li>
<li>打 <code>git config --global pull.rebase false</code>。</li>
<li>再打 <code>git pull</code>，看到 <code>Merge made by …</code> 就合好了。</li>
<li>打 <code>git push</code>，送上 GitHub。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜pull 失敗｜框 hint 那幾行</div>

`git pull` 失敗，印出一段 `hint:`，關鍵字是 divergent branches（實測，節錄）：

```text
hint: You have divergent branches and need to specify how to reconcile them.
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
fatal: Need to specify how to reconcile divergent branches.
```

## 原因

你的電腦和 GitHub 各有一些對方沒有的 commit，兩邊分岔了，而這台電腦的 Git 沒設定 pull 時要用哪種方式合在一起。Git for Windows 裝好時預設是 `pull.rebase=false`（自動合併）[L1]，所以這個訊息比較常出在設定被改過、或用別的方式裝的 Git（未驗證）。

## 解法

1. 打下面第一行，設成「pull 時自動做一個合併 commit」，和 Git for Windows 的預設相同。
2. 再打 `git pull`；看到 `Merge made by the 'ort' strategy.` 就是合併好了（實測）；終端機若跳出黑底編輯畫面，見 [嚇人但不是錯](git-harmless.md)。
3. 出現 `CONFLICT`，照 [文字檔衝突](git-conflict.md) 處理；`.gh` 檔看 [.gh 衝突](git-conflict-gh.md)。
4. 合好之後按 **Sync Changes**（或 `git push`）送上 GitHub。

```powershell
git config --global pull.rebase false
git pull
git push
```

## 預防

開工前先 **Sync Changes**，收工前 commit 並 push，兩邊就不容易分岔。

## 來源

- [L1] Git 章草稿實測紀錄（Git for Windows 預設 `pull.rebase=false`）— 本機草稿
