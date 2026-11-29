---
slug: github-first-upload
type: concept
title: "第一次上傳到 GitHub（新 repo、push -u）"
area: github
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V1, V4, V29, G60, G93, G94, G95]
priority: P1
related: [github-remote, github-push, git-publish, git-first-push, git-login, git-repo-not-found]
---

# 第一次上傳到 GitHub（新 repo、push -u）

**第一次上傳做三件事：GitHub 建 repo、本機記網址、push；兩條路線擇一。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="第一次上傳的三件事：在 GitHub 建 repo、本機記下網址、push；路線甲由 Publish to GitHub 一次做完，路線乙在 GitHub 網頁與終端機分三步做">
<rect class="zone" x="16" y="40" width="270" height="140" rx="6"/>
<text x="151" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="434" y="40" width="270" height="140" rx="6" data-hl="2"/>
<text x="569" y="30" text-anchor="middle">GitHub</text>
<path class="line" d="M40 140 H 150"/>
<circle class="node local" cx="50" cy="140" r="9"/>
<circle class="node local" cx="100" cy="140" r="9"/>
<circle class="node local" cx="150" cy="140" r="10" data-hl="1"/>
<text class="sub" x="100" y="168" text-anchor="middle">main（已有 commit）</text>
<g data-s="3">
<rect class="box" x="160" y="52" width="116" height="56" rx="6" data-hl="3"/>
<text class="sub" x="218" y="72" text-anchor="middle">remote 清單</text>
<text class="mono local" x="218" y="96" text-anchor="middle">origin</text>
</g>
<text class="sub bad" x="569" y="116" text-anchor="middle" data-s="=1">還沒有這個 repo</text>
<g data-s="2">
<use class="remote" xlink:href="#i-cloud" x="446" y="50" width="56" height="56"/>
<text class="remote" x="600" y="76" text-anchor="middle">&lt;帳號&gt;/my-project</text>
</g>
<text class="sub" x="600" y="98" text-anchor="middle" data-s="2-3">空的 repo</text>
<text class="sub ok" x="600" y="98" text-anchor="middle" data-s="4">網頁看得到檔案</text>
<g data-s="4">
<path class="line" d="M520 140 H 640"/>
<circle class="node ok" cx="530" cy="140" r="9"/>
<circle class="node ok" cx="585" cy="140" r="9"/>
<circle class="node ok" cx="640" cy="140" r="10" data-hl="4"/>
<text class="sub" x="585" y="168" text-anchor="middle">main</text>
</g>
<g data-s="=3">
<path class="arrow remote" d="M280 80 H 438" marker-end="url(#a-arrow-remote)"/>
<text class="sub remote" x="360" y="70" text-anchor="middle">網址</text>
</g>
<g data-s="=4">
<path class="arrow ok flow" d="M166 140 H 512" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="340" y="130" text-anchor="middle">push</text>
</g>
<rect class="box" x="16" y="198" width="688" height="88" rx="6"/>
<path class="thin" d="M16 242 H 704"/>
<text class="sub" x="28" y="225">甲 VS Code</text>
<text class="sub" x="28" y="269">乙 網頁＋終端機</text>
<text x="136" y="226" data-s="=1">Publish to GitHub 一次做完三件事</text>
<text x="136" y="270" data-s="=1">三件事自己一步一步做</text>
<text x="136" y="226" data-s="=2">Publish to GitHub：打名稱、選 private 或 public</text>
<text x="136" y="270" data-s="=2">GitHub 網頁：New repository → Create repository</text>
<text x="136" y="226" data-s="=3">自動把新 repo 加成 remote</text>
<text class="mono" x="136" y="270" data-s="=3">git remote add origin &lt;網址&gt;</text>
<text x="136" y="226" data-s="=4">自動 push 你的 commit</text>
<text class="mono" x="136" y="270" data-s="=4">git push -u origin main</text>
<text x="136" y="226" data-s="5">之後每次 commit 完：Sync Changes</text>
<text x="136" y="270" data-s="5">之後每次 commit 完：git push</text>
</svg>
<ol class="anim-steps">
<li>本機 repo 已有 commit，GitHub 上還沒有這個 repo。</li>
<li>第一件事，在 GitHub 建 repo：甲由 <b>Publish to GitHub</b> 建，乙在網頁按 <b>New repository</b>。</li>
<li>第二件事，本機記下網址（origin）：甲自動，乙打 <code>git remote add origin &lt;網址&gt;</code>。</li>
<li>第三件事，push：甲自動，乙打 <code>git push -u origin main</code>。</li>
<li>兩條路線結果一樣；之後 commit 完只要 <b>Sync Changes</b> 或 <code>git push</code>。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁與終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="路線乙：GitHub 網頁按 New repository、填 Repository name、Add README 保持關閉、按 Create repository，在 Quick Setup 頁複製網址，終端機打 git remote add origin 與 git push -u origin main，回網頁看到檔案">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-input" x="120" y="6" width="480" height="18" rx="9"/>
<use class="v-icon" xlink:href="#i-globe" x="128" y="8" width="14" height="14"/>
<rect class="v-code" x="148" y="11" width="200" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="g-head" x="0.5" y="30" width="719" height="44"/>
<rect class="v-code" x="20" y="47" width="90" height="10" rx="2"/>
<rect class="g-btn2" x="620" y="40" width="40" height="24" rx="6" data-hl="1"/>
<text x="640" y="57" text-anchor="middle" style="font-size:15px">+</text>
<circle class="v-code" cx="690" cy="52" r="11"/>
<g data-s="=1">
<rect class="v-code" x="40" y="100" width="240" height="12" rx="2"/>
<rect class="v-code" x="40" y="130" width="380" height="9" rx="2"/>
<rect class="v-code" x="40" y="152" width="320" height="9" rx="2"/>
<rect class="v-code" x="40" y="174" width="350" height="9" rx="2"/>
<rect class="m-box" x="500" y="68" width="170" height="88" rx="6"/>
<rect class="m-sel" x="504" y="74" width="162" height="24" rx="3"/>
<text class="m-t" x="516" y="90">New repository</text>
<rect class="v-code" x="516" y="112" width="110" height="8" rx="2"/>
<rect class="v-code" x="516" y="134" width="90" height="8" rx="2"/>
</g>
<g data-s="=2">
<rect class="v-code" x="40" y="94" width="220" height="12" rx="2"/>
<text x="40" y="138">Repository name</text>
<rect class="v-input" x="40" y="146" width="240" height="26" rx="6"/>
<text x="50" y="164" style="fill:#1f1f1f">my-project</text>
<rect class="v-code" x="40" y="194" width="120" height="9" rx="2"/>
<rect class="g-btn2" x="40" y="210" width="150" height="26" rx="6"/>
<rect class="v-code" x="52" y="219" width="80" height="8" rx="2"/>
<rect x="34" y="250" width="180" height="30" rx="4" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
<text x="40" y="270">Add README</text>
<rect class="g-btn2" x="160" y="255" width="40" height="20" rx="10"/>
<circle class="v-code" cx="171" cy="265" r="7"/>
<rect class="g-btn" x="40" y="302" width="150" height="30" rx="6"/>
<text class="g-btn-t" x="115" y="322" text-anchor="middle">Create repository</text>
</g>
<g data-s="3-5">
<rect class="v-code" x="20" y="88" width="180" height="10" rx="2"/>
<rect class="g-box" x="20" y="108" width="680" height="84" rx="6"/>
<text x="36" y="130" style="font-weight:700">Quick Setup</text>
<rect class="v-code" x="124" y="121" width="240" height="9" rx="2"/>
<rect class="g-btn2" x="36" y="146" width="70" height="28" rx="6"/>
<rect class="v-code" x="48" y="156" width="46" height="8" rx="2"/>
<rect class="v-input" x="112" y="146" width="420" height="28" rx="6" data-hl="3"/>
<text x="122" y="165" style="fill:#1f1f1f">https://github.com/&lt;帳號&gt;/my-project.git</text>
<rect class="g-btn2" x="538" y="146" width="34" height="28" rx="6" data-hl="3"/>
<use class="v-icon" xlink:href="#i-file" x="547" y="152" width="16" height="16"/>
</g>
<g data-s="=3">
<rect class="g-box" x="20" y="206" width="680" height="150" rx="6"/>
<rect class="v-code" x="36" y="224" width="260" height="9" rx="2"/>
<rect class="v-code" x="36" y="250" width="200" height="8" rx="2"/>
<rect class="v-code" x="36" y="270" width="320" height="8" rx="2"/>
<rect class="v-code" x="36" y="290" width="240" height="8" rx="2"/>
<rect class="v-code" x="36" y="310" width="280" height="8" rx="2"/>
</g>
<g data-s="4-5">
<rect class="v-frame" x="50.5" y="204.5" width="619" height="199" rx="4"/>
<rect class="v-bar" x="50.5" y="204.5" width="619" height="26"/>
<rect x="58" y="207" width="140" height="24" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="66" y="211" width="16" height="16"/>
<text x="88" y="224">PowerShell</text>
<text class="v-dim" x="646" y="222">✕</text>
<rect class="t-bg" x="50.5" y="230.5" width="619" height="173"/>
<text class="t-prompt" x="62" y="252">PS&gt;</text><text class="t" x="94" y="252">git remote add origin https://github.com/&lt;帳號&gt;/my-project.git</text>
<rect x="56" y="238" width="480" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
<text class="t-prompt" x="62" y="270">PS&gt;</text><text class="t" x="94" y="270">git remote -v</text>
<text class="t" x="62" y="288">origin</text><text class="t" x="118" y="288">https://github.com/&lt;帳號&gt;/my-project.git (fetch)</text>
<text class="t" x="62" y="306">origin</text><text class="t" x="118" y="306">https://github.com/&lt;帳號&gt;/my-project.git (push)</text>
<g data-s="5">
<text class="t-prompt" x="62" y="330">PS&gt;</text><text class="t" x="94" y="330">git push -u origin main</text>
<text class="t-ok" x="62" y="348">branch 'main' set up to track 'origin/main'.</text>
<rect x="56" y="334" width="330" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="5"/>
<text class="t" x="62" y="366">To https://github.com/&lt;帳號&gt;/my-project.git</text>
<text class="t" x="70" y="384">* [new branch]</text><text class="t" x="206" y="384">main -&gt; main</text>
</g>
</g>
<g data-s="6">
<text class="g-link" x="20" y="100">&lt;帳號&gt;/my-project</text>
<rect class="g-box" x="20" y="116" width="680" height="170" rx="6" data-hl="6"/>
<rect class="g-head" x="20" y="116" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="129" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="162" width="16" height="16"/><rect class="v-code" x="58" y="166" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="192" width="16" height="16"/><rect class="v-code" x="58" y="196" width="90" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="222" width="16" height="16"/><rect class="v-code" x="58" y="226" width="140" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="252" width="16" height="16"/><rect class="v-code" x="58" y="256" width="110" height="9" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="585" cy="86" r="13"/></g>
<g data-s="=2"><circle class="v-click" cx="115" cy="317" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="555" cy="160" r="13"/></g>
<g data-at="1:225,-154 2:-245,77 3:195,-80 4:220,22 5:220,100">
<path class="v-cursor" transform="translate(360,240)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>GitHub 網頁右上角按 <b>+</b>，選 <b>New repository</b>。</li>
<li><b>Repository name</b> 打名稱，<b>Add README</b> 保持關閉，按 <b>Create repository</b>。</li>
<li>建好後是 Quick Setup 頁：按複製鈕，複製 <code>https://</code> 開頭的網址。</li>
<li>回終端機打 <code>git remote add origin &lt;網址&gt;</code>；<code>git remote -v</code> 印出兩行。</li>
<li>打 <code>git push -u origin main</code>：看到 <code>set up to track</code> 就送上去了。</li>
<li>回 GitHub 重新整理 repo 頁：看得到你的檔案。</li>
</ol>
</div>
</figure>

