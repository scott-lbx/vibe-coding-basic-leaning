---
slug: conflict-rebase
type: concept
title: "rebase 衝突的處理（continue、skip、abort）"
area: conflict
rhino: []
errors:
  - "error: could not apply"
  - "You must edit all merge conflicts and then"
  - "mark them as resolved using git add"
  - "You are currently rebasing"
  - "CONFLICT (content): Merge conflict in"
errors_when: "rebase 時"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G70, V3]
priority: P1
related: [git-rebase, git-conflict, conflict-why, git-merge, git-rejected]
---

# rebase 衝突的處理（continue、skip、abort）

**rebase 一次搬一筆 commit，每筆有衝突就停一次；解完 add 再 continue。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="rebase 把 feature 的兩筆 commit 一筆一筆搬到 main 後面，每筆有衝突就停下；可以 continue、skip 或 abort">
<rect class="zone" x="16" y="16" width="430" height="270" rx="6"/>
<rect class="zone" x="458" y="16" width="254" height="270" rx="6"/>
<text x="36" y="52">main</text>
<text class="local" x="36" y="262">feature</text>
<path class="line" d="M60 100 H 220"/>
<path class="line" d="M220 100 H 300" data-s="5"/>
<circle class="node" cx="60" cy="100" r="10"/>
<text class="sub" x="60" y="132" text-anchor="middle">初始版本</text>
<circle class="node" cx="140" cy="100" r="10"/>
<text class="sub" x="140" y="132" text-anchor="middle">8 層</text>
<circle class="node" cx="220" cy="100" r="10"/>
<text class="sub" x="220" y="132" text-anchor="middle">面積 150</text>
<g data-s="1-5">
<path class="thin" d="M60 110 C 70 200, 100 210, 130 210"/>
<path class="line local" d="M150 210 H 210"/>
<circle class="node local" cx="140" cy="210" r="10" data-hl="4"/>
<circle class="node local" cx="220" cy="210" r="10" data-hl="4"/>
<text class="sub local" x="140" y="242" text-anchor="middle">6 層</text>
<text class="sub local" x="220" y="242" text-anchor="middle">面積 120</text>
</g>
<g data-s="6">
<path class="thin" d="M60 110 C 70 200, 100 210, 130 210"/>
<circle class="thin" cx="140" cy="210" r="10"/>
<circle class="thin" cx="220" cy="210" r="10"/>
<text class="sub" x="140" y="242" text-anchor="middle">舊的 6 層</text>
<text class="sub bad" x="250" y="214">面積 120 丟掉</text>
</g>
<g data-s="2-3">
<path class="arrow local flow" d="M150 200 C 200 170, 260 150, 294 114" marker-end="url(#a-arrow-local)"/>
<circle class="node bad" cx="300" cy="100" r="11" data-hl="2"/>
<text class="bad" x="300" y="74" text-anchor="middle">停</text>
</g>
<g data-s="5">
<circle class="node ok" cx="300" cy="100" r="11"/>
<text class="sub ok" x="300" y="132" text-anchor="middle">6 層</text>
</g>
<g data-s="=5">
<path class="arrow local flow" d="M230 200 C 290 180, 350 150, 374 114" marker-end="url(#a-arrow-local)"/>
<circle class="node bad" cx="380" cy="100" r="11" data-hl="5"/>
<text class="bad" x="380" y="74" text-anchor="middle">又停</text>
</g>
<text class="local" x="300" y="74" text-anchor="middle" data-s="6">feature</text>
<g data-s="=1">
<text class="mono" x="585" y="130" text-anchor="middle">git rebase main</text>
<text class="sub" x="585" y="160" text-anchor="middle">把 feature 的兩筆接到 main 後面</text>
</g>
<g data-s="=2">
<use class="bad" xlink:href="#i-warn" x="553" y="44" width="64" height="64"/>
<text class="bad" x="585" y="140" text-anchor="middle">停在第 1 筆</text>
<text class="mono" x="585" y="166" text-anchor="middle">Rebasing (1/2)</text>
<text class="sub" x="585" y="192" text-anchor="middle">README.md 同一行兩邊都改</text>
</g>
<g data-s="=3">
<text class="mono bad" x="472" y="56">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</text>
<text x="472" y="82">樓層數：8</text>
<text class="sub" x="700" y="82" text-anchor="end">Current＝main</text>
<text class="mono bad" x="472" y="108">=======</text>
<text class="local" x="472" y="134">樓層數：6</text>
<text class="sub local" x="700" y="134" text-anchor="end">Incoming＝你的</text>
<text class="mono bad" x="472" y="160">&gt;&gt;&gt;&gt;&gt;&gt;&gt; dc1220c (改成 6 層)</text>
<rect class="box" x="470" y="186" width="230" height="64" rx="6" data-hl="3"/>
<text x="585" y="212" text-anchor="middle">和 merge 相反</text>
<text class="sub" x="585" y="236" text-anchor="middle">留自己的：Accept Incoming</text>
</g>
<g data-s="=4">
<use class="local" xlink:href="#i-undo" x="553" y="44" width="64" height="64"/>
<text class="mono" x="585" y="140" text-anchor="middle">git rebase --abort</text>
<text class="sub" x="585" y="166" text-anchor="middle">全部回到 rebase 之前</text>
</g>
<g data-s="=5">
<text class="mono" x="585" y="64" text-anchor="middle">git add README.md</text>
<text class="mono" x="585" y="90" text-anchor="middle">git rebase --continue</text>
<text class="ok" x="585" y="132" text-anchor="middle">第 1 筆搬好</text>
<text class="bad" x="585" y="166" text-anchor="middle">第 2 筆又停</text>
<text class="mono" x="585" y="192" text-anchor="middle">Rebasing (2/2)</text>
</g>
<g data-s="6">
<use class="ok" xlink:href="#i-ok" x="553" y="44" width="64" height="64"/>
<text class="mono" x="585" y="140" text-anchor="middle">git rebase --skip</text>
<text class="sub bad" x="585" y="166" text-anchor="middle">這一筆的改動不要了</text>
<text class="mono ok" x="585" y="192" text-anchor="middle">Successfully rebased</text>
</g>
</svg>
<ol class="anim-steps">
<li>feature 和 main 各多兩筆；<code>git rebase main</code> 要把 feature 的接到 main 後面。</li>
<li>搬第 1 筆「6 層」時，main 同一行改成 8：停下。</li>
<li>衝突記號上半（Current）是 main 的 8，下半（Incoming）才是你的 6。</li>
<li>不想處理了：<code>git rebase --abort</code>，全部回到開始之前。</li>
<li>或解完：留 6、<code>git add</code>、<code>git rebase --continue</code>；第 2 筆又停。</li>
<li>第 2 筆不要了：<code>git rebase --skip</code>，它的改動丟掉，完成。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：終端機 rebase 停下，打開衝突檔按 Accept Incoming Change，按加號 stage，再用 git rebase --continue 與 --skip">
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
<g data-s="2-5">
<text class="v-dim" x="56" y="152">⌄</text>
<rect class="v-code" x="70" y="145" width="90" height="8" rx="2"/>
<rect class="v-row" x="50" y="160" width="176" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175" data-s="2-4">README.md</text>
<text x="86" y="175" data-s="5">notes.txt</text>
<text x="204" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=4">+</text>
</g>
<rect class="v-bar" x="230" y="30" width="489.5" height="30"/>
<rect x="230" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="238" y="37" width="16" height="16"/>
<text x="260" y="50">README.md</text>
<g data-s="2-3">
<text class="v-dim" x="266" y="80" style="font-size:11px" data-hl="3">Accept Current Change | Accept Incoming Change | Accept Both Changes</text>
<rect x="231" y="86" width="488" height="20" style="fill:#cfe5d5"/>
<rect x="231" y="106" width="488" height="20" style="fill:#eaf4ed"/>
<rect x="231" y="146" width="488" height="20" style="fill:#e6eef7"/>
<rect x="231" y="166" width="488" height="20" style="fill:#d3e0ef"/>
<text class="v-dim" x="252" y="100" text-anchor="end">1</text><text x="266" y="100">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</text>
<text class="v-dim" x="252" y="120" text-anchor="end">2</text><text x="266" y="120">樓層數：8</text>
<text class="v-dim" x="252" y="140" text-anchor="end">3</text><text x="266" y="140">=======</text>
<text class="v-dim" x="252" y="160" text-anchor="end">4</text><text x="266" y="160">樓層數：6</text>
<text class="v-dim" x="252" y="180" text-anchor="end">5</text><text x="266" y="180">&gt;&gt;&gt;&gt;&gt;&gt;&gt; dc1220c (改成 6 層)</text>
</g>
<g data-s="4">
<rect class="v-row" x="231" y="86" width="488" height="20" data-hl="4"/>
<text class="v-dim" x="252" y="100" text-anchor="end">1</text><text x="266" y="100">樓層數：6</text>
</g>
<rect class="t-bg" x="231" y="230" width="488" height="166"/>
<text class="t-prompt" x="242" y="250">PS&gt;</text><text class="t" x="272" y="250">git rebase main</text>
<g data-s="1">
<text class="t-warn" x="242" y="268">CONFLICT (content): Merge conflict in README.md</text>
<text class="t-err" x="242" y="286">Could not apply dc1220c... 改成 6 層</text>
</g>
<rect x="236" y="273" width="300" height="18" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="5">
<text class="t-prompt" x="242" y="310">PS&gt;</text><text class="t" x="272" y="310">git rebase --continue</text>
<text class="t-dim" x="242" y="328">[detached HEAD 7af309f] 改成 6 層</text>
<text class="t-err" x="242" y="346">Could not apply a72005d... 面積改 120</text>
</g>
<rect x="236" y="333" width="300" height="18" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<g data-s="6">
<text class="t-prompt" x="242" y="368">PS&gt;</text><text class="t" x="272" y="368">git rebase --skip</text>
<text class="t-ok" x="242" y="386">Successfully rebased and updated refs/heads/feature.</text>
</g>
<rect x="236" y="373" width="390" height="18" rx="3" style="fill:none;stroke-width:2" data-hl="6"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ feature</text>
<g data-s="=2"><circle class="v-click" cx="120" cy="171" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="480" cy="76" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="204" cy="171" r="12"/></g>
<g data-at="1:-70,-114 2:-260,-195 3:100,-290 4:-176,-195 5:-20,-56">
<path class="v-cursor" transform="translate(380,370)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在終端機打 <code>git rebase main</code>：出現 <code>CONFLICT</code>，停在第 1 筆。</li>
<li>Source Control 列出衝突檔，點開 README.md。</li>
<li>上半是 main 的 8，下半才是你的 6：要留自己的，按 <b>Accept Incoming Change</b>。</li>
<li>只剩「樓層數：6」。存檔，在檔名旁按 <code>+</code>（<b>Stage Changes</b>）。</li>
<li>打 <code>git rebase --continue</code>：第 1 筆搬好，第 2 筆 notes.txt 又停。</li>
<li>第 2 筆不要了：打 <code>git rebase --skip</code>，看到 <code>Successfully rebased</code> 就完成。</li>
</ol>
</div>
</figure>

