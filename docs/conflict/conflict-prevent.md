---
slug: conflict-prevent
type: concept
title: "衝突的預防"
area: conflict
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G82, G83, G84, V1, G3]
priority: P1
related: [conflict-why, git-conflict, git-conflict-gh, git-ignore, git-branch, git-stash, git-publish]
---

# 衝突的預防

**衝突來自兩邊同時改同一段：先拿最新版、小步存、各改各的。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="六個預防衝突的習慣：先 pull、小步 commit 常 push、一人一條 branch、分工改不同段、.gh 一次一人改、.gitignore 排除產出檔">
<rect class="zone" x="16" y="16" width="430" height="270" rx="6"/>
<rect class="zone" x="458" y="16" width="254" height="270" rx="6"/>
<use class="local" xlink:href="#i-laptop" x="44" y="34" width="64" height="64"/>
<text class="local" x="76" y="116" text-anchor="middle">你</text>
<use class="remote" xlink:href="#i-cloud" x="199" y="34" width="64" height="64"/>
<text class="remote" x="231" y="116" text-anchor="middle">GitHub</text>
<use class="mute" xlink:href="#i-laptop" x="354" y="34" width="64" height="64"/>
<text class="mute" x="386" y="116" text-anchor="middle">同學</text>
<g data-s="=1">
<path class="arrow remote flow" d="M195 66 H 116" marker-end="url(#a-arrow-remote)"/>
<text class="sub" x="156" y="56" text-anchor="middle">pull</text>
<rect class="box local" x="96" y="160" width="270" height="70" rx="6" data-hl="1"/>
<text x="231" y="190" text-anchor="middle">從最新版開始改</text>
<text class="sub" x="231" y="214" text-anchor="middle">別人的改動先拿到你這裡</text>
</g>
<g data-s="=2">
<path class="arrow local flow" d="M116 66 H 195" marker-end="url(#a-arrow-local)"/>
<text class="sub" x="156" y="56" text-anchor="middle">push</text>
<path class="line local" d="M80 190 H 280"/>
<circle class="node local" cx="80" cy="190" r="9"/>
<circle class="node local" cx="146" cy="190" r="9"/>
<circle class="node local" cx="212" cy="190" r="9"/>
<circle class="node local" cx="280" cy="190" r="9" data-hl="2"/>
<text class="sub" x="180" y="228" text-anchor="middle">改一小段就 commit 一次</text>
</g>
<g data-s="=3">
<path class="line" d="M40 180 H 420"/>
<circle class="node" cx="60" cy="180" r="9"/>
<circle class="node" cx="400" cy="180" r="9"/>
<path class="line local" d="M68 186 C 90 220, 110 222, 130 222 H 250 C 280 222, 300 210, 320 186"/>
<circle class="node local" cx="170" cy="222" r="8"/>
<circle class="node local" cx="230" cy="222" r="8"/>
<path class="thin" d="M68 186 C 100 260, 140 262, 170 262 H 330 C 360 262, 380 230, 394 188"/>
<circle class="node" cx="250" cy="262" r="7"/>
<text class="sub" x="230" y="170" text-anchor="middle">main</text>
<text class="sub local" x="290" y="240">你的 branch</text>
<text class="sub" x="300" y="280">同學的 branch</text>
</g>
<g data-s="=4">
<rect class="box" x="150" y="150" width="200" height="120" rx="6"/>
<text class="sub" x="250" y="144" text-anchor="middle">README.md</text>
<rect class="box local" x="166" y="164" width="168" height="40" rx="4" data-hl="4"/>
<text class="local" x="250" y="189" text-anchor="middle">第 1 段：你改</text>
<rect class="box" x="166" y="216" width="168" height="40" rx="4"/>
<text class="mute" x="250" y="241" text-anchor="middle">第 2 段：同學改</text>
<path class="thin" d="M76 124 C 90 170, 120 184, 162 184"/>
<path class="thin" d="M386 124 C 380 200, 360 236, 338 236"/>
</g>
<g data-s="=5">
<use class="local" xlink:href="#i-file-gh" x="198" y="150" width="64" height="64"/>
<use class="local" xlink:href="#i-lock" x="246" y="186" width="32" height="32"/>
<text class="sub" x="230" y="236" text-anchor="middle">site.gh</text>
<path class="arrow local" d="M86 124 C 110 170, 150 182, 192 182" marker-end="url(#a-arrow-local)"/>
<use class="bad" xlink:href="#i-no" x="370" y="160" width="32" height="32"/>
<text class="sub" x="386" y="210" text-anchor="middle">等你改完</text>
</g>
<g data-s="6">
<use class="mute" xlink:href="#i-file-x" x="110" y="160" width="56" height="56"/>
<text class="sub" x="138" y="232" text-anchor="middle">outputs/</text>
<use class="mute" xlink:href="#i-file-x" x="200" y="160" width="56" height="56"/>
<text class="sub" x="228" y="232" text-anchor="middle">.venv/</text>
<use class="ok" xlink:href="#i-file" x="290" y="160" width="56" height="56" data-hl="6"/>
<text class="mono ok" x="318" y="232" text-anchor="middle">.gitignore</text>
</g>
<text class="big" x="585" y="110" text-anchor="middle" data-s="=1">開工前先 pull</text>
<text class="mono" x="585" y="146" text-anchor="middle" data-s="=1">Sync Changes</text>
<text class="big" x="585" y="110" text-anchor="middle" data-s="=2">小步 commit</text>
<text class="big" x="585" y="140" text-anchor="middle" data-s="=2">常 push</text>
<text class="sub" x="585" y="176" text-anchor="middle" data-s="=2">衝突小、好解</text>
<text class="big" x="585" y="110" text-anchor="middle" data-s="=3">一人一條 branch</text>
<text class="sub" x="585" y="146" text-anchor="middle" data-s="=3">各自 commit，最後再合併</text>
<text class="big" x="585" y="110" text-anchor="middle" data-s="=4">分工改不同段</text>
<text class="sub" x="585" y="146" text-anchor="middle" data-s="=4">不同段落 Git 會自動合併</text>
<text class="big" x="585" y="110" text-anchor="middle" data-s="=5">.gh 一次一人改</text>
<text class="sub" x="585" y="146" text-anchor="middle" data-s="=5">二進位檔只能整檔二選一</text>
<text class="big" x="585" y="110" text-anchor="middle" data-s="6">產出檔不進 Git</text>
<text class="sub" x="585" y="146" text-anchor="middle" data-s="6">重跑就有的檔寫進 .gitignore</text>
</svg>
<ol class="anim-steps">
<li>開工前先 pull（<b>Sync Changes</b>）：從最新版開始改。</li>
<li>改一小段就 commit、常 push：每次衝突都小，別人也早點拿到。</li>
<li>一件事開一條 branch：各改各的，最後再合併。</li>
<li>分工改不同段：同一個檔的不同段落，Git 會自動合併。</li>
<li>.gh 是二進位檔：一次只給一個人改，另一人等。</li>
<li>重跑就產生的檔寫進 <code>.gitignore</code>，不讓兩人都改到。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：先按 Sync Changes，點狀態列開新 branch，小步 Commit 後 Publish Branch，再用 .gitignore 排除產出檔">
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
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2" data-hl="3"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2" data-s="1-2"/>
<text x="66" y="82" style="fill:#1f1f1f" data-s="=3">加入門</text>
<line class="v-caret" x1="104" y1="70" x2="104" y2="86" data-s="=3"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2" data-s="4"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2" data-hl="1"/>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="=1">Sync Changes</text>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="2-3">✓ Commit</text>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="=4">Publish Branch</text>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="5">✓ Commit</text>
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Changes</text>
<g data-s="2-3">
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">README.md</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
</g>
<g data-s="=4">
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">outputs/result.csv</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<g data-s="1-4">
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="60" height="8" rx="2"/>
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code2" x="336" y="120" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="190" height="9" rx="2"/>
</g>
<g data-s="5">
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">.gitignore</text>
<text class="v-dim" x="322" y="90" text-anchor="end">1</text><text x="336" y="90">.venv/</text>
<rect class="v-row" x="301" y="96" width="418" height="20" data-hl="5"/>
<text class="v-dim" x="322" y="110" text-anchor="end">2</text><text x="336" y="110">outputs/</text>
<line class="v-caret" x1="388" y1="98" x2="388" y2="114"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412" data-s="1-2">⎇ main</text>
<text class="v-status-t" x="14" y="412" data-s="3">⎇ my-part</text>
<rect x="4" y="398" width="80" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="=2">
<rect class="m-box" x="200" y="36" width="380" height="104" rx="6"/>
<rect class="v-input" x="210" y="44" width="360" height="22" rx="2"/>
<rect class="v-code" x="218" y="51" width="120" height="8" rx="2"/>
<rect class="m-sel" x="206" y="72" width="368" height="22" rx="3"/>
<rect class="v-code" x="218" y="79" width="140" height="8" rx="2"/>
<rect class="v-code" x="218" y="103" width="100" height="8" rx="2"/>
<rect class="v-code" x="218" y="123" width="80" height="8" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="40" cy="408" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-at="1:-217,8 2:-350,302 3:-217,8 4:-217,8">
<path class="v-cursor" transform="translate(390,106)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>開工前按 <b>Sync Changes</b>：先 pull 再 push，拿到別人的新 commit。</li>
<li>點左下角狀態列的 <code>main</code>，從上方清單開一條自己的 branch。</li>
<li>改完一小段就寫一句訊息、按 <b>Commit</b>。</li>
<li>新 branch 按 <b>Publish Branch</b> 送上 GitHub；之後每次 commit 都 <b>Sync Changes</b>。</li>
<li><code>outputs/</code> 寫進 <code>.gitignore</code> 後，跑出的 result.csv 不再列在 <b>Changes</b>。</li>
</ol>
</div>
</figure>

