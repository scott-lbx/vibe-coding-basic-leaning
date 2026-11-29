---
slug: github-pull
type: concept
title: "下載更新（fetch、pull）"
area: github
rhino: []
errors:
  - "Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded."
  - "Your branch and 'origin/main' have diverged,"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G61, G62, G64, V1]
priority: P1
related: [github-push, git-overwritten, git-divergent, git-rejected, git-rebase]
---

# 下載更新（fetch、pull）

**fetch 只下載、不動你的檔；pull 是 fetch 加合併，把新 commit 併進來。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="fetch 把 GitHub 的新 commit 下載到 origin/main，檔案不變；pull 再把它併進 main">
<rect class="zone" x="16" y="40" width="420" height="200" rx="6"/>
<text x="226" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="484" y="40" width="220" height="200" rx="6" data-hl="1"/>
<text x="594" y="30" text-anchor="middle">GitHub（origin）</text>
<text class="sub" x="30" y="99">origin/main</text>
<path class="thin" d="M120 95 H 195"/>
<path class="thin" d="M195 95 H 250" data-s="3"/>
<circle class="node remote" cx="140" cy="95" r="10"/>
<circle class="node remote" cx="195" cy="95" r="10"/>
<circle class="node remote" cx="250" cy="95" r="12" data-s="3" data-hl="3"/>
<text x="30" y="180">main</text>
<path class="line" d="M120 175 H 195"/>
<path class="line" d="M195 175 H 250" data-s="5"/>
<circle class="node local" cx="140" cy="175" r="10"/>
<circle class="node local" cx="195" cy="175" r="10" data-hl="2"/>
<circle class="node ok" cx="250" cy="175" r="12" data-s="5" data-hl="5"/>
<text class="sub" x="300" y="120">你的檔</text>
<use class="local" xlink:href="#i-file" x="296" y="128" width="28" height="28"/>
<text class="sub" x="330" y="148">README.md</text>
<g data-s="5">
<use class="ok" xlink:href="#i-file" x="296" y="164" width="28" height="28"/>
<text class="sub ok" x="330" y="184">notes.txt</text>
</g>
<path class="line" d="M508 135 H 650"/>
<circle class="node remote" cx="530" cy="135" r="10"/>
<circle class="node remote" cx="590" cy="135" r="10"/>
<circle class="node remote" cx="650" cy="135" r="12" data-hl="1"/>
<text class="sub" x="650" y="166" text-anchor="middle">別人 push 的</text>
<text class="sub" x="594" y="200" text-anchor="middle">main</text>
<path class="arrow remote flow" d="M636 127 C 560 60, 340 50, 262 86" marker-end="url(#a-arrow-remote)" data-s="=3"/>
<path class="arrow ok flow" d="M250 109 V 158" marker-end="url(#a-arrow-ok)" data-s="=5"/>
<text class="sub" x="360" y="280" text-anchor="middle" data-s="=1">GitHub 比你多 1 個 commit</text>
<text class="mono" x="360" y="266" text-anchor="middle" data-s="=2">git status</text>
<text class="sub" x="360" y="288" text-anchor="middle" data-s="=2">還說 up to date：只比對上次下載的狀態</text>
<text class="mono" x="360" y="266" text-anchor="middle" data-s="=3">git fetch</text>
<text class="sub" x="360" y="288" text-anchor="middle" data-s="=3">只下載到 origin/main，你的檔不變</text>
<text class="mono" x="360" y="266" text-anchor="middle" data-s="=4">git status</text>
<text class="sub" x="360" y="288" text-anchor="middle" data-s="=4">behind 'origin/main' by 1 commit</text>
<text class="mono ok" x="360" y="266" text-anchor="middle" data-s="5">git pull</text>
<text class="sub ok" x="360" y="288" text-anchor="middle" data-s="5">fetch 加合併：Fast-forward（直接前進），notes.txt 出現</text>
</svg>
<ol class="anim-steps">
<li>別人（或你另一台電腦）push 了新 commit，GitHub 比你多 1 個。</li>
<li>先打 <code>git status</code>：還說 up to date，它只比對上次下載的狀態。</li>
<li><code>git fetch</code>：下載到 origin/main（GitHub 那份的副本），檔不變。</li>
<li>再打 <code>git status</code>：<code>behind</code>，落後 1 個 commit。</li>
<li><code>git pull</code>：fetch 加合併，新 commit 併進 main，notes.txt 出現。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：More Actions 選 Fetch，狀態列出現 ↓1，再選 Pull，Graph 多一筆 commit；也可按狀態列同步圖示">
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
<rect class="v-row" x="266" y="38" width="24" height="18" rx="3" data-hl="2"/>
<rect class="v-row" x="266" y="38" width="24" height="18" rx="3" data-hl="4"/>
<text class="v-dim" x="278" y="51" text-anchor="middle">···</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<text class="v-dim" x="58" y="160">⌄</text>
<text class="v-head" x="72" y="160">GRAPH</text>
<g data-s="5">
<circle class="v-node" cx="70" cy="183" r="5"/>
<line class="v-line" x1="70" y1="188" x2="70" y2="202"/>
<text x="86" y="187">加入筆記</text>
<rect class="v-code" x="236" y="179" width="44" height="8" rx="2"/>
</g>
<g data-s="=4">
<rect class="v-row" x="50" y="172" width="246" height="22" data-hl="4"/>
<circle class="v-node" cx="70" cy="183" r="5"/>
<line class="v-line" x1="70" y1="188" x2="70" y2="202"/>
<text x="86" y="187">加入筆記</text>
<rect class="v-code" x="236" y="179" width="44" height="8" rx="2"/>
</g>
<g data-at="1:0,-24 2:0,-24 3:0,-24">
<circle class="v-node" cx="70" cy="207" r="5"/>
<line class="v-line" x1="70" y1="212" x2="70" y2="226"/>
<text x="86" y="211">第二版</text>
<rect class="v-code" x="236" y="203" width="44" height="8" rx="2"/>
<circle class="v-node" cx="70" cy="231" r="5"/>
<text x="86" y="235">初始版本</text>
<rect class="v-code" x="236" y="227" width="44" height="8" rx="2"/>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">README.md</text>
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code2" x="336" y="120" width="120" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="160" width="190" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<text class="v-status-t" x="80" y="412">⟳</text>
<text class="v-status-t" x="94" y="412" data-s="3-4">↓1</text>
<rect x="74" y="399" width="40" height="18" rx="3" style="fill:none" data-hl="3"/>
<rect x="74" y="399" width="40" height="18" rx="3" style="fill:none" data-hl="1"/>
<g data-s="=2">
<rect class="m-box" x="150" y="58" width="140" height="96" rx="4"/>
<rect class="v-code" x="164" y="70" width="70" height="8" rx="2"/>
<rect class="m-sel" x="154" y="84" width="132" height="22" rx="3"/>
<text class="m-t" x="166" y="99">Fetch</text>
<rect class="v-code" x="164" y="116" width="90" height="8" rx="2"/>
<rect class="v-code" x="164" y="134" width="60" height="8" rx="2"/>
</g>
<g data-s="=4">
<rect class="m-box" x="150" y="58" width="140" height="96" rx="4"/>
<rect class="v-code" x="164" y="70" width="70" height="8" rx="2"/>
<rect class="m-sel" x="154" y="84" width="132" height="22" rx="3"/>
<text class="m-t" x="166" y="99">Pull</text>
<rect class="v-code" x="164" y="116" width="90" height="8" rx="2"/>
<rect class="v-code" x="164" y="134" width="60" height="8" rx="2"/>
</g>
<g data-s="=2"><circle class="v-click" cx="210" cy="95" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="210" cy="95" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="84" cy="407" r="12"/></g>
<g data-at="2:122,-303 3:16,0 4:122,-303">
<path class="v-cursor" transform="translate(88,398)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>狀態列同步圖示旁沒數字：只代表上次 fetch 時的狀態。</li>
<li>按 <b>Source Control</b> 面板上方的 <b>More Actions</b>（<b>...</b>），選 <b>Fetch</b>。</li>
<li>狀態列出現 <code>↓1</code>：GitHub 有 1 個新 commit，你的檔還沒變。</li>
<li>再按 <b>More Actions</b>（<b>...</b>），選 <b>Pull</b>：「加入筆記」併進來。</li>
<li>平常也可以按狀態列的同步圖示：先 pull 再 push，一次做完。</li>
</ol>
</div>
</figure>