## 說明

rebase（重接 commit）一次搬一筆，每筆有衝突就停一次 [G70]。這時 Current 是對方、Incoming 是自己，和 merge 相反 [V3]。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 看停在哪一筆 | Source Control 列出衝突檔 | `git status` | `You are currently rebasing branch 'feature' on '9a26a53'.` |
| 解完這一筆，繼續 | 存檔、按 `+`（**Stage Changes**），再按 **Commit** 也會繼續 [V3] | `git add README.md` 再 `git rebase --continue` | Git 會開編輯器確認 commit 訊息（實測）；黑底畫面見[無害的警告](../git/git-harmless.md)，用 VS Code 的 **Commit** 可以避開。下一筆有衝突會再停 `Rebasing (2/2)` |
| 忘了 add 就 continue | — | `git rebase --continue` | `You must edit all merge conflicts and then`：先存檔、`git add` 再試 |
| 這一筆不要了 | — | `git rebase --skip` | `Successfully rebased and updated refs/heads/feature.`，這筆的改動沒了 |
| 整個不做了 | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）執行 **Git: Abort Rebase** [V3] | `git rebase --abort` | `git log` 和 rebase 之前一樣；已經解好的衝突也一起丟掉 [V3] |
| 這條 branch 已經 push 過 | — | 不要 rebase，改用 `git merge main` | rebase 後 push：`! [rejected]        feature -> feature (non-fast-forward)`；別人接著用的話也得手動修歷史 [G70] |