## 說明

兩條路線做同樣三件事，擇一。前提：本機 repo 已有 commit，見[存成一版](../git/git-commit.md)。

| 要做的事 | 路線甲：VS Code | 路線乙：GitHub 網頁＋終端機 |
|---|---|---|
| 什麼時候用 | GitHub 上還沒有這個 repo，想一次做完 | GitHub 上已經有空的 repo，或想看清楚每一步 |
| 1 在 GitHub 建 repo | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）跑 **Publish to GitHub**；打 repo 名稱，選 private（私人）或 public（公開）[V1] | 網頁右上角 **+** → **New repository**；**Repository name** 打名稱（例如 `my-project`），選公開或私人，**Add README** 保持關閉，按 **Create repository** [G95]。README、.gitignore、license 都不要加 [G93][G94]，原因見[第一次 push 失敗](git-first-push.md) |
| 2 本機記下網址 | 自動：VS Code 把新 repo 加成 remote [V1] | 建好後的 Quick Setup 頁按複製鈕，拿到 `https://github.com/<帳號>/<repo>.git` [G94]；再打 `git remote add origin <網址>`，見[遠端 repo](github-remote.md) |
| 3 上傳 | 自動：VS Code push 你的 commit [V1] | `git push -u origin main`；`-u` 讓 main 記住追蹤的遠端 branch，之後只打 `git push` [G60] |
| 4 確認 | 到 GitHub 打開這個 repo [V4] | 重新整理 repo 頁，看得到檔案；`git status` 顯示 `up to date with 'origin/main'` |
| 要你登入時 | 照畫面登入，再回到 VS Code [V4][V29] | 第一次 push 跳出登入視窗，見[push 登入問題](git-login.md) |
| 之後每次 commit 完 | **Sync Changes**（先 pull 再 push）[V1] | `git push` |