## 說明

衝突多半發生在兩邊改到同一段，或一邊改、一邊刪同一個檔時 [G82]。下表的習慣都在減少這兩種情況。

| 習慣 | 為什麼 | 在 VS Code | 終端機 | 細節 |
|---|---|---|---|---|
| 開工前先拿最新版 | 從最新版開始改，和別人重疊的地方變少 | **Sync Changes**：先 pull 再 push [V1] | `git pull` | [GitHub 上看不到 commit](../github/git-publish.md) |
| pull 前先 commit 或 stash [V1] | 不然 Git 會因為本機修改會被蓋掉而停下 | 先 **Commit**，或用 stash | `git stash` | [暫存修改（stash）](../branch/git-stash.md) |
| 改動拆成小步 commit [G83]、常 push | 每次改動小，衝突也小、好解；別人早點拿到你的改動 | 改完一段就 **Commit**、**Sync Changes** | `git commit`、`git push` | [存成一版](../git/git-commit.md) |
| 一組改動一條 branch [G84] | 各改各的，合併時才碰頭 | 點左下角狀態列的 branch 名，建立新 branch | `git switch -c my-part` | [分支（branch）](../branch/git-branch.md) |
| 分工改不同段 | 同一個檔的不同段落，Git 會自動合併 | — | — | [衝突的成因](conflict-why.md) |
| .gh 等二進位檔一次一人改 | Git 合不了，只能整檔二選一，另一人的改動要重做 | — | — | [.gh 檔衝突](git-conflict-gh.md) |
| 產出檔寫進 `.gitignore` [G3] | 重跑就產生的檔不追蹤，就不會兩人都改到 | 在 repo 根目錄新增 `.gitignore` | — | [.gitignore 排除清單](../git/git-ignore.md) |
| 已 push 的 branch 不 rebase | 改寫歷史後，別人得手動修 | — | 改用 `git merge main` | [rebase 衝突的處理](conflict-rebase.md) |

## 常見狀況

- [衝突的成因（CONFLICT）](conflict-why.md)
- [文字檔衝突（<<<<<<< 與 =======）](git-conflict.md)
- [.gh 檔衝突（Cannot merge binary files）](git-conflict-gh.md)
- [.gitignore 排除清單](../git/git-ignore.md)

## 來源

- [G82] GitHub Docs：About merge conflicts — <https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/about-merge-conflicts>（官方）
- [G83] gitworkflows（拆成小步 commit、topic branches）— <https://git-scm.com/docs/gitworkflows>（官方）
- [G84] GitHub Docs：GitHub flow — <https://docs.github.com/en/get-started/using-github/github-flow>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [G3] gitignore — <https://git-scm.com/docs/gitignore>（官方）
- 說明表格的「為什麼」一欄是由成因推得（成因見 [G82]）。
