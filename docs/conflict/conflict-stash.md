---
slug: conflict-stash
type: concept
title: "stash 的衝突（stash pop）"
area: conflict
rhino: []
errors:
  - "The stash entry is kept in case you need it again."
  - "error: Your local changes to the following files would be overwritten by merge:"
  - "CONFLICT (content): Merge conflict in"
errors_when: "stash pop 時"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G66, V3, V20, V26]
priority: P1
related: [git-stash, git-conflict, conflict-why, git-restore]
---

# stash 的衝突（stash pop）

**stash pop 有衝突時，stash 不會被刪；解完確認後要自己 drop。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="stash pop 和新的 commit 改到同一行，檔案出現衝突記號，stash 留在清單裡；解完後手動 drop">
<rect class="zone" x="16" y="16" width="430" height="270" rx="6"/>
<rect class="zone" x="458" y="16" width="254" height="270" rx="6"/>
<text x="36" y="44">工作資料夾</text>
<text x="585" y="44" text-anchor="middle">stash 清單</text>
<rect class="box" x="40" y="60" width="380" height="200" rx="6" data-hl="2-3"/>
<text class="sub" x="56" y="82">README.md</text>
<g data-s="=1">
<text class="big" x="230" y="160" text-anchor="middle">樓層數：8</text>
<text class="sub" x="230" y="190" text-anchor="middle">最新的 commit「改成 8 層」</text>
</g>
<g data-s="2-4">
<text class="mono bad" x="64" y="110">&lt;&lt;&lt;&lt;&lt;&lt;&lt; Updated upstream</text>
<text x="64" y="138">樓層數：8</text>
<text class="mono bad" x="64" y="166">=======</text>
<text class="local" x="64" y="194">樓層數：6</text>
<text class="mono bad" x="64" y="222">&gt;&gt;&gt;&gt;&gt;&gt;&gt; Stashed changes</text>
</g>
<g data-s="3-4">
<text class="sub" x="404" y="138" text-anchor="end">Current：目前的</text>
<text class="sub local" x="404" y="194" text-anchor="end">Incoming：stash 裡的</text>
</g>
<g data-s="=5">
<text class="big local" x="230" y="160" text-anchor="middle">樓層數：6</text>
<text class="mono ok" x="230" y="196" text-anchor="middle">git add README.md</text>
<text class="sub" x="230" y="222" text-anchor="middle">或 git restore --staged README.md</text>
</g>
<g data-s="1-5">
<rect class="box local" x="478" y="70" width="214" height="60" rx="6" data-hl="4"/>
<text class="mono local" x="585" y="96" text-anchor="middle">stash@{0}</text>
<text class="sub" x="585" y="118" text-anchor="middle">樓層數：6 的修改</text>
</g>
<g data-s="=2">
<path class="arrow local flow" d="M476 110 C 450 130, 440 150, 424 160" marker-end="url(#a-arrow-local)"/>
<text class="mono" x="585" y="170" text-anchor="middle">git stash pop</text>
<text class="bad" x="585" y="200" text-anchor="middle">CONFLICT</text>
</g>
<g data-s="=4">
<text class="mono" x="585" y="170" text-anchor="middle">git stash list</text>
<text class="ok" x="585" y="200" text-anchor="middle">還在，沒被刪</text>
</g>
<g data-s="6">
<use class="mute" xlink:href="#i-trash" x="561" y="70" width="48" height="48"/>
<text class="mono" x="585" y="160" text-anchor="middle">git stash drop</text>
<text class="ok" x="585" y="190" text-anchor="middle">清單空了</text>
<text class="big local" x="230" y="160" text-anchor="middle">樓層數：6</text>
<text class="sub ok" x="230" y="196" text-anchor="middle">修改留在工作資料夾</text>
</g>
</svg>
<ol class="anim-steps">
<li>「樓層數：6」的修改 stash 起來後，又 commit 了「改成 8 層」。</li>
<li><code>git stash pop</code>：同一行兩邊都改了，README.md 出現衝突記號。</li>
<li>上半 <code>Updated upstream</code> 是目前的 8，下半 <code>Stashed changes</code> 是 stash 裡的 6。</li>
<li>pop 失敗，stash 不會被刪：<code>git stash list</code> 還看得到。</li>
<li>留下 6、存檔，<code>git add</code>（或 <code>git restore --staged</code>）標成解完。</li>
<li>確認檔案沒問題，<code>git stash drop</code> 刪掉那筆 stash。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Command Palette 執行 Git: Pop Latest Stash，衝突檔按 Accept Incoming Change，按加號 stage，再在終端機 git stash list 與 git stash drop">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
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
<rect class="v-code" x="64" y="73" width="110" height="8" rx="2"/>
<rect class="v-btn" x="56" y="100" width="164" height="28" rx="2"/>
<rect x="108" y="110" width="60" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<g data-s="2-3">
<text class="v-dim" x="56" y="152">⌄</text>
<rect class="v-code" x="70" y="145" width="90" height="8" rx="2"/>
<rect class="v-row" x="50" y="160" width="176" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
<text x="204" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=3">+</text>
</g>
<g data-s="4">
<text class="v-dim" x="56" y="152">⌄</text>
<text x="70" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
<text class="v-m" x="214" y="175" text-anchor="end">M</text>
</g>
<rect class="v-bar" x="230" y="30" width="489.5" height="30"/>
<rect x="230" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="238" y="37" width="16" height="16"/>
<text x="260" y="50">README.md</text>
<g data-s="=1">
<text class="v-dim" x="252" y="100" text-anchor="end">1</text><text x="266" y="100">樓層數：8</text>
</g>
<g data-s="=2">
<text class="v-dim" x="266" y="80" style="font-size:11px" data-hl="2">Accept Current Change | Accept Incoming Change | Accept Both Changes</text>
<rect x="231" y="86" width="488" height="20" style="fill:#cfe5d5"/>
<rect x="231" y="106" width="488" height="20" style="fill:#eaf4ed"/>
<rect x="231" y="146" width="488" height="20" style="fill:#e6eef7"/>
<rect x="231" y="166" width="488" height="20" style="fill:#d3e0ef"/>
<text class="v-dim" x="252" y="100" text-anchor="end">1</text><text x="266" y="100">&lt;&lt;&lt;&lt;&lt;&lt;&lt; Updated upstream</text>
<text class="v-dim" x="252" y="120" text-anchor="end">2</text><text x="266" y="120">樓層數：8</text>
<text class="v-dim" x="252" y="140" text-anchor="end">3</text><text x="266" y="140">=======</text>
<text class="v-dim" x="252" y="160" text-anchor="end">4</text><text x="266" y="160">樓層數：6</text>
<text class="v-dim" x="252" y="180" text-anchor="end">5</text><text x="266" y="180">&gt;&gt;&gt;&gt;&gt;&gt;&gt; Stashed changes</text>
</g>
<g data-s="3">
<rect class="v-row" x="231" y="86" width="488" height="20" data-hl="3"/>
<text class="v-dim" x="252" y="100" text-anchor="end">1</text><text x="266" y="100">樓層數：6</text>
</g>
<rect class="t-bg" x="231" y="230" width="488" height="166"/>
<g data-s="5">
<text class="t-prompt" x="242" y="256">PS&gt;</text><text class="t" x="272" y="256">git stash list</text>
<text class="t" x="242" y="276">stash@{0}: WIP on main: 2e9e26d 初始版本</text>
</g>
<rect x="236" y="262" width="300" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<g data-s="6">
<text class="t-prompt" x="242" y="306">PS&gt;</text><text class="t" x="272" y="306">git stash drop</text>
<text class="t-ok" x="242" y="326">Dropped refs/stash@{0} (804e00dc…)</text>
<text class="t-prompt" x="242" y="346">PS&gt;</text><text class="t" x="272" y="346">git stash list</text>
</g>
<rect x="236" y="312" width="260" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="6"/>
<g data-s="=1">
<rect class="m-box" x="250" y="36" width="420" height="64" rx="6"/>
<rect class="v-input" x="260" y="44" width="400" height="22" rx="2"/>
<text x="268" y="59">&gt;Git: Pop Latest Stash</text>
<rect class="m-sel" x="256" y="70" width="408" height="24" rx="3"/>
<text class="m-t" x="268" y="86">Git: Pop Latest Stash</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="360" cy="82" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="480" cy="76" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="204" cy="171" r="12"/></g>
<g data-at="1:-20,-224 2:100,-230 3:-176,-135 4:-176,-135 5:-30,-50">
<path class="v-cursor" transform="translate(380,306)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>開 <b>Command Palette</b>（<code>Ctrl+Shift+P</code>，打指令名稱的輸入列），選 <b>Git: Pop Latest Stash</b>。</li>
<li>README.md 有衝突，上半是目前的 8、下半是 stash 的 6：按 <b>Accept Incoming Change</b>。</li>
<li>只剩「樓層數：6」。存檔，在檔名旁按 <code>+</code>（<b>Stage Changes</b>）。</li>
<li>README.md 移到 <b>Staged Changes</b>：衝突解完了，不必另做合併 commit。</li>
<li>終端機打 <code>git stash list</code>：那筆 stash 還在。</li>
<li>確認檔案沒問題，打 <code>git stash drop</code>，再看一次清單已經空了。</li>
</ol>
</div>
</figure>