| 名稱 | 出現在哪裡 | 做什麼 |
|---|---|---|
| **Publish to GitHub** | **Command Palette** 的指令；本機 repo 還沒接任何 remote 時用 [V1] | 在 GitHub 建新 repo、加成 remote、push。GitHub 上已經有 repo 就不要跑，會多建一個，改走路線乙的第 2 步 [V1] |
| **Publish Branch** | 狀態列；目前的 branch 還沒有追蹤的遠端 branch 時出現 [V1] | 把這條 branch 送上已有的 remote，並設好追蹤，不會建新 repo [V1] |
| Source Control 面板的按鈕 | Source Control 面板的按鈕也可能顯示這兩個名稱（未驗證） | 官方文件只寫了 **Command Palette** 與狀態列 [V1] |

實測輸出（實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/<帳號>/<repo>.git
 * [new branch]      main -> main
$ git status
On branch main
Your branch is up to date with 'origin/main'.
```

之後每次 commit 完只要 push，見[上傳 commit](github-push.md)。

## 常見狀況

- [第一次 push 失敗（src refspec、unrelated histories）](git-first-push.md)
- [push 登入問題](git-login.md)
- [找不到遠端 repo（Repository not found）](git-repo-not-found.md)
- [GitHub 上看不到 commit（Publish、Sync Changes）](git-publish.md)

## 來源

- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [V4] VS Code：Source control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [V29] VS Code：Working with GitHub — <https://code.visualstudio.com/docs/sourcecontrol/github>（官方）
- [G60] git-push — <https://git-scm.com/docs/git-push>（官方）
- [G93] GitHub Docs：Creating a new repository — <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>（官方）
- [G94] GitHub Docs：Adding locally hosted code to GitHub — <https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github>（官方）
- [G95] GitHub Docs：Quickstart for repositories — <https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories>（官方）
