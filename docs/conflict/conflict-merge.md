---
slug: conflict-merge
type: concept
title: "merge 衝突的處理（Merge Editor、merge --abort）"
area: conflict
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G65, V3]
priority: P1
related: [conflict-why, git-conflict, git-conflict-gh, git-merge, git-divergent]
---

# merge 衝突的處理（Merge Editor、merge --abort）

**merge 停在衝突時，選好要留的內容、add、commit 就完成；不想處理就 abort。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="merge 衝突的處理流程：merge 停住、status 看檔、選要留的內容、add、commit；或用 merge --abort 回到合併前">
<path class="line" d="M60 256 V 170"/>
<path class="line" d="M60 256 L 200 210"/>
<path class="line" d="M60 170 L 130 74" data-s="=5"/>
<path class="line" d="M200 210 L 130 74" data-s="=5"/>
<circle class="node" cx="60" cy="256" r="10"/>
<text class="mono" x="78" y="280">03d071e</text>
<circle class="node local" cx="60" cy="170" r="10" data-hl="6"/>
<text class="mono local" x="78" y="186">6540174 main</text>
<circle class="node remote" cx="200" cy="210" r="10"/>
<text class="mono remote" x="150" y="248">051c394 b1</text>
<g data-s="=5">
<circle class="node ok" cx="130" cy="74" r="12"/>
<text class="mono ok" x="150" y="66">be1b701</text>
<text class="sub ok" x="150" y="90">合併完成</text>
</g>
<text class="sub" x="24" y="40" data-s="1-4">合併停在一半</text>
<text class="sub" x="78" y="206" data-s="6">回到這裡</text>
<text x="492" y="30" text-anchor="middle">README.md</text>
<rect class="zone" x="280" y="40" width="424" height="196" rx="6" data-hl="2-3"/>
<text x="300" y="70"># 專案名稱</text>
<g data-s="1-2">
<text class="mono bad" x="300" y="96">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</text>
<text class="local" x="300" y="122">樓層數：8</text>
<text class="mono bad" x="300" y="148">=======</text>
<text class="remote" x="300" y="174">樓層數：4</text>
<text class="mono bad" x="300" y="200">&gt;&gt;&gt;&gt;&gt;&gt;&gt; b1</text>
</g>
<g data-s="3">
<text class="ok" x="300" y="96">樓層數：8</text>
<text x="300" y="148">結構：RC</text>
<text x="300" y="200">外牆：清水模</text>
</g>
<text class="sub ok" x="690" y="96" text-anchor="end" data-s="=3">留下 Current，記號刪光</text>
<text class="sub" x="690" y="96" text-anchor="end" data-s="6">衝突記號消失</text>
<text class="mono" x="492" y="266" text-anchor="middle" data-s="=1">git merge b1</text>
<text class="sub bad" x="492" y="290" text-anchor="middle" data-s="=1">CONFLICT：合併停在一半</text>
<text class="mono" x="492" y="266" text-anchor="middle" data-s="=2">git status</text>
<text class="sub bad" x="492" y="290" text-anchor="middle" data-s="=2">both modified:   README.md</text>
<text x="492" y="266" text-anchor="middle" data-s="=3">Accept Current Change</text>
<text class="sub" x="492" y="290" text-anchor="middle" data-s="=3">或在 Merge Editor 選好，按 Complete Merge</text>
<text class="mono" x="492" y="266" text-anchor="middle" data-s="=4">git add README.md</text>
<text class="sub ok" x="492" y="290" text-anchor="middle" data-s="=4">All conflicts fixed but you are still merging.</text>
<text class="mono" x="492" y="266" text-anchor="middle" data-s="=5">git commit -m "merge: 合併 b1，樓層數採 8"</text>
<text class="sub ok" x="492" y="290" text-anchor="middle" data-s="=5">[main be1b701]：合併完成</text>
<text class="mono" x="492" y="266" text-anchor="middle" data-s="6">git merge --abort</text>
<text class="sub" x="492" y="290" text-anchor="middle" data-s="6">放棄：回到合併前的 6540174</text>
</svg>
<ol class="anim-steps">
<li><code>git merge b1</code> 出現 <code>CONFLICT</code>：合併停在一半，等你處理。</li>
<li><code>git status</code> 看哪些檔衝突：標成 <code>both modified</code> 的就是。</li>
<li>選要留的內容，例如 <b>Accept Current Change</b> 留 8，三行記號消失。</li>
<li><code>git add</code>：告訴 Git 這個檔處理好了。</li>
<li><code>git commit</code>：多一筆合併 commit，兩條線接在一起。</li>
<li>想放棄：<code>git merge --abort</code>，回到合併前的樣子。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Open in Merge Editor 開三欄畫面，選 Current 的內容、按 Complete Merge、再按 Commit；放棄用 Command Palette 的 Git: Abort Merge">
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
<rect class="v-side" x="46.5" y="30" width="183.5" height="366"/>
<text class="v-head" x="58" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="56" y="62" width="164" height="30" rx="2"/>
<rect class="v-code" x="64" y="73" width="110" height="8" rx="2" data-s="1-4"/>
<text x="64" y="82" style="fill:#1f1f1f" data-s="=5">merge: 合併 b1，樓層數採 8</text>
<rect class="v-code" x="64" y="73" width="110" height="8" rx="2" data-s="6"/>
<rect class="v-btn" x="56" y="100" width="164" height="28" rx="2" data-hl="5"/>
<text class="v-btn-t" x="138" y="118" text-anchor="middle">✓ Commit</text>
<g data-s="1-3">
<text class="v-dim" x="56" y="152">⌄</text>
<text x="70" y="152" style="font-weight:700;font-size:11px">Merge Changes</text>
<rect class="v-row" x="50" y="160" width="176" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
</g>
<g data-s="4-5">
<text class="v-dim" x="56" y="152">⌄</text>
<text x="70" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<rect class="v-row" x="50" y="160" width="176" height="22" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
</g>
<g data-s="6">
<text class="v-dim" x="56" y="152">⌄</text>
<text x="70" y="152" style="font-weight:700;font-size:11px">Merge Changes</text>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
</g>
<rect class="v-bar" x="230" y="30" width="489.5" height="30"/>
<g data-s="=1">
<rect class="v-code" x="266" y="80" width="200" height="9" rx="2"/>
<rect class="v-code" x="266" y="100" width="150" height="9" rx="2"/>
<rect class="v-code" x="266" y="120" width="240" height="9" rx="2"/>
<rect class="m-box" x="120" y="172" width="200" height="76" rx="4"/>
<rect class="v-code" x="134" y="182" width="100" height="8" rx="2"/>
<rect class="m-sel" x="124" y="196" width="192" height="22" rx="3"/>
<text class="m-t" x="136" y="211">Open in Merge Editor</text>
<line class="m-sep" x1="128" y1="226" x2="312" y2="226"/>
<rect class="v-code" x="134" y="234" width="120" height="8" rx="2"/>
</g>
<g data-s="2-4">
<rect x="230" y="30" width="150" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="238" y="37" width="16" height="16"/>
<text x="260" y="50">README.md</text>
<rect class="v-bar" x="231" y="60" width="243" height="24"/>
<text x="240" y="77" style="font-weight:700">Incoming</text>
<rect class="v-code" x="306" y="69" width="60" height="8" rx="2"/>
<rect class="v-bar" x="476" y="60" width="243" height="24"/>
<text x="485" y="77" style="font-weight:700">Current</text>
<rect class="v-code" x="545" y="69" width="60" height="8" rx="2"/>
<line class="v-line" x1="475" y1="60" x2="475" y2="222"/>
<text class="v-dim" x="252" y="104" text-anchor="end">1</text><text x="262" y="104"># 專案名稱</text>
<rect class="v-input" x="262" y="111" width="10" height="10"/>
<rect class="v-code" x="278" y="112" width="60" height="8" rx="2"/>
<rect class="v-row-hl" x="232" y="124" width="242" height="20"/>
<text class="v-dim" x="252" y="139" text-anchor="end">2</text><text x="262" y="139">樓層數：4</text>
<text class="v-dim" x="497" y="104" text-anchor="end">1</text><text x="507" y="104"># 專案名稱</text>
<rect class="v-row" x="503" y="108" width="98" height="16" rx="2" data-hl="3"/>
<rect class="v-input" x="507" y="111" width="10" height="10"/>
<text x="508" y="121" style="font-size:11px" data-s="3">✓</text>
<rect class="v-code" x="523" y="112" width="60" height="8" rx="2"/>
<rect class="v-row-hl" x="477" y="124" width="242" height="20"/>
<text class="v-dim" x="497" y="139" text-anchor="end">2</text><text x="507" y="139">樓層數：8</text>
<rect class="v-bar" x="231" y="222" width="488" height="24"/>
<text x="240" y="239" style="font-weight:700">Result</text>
<text class="v-dim" x="252" y="266" text-anchor="end">1</text><text x="262" y="266"># 專案名稱</text>
<text class="v-dim" x="252" y="288" text-anchor="end">2</text>
<g data-s="=2">
<rect class="v-row-hl" x="232" y="275" width="486" height="20"/>
<rect class="v-code" x="262" y="281" width="120" height="8" rx="2"/>
</g>
<text x="262" y="288" data-s="3-4">樓層數：8</text>
<text class="v-dim" x="252" y="310" text-anchor="end">3</text>
<text class="v-dim" x="252" y="332" text-anchor="end">4</text><text x="262" y="332">結構：RC</text>
<text class="v-dim" x="252" y="354" text-anchor="end">5</text>
<rect class="v-btn" x="590" y="358" width="120" height="26" rx="2" data-hl="4"/>
<text class="v-btn-t" x="650" y="375" text-anchor="middle">Complete Merge</text>
</g>
<g data-s="5-6">
<rect class="v-code" x="266" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="266" y="100" width="160" height="9" rx="2"/>
<rect class="v-code" x="266" y="120" width="260" height="9" rx="2"/>
<rect class="v-code" x="266" y="140" width="190" height="9" rx="2"/>
</g>
<g data-s="6">
<rect class="m-box" x="200" y="40" width="330" height="96" rx="4"/>
<rect class="v-input" x="210" y="50" width="310" height="24" rx="2"/>
<text x="218" y="67" style="fill:#1f1f1f">&gt;</text>
<rect class="m-sel" x="206" y="82" width="318" height="24" rx="3" data-hl="6"/>
<text class="m-t" x="218" y="99">Git: Abort Merge</text>
<rect class="v-code" x="218" y="116" width="150" height="8" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="200" cy="207" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="512" cy="116" r="11"/></g>
<g data-s="=4"><circle class="v-click" cx="650" cy="371" r="13"/></g>
<g data-s="=5"><circle class="v-click" cx="138" cy="114" r="14"/></g>
<g data-s="=6"><circle class="v-click" cx="360" cy="94" r="12"/></g>
<g data-at="1:-160,113 2:-60,140 3:152,22 4:290,277 5:-222,20">
<path class="v-cursor" transform="translate(360,94)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>Merge Changes</b> 裡的 README.md 按右鍵，選 <b>Open in Merge Editor</b>。</li>
<li>三欄畫面：左 <b>Incoming</b>（b1 的 4）、右 <b>Current</b>（main 的 8）、下 <b>Result</b>。</li>
<li>用 <b>Current</b> 欄衝突旁的控制項選它（未驗證），<b>Result</b> 變成 8。</li>
<li>按 <b>Complete Merge</b>：這個檔移到 <b>Staged Changes</b>，畫面關閉。</li>
<li>訊息框打說明、按 <b>Commit</b>：合併完成。</li>
<li>想放棄（還沒 Commit 前）：在 <b>Command Palette</b>（<code>Ctrl+Shift+P</code>，打指令名稱的輸入列）執行 <b>Git: Abort Merge</b>。</li>
</ol>
</div>
</figure>