| 在 feature 上做（實測） | `git merge main` | `git rebase main` |
|---|---|---|
| `<<<<<<< HEAD` 那半（Current） | feature 自己的 `樓層數：6` | main 的 `樓層數：8` |
| `>>>>>>>` 那半（Incoming） | `>>>>>>> main`：`樓層數：8` | `>>>>>>> dc1220c (改成 6 層)`：你那筆的 `樓層數：6` |
| 要留自己的 | **Accept Current Change** | **Accept Incoming Change** |

```text
$ git rebase main
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Rebasing (1/2)
error: could not apply dc1220c... 改成 6 層
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
…
$ git rebase --continue
README.md: needs merge
You must edit all merge conflicts and then
mark them as resolved using git add
```

!!! warning "skip 與改寫歷史"
    `--skip` 會丟掉那筆改動，不確定就 `--abort`；已 push 的 branch 別 rebase，再 push 會被拒（`! [rejected]`，實測），改用 [merge](../branch/git-merge.md)。

## 常見狀況

- [重接分支（rebase）](../branch/git-rebase.md)
- [衝突的成因（CONFLICT）](conflict-why.md)
- [文字檔衝突（<<<<<<< 與 =======）](git-conflict.md)
- [push 被拒（rejected、fetch first）](../github/git-rejected.md)

## 來源

- [G70] git-rebase — <https://git-scm.com/docs/git-rebase>（官方）
- [V3] VS Code：Resolve merge conflicts — <https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts>（官方）