## 說明

| 想做什麼 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 看 GitHub 有沒有新 commit，檔先不動 | **More Actions**（**...**）→ **Fetch** [V1] | `git fetch` [G61] | `83310d1..e97bae0  main       -> origin/main` |
| 看落後幾個 commit | 狀態列 ↓ 後面的數字 [V1] | 先 `git fetch` 再 `git status`（沒 fetch 只比對上次下載的狀態，看不出落後） | `Your branch is behind 'origin/main' by 1 commit, …` |
| 下載並併進目前的 branch | **More Actions**（**...**）→ **Pull** [V1] | `git pull` [G62] | `Fast-forward`（直接前進） |
| 先 pull 再 push，一次做完 | **Sync Changes**，或按狀態列的同步圖示 [V1] | `git pull` 再 `git push` | 見[上傳 commit（push）](github-push.md) |
| 兩邊各有新 commit（分岔） | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）跑 **Git: Pull (Rebase)** [V1] | `git pull`（合併，見[分岔的 branch](git-divergent.md)），或 `git pull --rebase` | `--rebase`：`Successfully rebased and updated refs/heads/main.` |

pull 等於 fetch 加 merge（合併），pull 前先 commit [G64]。`--rebase` 把你的 commit 接到最新版後面，會改寫歷史 [V1]，見[分岔的 branch](git-divergent.md) 與[重接分支](../branch/git-rebase.md)。

實測輸出（節錄；實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git status
On branch main
Your branch is up to date with 'origin/main'.
$ git fetch
From https://github.com/<帳號>/<repo>
   83310d1..e97bae0  main       -> origin/main
$ git status
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)
$ git pull
Updating 83310d1..e97bae0
Fast-forward
 notes.txt | 1 +
…
$ git status
On branch main
Your branch and 'origin/main' have diverged,
and have 1 and 1 different commits each, respectively.
$ git pull --rebase
…
Successfully rebased and updated refs/heads/main.
```

## 常見狀況

- [pull 前沒存的修改（would be overwritten）](git-overwritten.md)
- [分岔的 branch（divergent branches）](git-divergent.md)
- [push 被拒（rejected、fetch first）](git-rejected.md)
- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)
- [重接分支（rebase）](../branch/git-rebase.md)

## 來源

- [G61] git-fetch — <https://git-scm.com/docs/git-fetch>（官方）
- [G62] git-pull — <https://git-scm.com/docs/git-pull>（官方）
- [G64] GitHub Docs：Getting changes from a remote repository — <https://docs.github.com/en/get-started/using-git/getting-changes-from-a-remote-repository>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