## 說明

| 步驟 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 1 開始合併 | 見[合併分支](../branch/git-merge.md)；`git pull`（或 **Sync Changes**）衝突時，後面步驟相同 | `git merge b1` 或 `git pull` | `CONFLICT (content): Merge conflict in README.md`，合併停在一半；pull 的記號最後一行是代號，例如 `>>>>>>> 22a6b4d…` |
| 2 看哪些檔衝突 | **Source Control** 面板的 **Merge Changes** 區 | `git status` | `Unmerged paths:` 底下的 `both modified:   README.md` |
| 3 讀衝突記號 | 打開衝突檔：`<<<<<<< HEAD` 到 `=======` 是 Current（目前的 branch），`=======` 到 `>>>>>>>` 是 Incoming（要合進來的 b1）[V3] | 用編輯器打開 README.md | 三行記號夾著兩邊的內容，範例見[文字檔衝突](git-conflict.md)；rebase 時 Current、Incoming 相反，見[rebase 衝突的處理](conflict-rebase.md) |
| 4 選要留的內容 | 打開檔案，按 **Accept Current Change**／**Accept Incoming Change**／**Accept Both Changes**；或按 **Resolve in Merge Editor**（右鍵選單是 **Open in Merge Editor**），在 **Result** 欄確認後按 **Complete Merge** | 用編輯器手改，三行記號刪光 | 記號消失 |
| 5 標成處理好了 | **Complete Merge** 會自動 stage（放進準備區）；用 Accept 按鈕的話，檔名旁按 `+` | `git add README.md` | `All conflicts fixed but you are still merging.` |
| 6 完成合併 | 訊息框打說明，按 **Commit** | `git commit -m "merge: 合併 b1，樓層數採 8"` | `[main be1b701] merge: 合併 b1，樓層數採 8` |
| 想放棄 | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）執行 **Git: Abort Merge** | `git merge --abort`（pull 衝突也用它，實測） | 沒有輸出；`git status` 顯示 `nothing to commit, working tree clean` |

Current 是目前的 branch（HEAD），Incoming 是要合進來的 [V3]。**Complete Merge** 只處理一個檔，全部處理完才 **Commit** [V3]。

!!! warning "小心 abort"
    `git merge --abort` 會丟掉已選好的內容，要留的先複製 [G65][V3]；沒 commit 的修改不一定救得回，先 commit 再 merge。

實測輸出（節錄）：

```text
$ git merge b1
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.

$ git merge --abort
$ git status
On branch main
nothing to commit, working tree clean

…
$ git add README.md
$ git status
On branch main
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

$ git commit -m "merge: 合併 b1，樓層數採 8"
[main be1b701] merge: 合併 b1，樓層數採 8
```

## 常見狀況

- [文字檔衝突（<<<<<<< 與 =======）](git-conflict.md)
- [.gh 檔衝突（Cannot merge binary files）](git-conflict-gh.md)
- [分岔的 branch（divergent branches）](../github/git-divergent.md)
- [衝突的成因（CONFLICT）](conflict-why.md)

## 來源

- [G65] git-merge（--abort 與 HOW TO RESOLVE CONFLICTS 一節）— <https://git-scm.com/docs/git-merge>（官方）
- [V3] VS Code：Resolve merge conflicts — <https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts>（官方）
