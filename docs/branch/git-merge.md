---
slug: git-merge
type: concept
title: "合併分支（merge）"
area: branch
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G65, V20]
priority: P1
related: [git-branch, git-commit, conflict-merge, git-conflict, git-stash, git-cherry-pick]
---

# 合併分支（merge）

**先切到要接收的 branch，再 git merge，把另一條的 commit 接進來。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="merge 的兩種結果：main 沒有新 commit 時直接前進；兩邊都有新 commit 時多一筆合併 commit；同一行都改就衝突">
<rect class="zone" x="16" y="40" width="334" height="190" rx="6" data-hl="1-2"/>
<text x="183" y="30" text-anchor="middle">直接前進（fast-forward）</text>
<rect class="zone" x="370" y="40" width="334" height="190" rx="6" data-hl="3-5"/>
<text x="537" y="30" text-anchor="middle">兩邊都有新 commit</text>
<path class="line" d="M70 130 H 230"/>
<circle class="node" cx="70" cy="130" r="10"/>
<text class="sub" x="70" y="160" text-anchor="middle">初始版本</text>
<circle class="node" cx="230" cy="130" r="10"/>
<text class="sub" x="230" y="160" text-anchor="middle">加入筆記</text>
<text class="mono" x="230" y="188" text-anchor="middle">ai-try</text>
<text class="mono local" x="230" y="104" text-anchor="middle" data-at="1:-160,0">main</text>
<path class="arrow ok flow" d="M96 80 H 204" marker-end="url(#a-arrow-ok)" data-s="=2"/>
<text class="sub ok" x="183" y="216" text-anchor="middle" data-s="2">main 直接前進，不多 commit</text>
<path class="line" d="M400 100 H 510"/>
<path class="line" d="M400 100 C 430 100, 450 180, 520 180"/>
<path class="line" d="M510 100 H 650" data-s="4"/>
<path class="line" d="M520 180 C 590 180, 620 100, 650 100" data-s="4"/>
<circle class="node" cx="400" cy="100" r="10"/>
<text class="mono local" x="400" y="76" text-anchor="middle">main</text>
<circle class="node" cx="510" cy="100" r="10"/>
<text class="sub" x="510" y="76" text-anchor="middle">主線修正</text>
<circle class="node" cx="520" cy="180" r="10"/>
<text class="sub" x="520" y="212" text-anchor="middle">調整版面</text>
<text class="mono" x="430" y="212" text-anchor="middle">layout</text>
<text class="sub" x="620" y="150" text-anchor="middle" data-s="=3">不能直接前進</text>
<g data-s="=4">
<circle class="node ok" cx="650" cy="100" r="12"/>
<text class="sub ok" x="650" y="76" text-anchor="middle">合併 commit</text>
</g>
<g data-s="=5">
<circle class="node bad" cx="650" cy="100" r="12"/>
<text class="sub bad" x="650" y="76" text-anchor="middle">CONFLICT</text>
</g>
<text class="mono" x="360" y="258" text-anchor="middle" data-s="=1">git switch main</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=1">先切到要接收的那條</text>
<text class="mono ok" x="360" y="258" text-anchor="middle" data-s="=2">git merge ai-try</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=2">Fast-forward：只移動 main 的位置</text>
<text x="360" y="258" text-anchor="middle" data-s="=3">main 和 layout 各有新的 commit</text>
<text class="mono ok" x="360" y="258" text-anchor="middle" data-s="=4">git merge --no-edit layout</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=4">Merge made by the 'ort' strategy.</text>
<text class="mono bad" x="360" y="258" text-anchor="middle" data-s="=5">CONFLICT (content): Merge conflict in README.md</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=5">git merge --abort 回到合併前</text>
</svg>
<ol class="anim-steps">
<li>ai-try 多了一筆「加入筆記」；先 <code>git switch main</code> 切到要接收的那條。</li>
<li><code>git merge ai-try</code>：main 沒有新 commit，直接前進，不多一筆。</li>
<li>換個情況：main 和 layout 各有新的 commit，不能直接前進。</li>
<li><code>git merge --no-edit layout</code>：多一筆合併 commit，兩條線接起來。</li>
<li>兩邊改了同一行就會衝突；不想處理先用 <code>git merge --abort</code> 退回。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：確認狀態列在 main，Command Palette 打 Git: Merge...，選 ai-try，Graph 多一筆 commit">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="580" y="11" width="40" height="9" rx="2"/>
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
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<text class="v-dim" x="58" y="294">⌄</text>
<text class="v-head" x="72" y="294">GRAPH</text>
<g data-s="4">
<rect class="v-row" x="50" y="306" width="246" height="22" data-hl="4"/>
<circle class="v-node" cx="70" cy="317" r="5"/>
<line class="v-line" x1="70" y1="322" x2="70" y2="336"/>
<text x="86" y="321">加入筆記</text>
<text class="v-dim" x="280" y="321" text-anchor="end">4b2da5f</text>
</g>
<g data-at="1:0,-24 2:0,-24 3:0,-24">
<circle class="v-node" cx="70" cy="341" r="5"/>
<text x="86" y="345">初始版本</text>
<text class="v-dim" x="280" y="345" text-anchor="end">3e193f9</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="60" height="8" rx="2"/>
<rect class="v-code" x="336" y="180" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="200" width="160" height="9" rx="2"/>
<rect class="v-code" x="336" y="220" width="260" height="9" rx="2"/>
<rect class="v-code2" x="336" y="240" width="120" height="9" rx="2"/>
<rect class="v-code" x="336" y="260" width="190" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="6" y="399" width="76" height="18" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=2">
<rect class="m-box" x="200" y="36" width="320" height="118" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2" data-hl="2"/>
<text x="216" y="61" style="fill:#1f1f1f">&gt;Git: Merge</text>
<line class="v-caret" x1="306" y1="49" x2="306" y2="64"/>
<rect class="m-sel" x="204" y="74" width="312" height="22" rx="3"/>
<text class="m-t" x="216" y="89">Git: Merge...</text>
<rect class="v-code" x="216" y="106" width="150" height="8" rx="2"/>
<rect class="v-code" x="216" y="128" width="120" height="8" rx="2"/>
</g>
<g data-s="=3">
<rect class="m-box" x="200" y="36" width="320" height="96" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2"/>
<rect class="v-code" x="216" y="52" width="140" height="8" rx="2"/>
<rect class="m-sel" x="204" y="74" width="312" height="22" rx="3" data-hl="3"/>
<text class="m-t" x="216" y="89">ai-try</text>
<rect class="v-code" x="216" y="106" width="90" height="8" rx="2"/>
</g>
<g data-s="=3"><circle class="v-click" cx="300" cy="85" r="12"/></g>
<g data-at="1:-104,84 2:150,-231 3:150,-231">
<path class="v-cursor" transform="translate(150,321)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>左下角狀態列要顯示 <code>main</code>；不是的話點它切過去。</li>
<li>開 <b>Command Palette</b>（<code>Ctrl+Shift+P</code>，打指令名稱的輸入列），打 <b>Git: Merge...</b> 後按 Enter。</li>
<li>清單列出其他 branch，選要接進來的 <code>ai-try</code>。</li>
<li><b>Graph</b> 最上面多了「加入筆記」：main 直接前進到這一筆。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 先切到要接收的那條 | 點左下角狀態列，選 `main` | `git switch main` | `Switched to branch 'main'` |
| main 沒有新 commit | **Command Palette**（`Ctrl+Shift+P`）打 **Git: Merge...**，選 branch | `git merge ai-try` | `Fast-forward`，main 直接前進，不多一筆 commit |
| 兩邊都有新 commit | 同上 | `git merge --no-edit layout` | `Merge made by the 'ort' strategy.`，多一筆 `Merge branch 'layout'` |
| 每次都要留合併 commit | — | `git merge --no-ff --no-edit small` | 能直接前進也多一筆合併 commit |
| 衝突了，先不處理 | — | `git merge --abort` | 回到合併前，`git status --short` 沒有輸出 |

fast-forward（直接前進）只移動 main 的位置；兩邊都有新 commit，才多一筆合併 commit（接起兩條線的 commit）[G65]。少了 `--no-edit`，Git 會開編輯器讓你改合併訊息 [G65]。

實測輸出（節錄）：

```text
$ git merge ai-try
Updating 3e193f9..4b2da5f
Fast-forward
 notes.txt | 1 +
…
$ git merge --no-edit layout
Merge made by the 'ort' strategy.
…
$ git log --oneline --graph
*   7788317 Merge branch 'layout'
|\
| * 76e7774 調整版面
* | 008b787 主線修正
|/
* 4b2da5f 加入筆記
* 3e193f9 初始版本

$ git merge clash
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
$ git merge --abort
```

## 常見狀況

- [merge 衝突的處理（Merge Editor、merge --abort）](../conflict/conflict-merge.md)
- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)
- [分支（branch）](git-branch.md)
- [暫存修改（stash）](git-stash.md)（有沒 commit 的修改、切不過去時）

## 來源

- [G65] git-merge — <https://git-scm.com/docs/git-merge>（官方）
- [V20] VS Code：Git branches and worktrees in VS Code — <https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees>（官方）