## 說明

stash（暫存還沒 commit 的修改）pop 時有衝突，stash 會留在清單裡 [G66]。解完不用合併 commit，確認後自己 drop [V3]。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 把 stash 拿回來 | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）執行 **Git: Pop Latest Stash** [V20] | `git stash pop` | 有衝突時：`CONFLICT (content): Merge conflict in README.md`，最後一行 `The stash entry is kept in case you need it again.` |
| 確認 stash 還在 | — | `git stash list` | `stash@{0}: WIP on main: 2e9e26d 初始版本` |
| 解完，標成解完 | 存檔，按 `+`（**Stage Changes**） | `git add README.md` | `Changes to be committed:`，README.md 在準備區 |
| 解完，想讓修改回到 Changes | **Staged Changes** 裡按 `-`（**Unstage Changes**）[V26] | `git restore --staged README.md` | `git status --short` 顯示 ` M README.md` |
| 確認不需要那筆 stash 了 | **Command Palette** 執行 **Git: Drop Stash...** [V20] | `git stash drop` | `Dropped refs/stash@{0} (804e00dc…)`，`git stash list` 變空 |
| pop 直接被拒（同一個檔還有沒存的修改） | — | 先 commit，或再 `git stash` 一次，再 pop | `error: Your local changes to the following files would be overwritten by merge:`，stash 一樣留著 |

```text
$ git stash pop
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
…
The stash entry is kept in case you need it again.
$ git stash list
stash@{0}: WIP on main: 2e9e26d 初始版本
```

```text
<<<<<<< Updated upstream
樓層數：8
=======
樓層數：6
>>>>>>> Stashed changes
```

!!! warning "drop 之前先確認"
    drop 掉的 stash 很難救回 [V20]；先看過檔案是你要的樣子再 drop。

## 常見狀況

- [暫存修改（stash）](../branch/git-stash.md)
- [文字檔衝突（<<<<<<< 與 =======）](git-conflict.md)
- [衝突的成因（CONFLICT）](conflict-why.md)
- [復原的三種方式（restore、reset、revert）](../git/git-restore.md)

## 來源

- [G66] git-stash — <https://git-scm.com/docs/git-stash>（官方）
- [V3] VS Code：Resolve merge conflicts — <https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts>（官方）
- [V20] VS Code：Git branches and worktrees in VS Code（stash 一節）— <https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees>（官方）
- [V26] VS Code：Staging and committing changes — <https://code.visualstudio.com/docs/sourcecontrol/staging-commits>（官方）
