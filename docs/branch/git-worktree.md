---
slug: git-worktree
type: concept
title: "多個工作資料夾（worktree）"
area: branch
rhino: []
errors:
  - "fatal: 'main' is already used by worktree at"
  - "fatal: '../a-ai' contains modified or untracked files, use --force to delete it"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G72, V20]
priority: P1
related: [git-branch, git-merge, git-commit]
---

# 多個工作資料夾（worktree）

**worktree 讓同一個 repo 多開一個資料夾，兩條 branch 同時開著，不用切來切去。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="worktree：原本的資料夾 a 開著 main，再開第二個資料夾 a-ai 放 ai-try；兩個資料夾共用歷史，同一條 branch 不能兩處同時開著">
<rect class="zone" x="16" y="40" width="220" height="160" rx="6" data-hl="4-5"/>
<text x="126" y="30" text-anchor="middle">原本的資料夾 a</text>
<use class="local" xlink:href="#i-folder" x="40" y="62" width="56" height="56"/>
<text class="mono local" x="68" y="138" text-anchor="middle">main</text>
<use class="local" xlink:href="#i-user" x="150" y="66" width="40" height="40"/>
<text class="sub" x="170" y="124" text-anchor="middle">你在看</text>
<text class="sub ok" x="126" y="180" text-anchor="middle" data-s="=3">a 的檔案不受影響</text>
<g data-s="2-5">
<rect class="zone" x="484" y="40" width="220" height="160" rx="6" data-hl="2-3"/>
<use class="local" xlink:href="#i-folder" x="508" y="62" width="56" height="56"/>
<text class="mono local" x="536" y="138" text-anchor="middle">ai-try</text>
<use class="local" xlink:href="#i-robot" x="618" y="66" width="40" height="40"/>
<text class="sub" x="638" y="124" text-anchor="middle">AI 在改</text>
<path class="thin" d="M594 200 C 594 240, 520 262, 478 266"/>
</g>
<text x="594" y="30" text-anchor="middle" data-s="2">第二個資料夾 a-ai</text>
<text class="sub ok" x="594" y="180" text-anchor="middle" data-s="3-5">commit「AI 改的」</text>
<g data-s="6">
<rect class="thin" x="484" y="40" width="220" height="160" rx="6"/>
<use class="mute" xlink:href="#i-trash" x="566" y="70" width="56" height="56"/>
<text class="sub" x="594" y="160" text-anchor="middle">資料夾刪掉</text>
</g>
<path class="thin" d="M126 200 C 126 240, 200 262, 252 266"/>
<path class="line" d="M260 268 H 400"/>
<path class="line" d="M400 268 H 470" data-s="3"/>
<text class="sub" x="228" y="292" text-anchor="end">共用的歷史</text>
<circle class="node" cx="260" cy="268" r="8"/>
<circle class="node" cx="330" cy="268" r="8"/>
<circle class="node" cx="400" cy="268" r="8"/>
<g data-s="3">
<circle class="node ok" cx="470" cy="268" r="10" data-hl="4"/>
<text class="sub ok" x="470" y="294" text-anchor="middle">AI 改的</text>
</g>
<text class="sub" x="360" y="120" text-anchor="middle" data-s="=1">一個 repo，一個資料夾</text>
<g data-s="=2">
<path class="arrow local flow" d="M244 110 H 474" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="360" y="98" text-anchor="middle">多開一個資料夾</text>
</g>
<text class="sub" x="360" y="120" text-anchor="middle" data-s="=3">各改各的檔</text>
<g data-s="=4">
<path class="arrow ok flow" d="M480 260 C 500 160, 320 150, 244 150" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="120" text-anchor="middle">a 也看得到這筆</text>
</g>
<g data-s="=5">
<use class="bad" xlink:href="#i-no" x="336" y="62" width="48" height="48"/>
<text class="bad" x="360" y="140" text-anchor="middle">ai-try 已在 a-ai 開著</text>
</g>
<text class="sub" x="360" y="120" text-anchor="middle" data-s="=6">branch ai-try 還在</text>
<text class="mono" x="360" y="226" text-anchor="middle" data-s="=2">git worktree add ../a-ai ai-try</text>
<text class="sub" x="360" y="226" text-anchor="middle" data-s="=3">在 a-ai 裡 commit</text>
<text class="mono" x="360" y="226" text-anchor="middle" data-s="=4">git log --oneline -1 ai-try</text>
<text class="mono bad" x="360" y="226" text-anchor="middle" data-s="=5">git switch ai-try</text>
<text class="mono" x="360" y="226" text-anchor="middle" data-s="=6">git worktree remove ../a-ai</text>
</svg>
<ol class="anim-steps">
<li>原本只有一個資料夾 a，開著 main。</li>
<li><code>git worktree add ../a-ai ai-try</code>：多一個資料夾 a-ai，開著 ai-try。</li>
<li>AI 在 a-ai 改檔、commit；a 的檔案不受影響。</li>
<li>兩個資料夾共用歷史：在 a 也看得到 ai-try 的新 commit。</li>
<li>在 a 打 <code>git switch ai-try</code> 被擋：同一條 branch 不能兩處開著。</li>
<li>用完 <code>git worktree remove ../a-ai</code>：資料夾刪掉，branch 還在。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：git worktree add 開第二個資料夾，git worktree list 列出兩個，切到已被占用的 branch 被擋，remove 遇到沒存的修改被擋，清乾淨後刪掉">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="56">PS&gt;</text><text class="t" x="48" y="56">git worktree add ../a-ai ai-try</text>
<text class="t" x="20" y="76">Preparing worktree (checking out 'ai-try')</text>
<text class="t" x="20" y="96">HEAD is now at 71e25f3 屋頂改藍</text>
<rect x="12" y="42" width="330" height="62" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="20" y="122">PS&gt;</text><text class="t" x="48" y="122">git worktree list</text>
<text class="t" x="20" y="142" style="white-space:pre">&lt;tmp&gt;/a     71e25f3 [main]</text>
<text class="t" x="20" y="162" style="white-space:pre">&lt;tmp&gt;/a-ai  71e25f3 [ai-try]</text>
</g>
<rect x="12" y="128" width="250" height="42" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="188">PS&gt;</text><text class="t" x="48" y="188">git switch ai-try</text>
<text class="t-err" x="20" y="208">fatal: 'ai-try' is already used by worktree at '&lt;tmp&gt;/a-ai'</text>
</g>
<rect x="12" y="194" width="460" height="22" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="234">PS&gt;</text><text class="t" x="48" y="234">git worktree remove ../a-ai</text>
<text class="t-err" x="20" y="254">fatal: '../a-ai' contains modified or untracked files, use --force to delete it</text>
</g>
<rect x="12" y="240" width="580" height="22" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-s="5">
<text class="t-prompt" x="20" y="280">PS&gt;</text><text class="t" x="48" y="280">git worktree remove ../a-ai</text>
<text class="t-prompt" x="20" y="300">PS&gt;</text><text class="t" x="48" y="300">git worktree list</text>
<text class="t-ok" x="20" y="320" style="white-space:pre">&lt;tmp&gt;/a  71e25f3 [main]</text>
</g>
<rect x="12" y="266" width="250" height="62" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<g data-at="1:0,-226 2:0,-160 3:0,-114 4:0,-68">
<text class="t-prompt" x="20" y="346">PS&gt;</text><rect class="t-caret" x="50" y="336" width="7" height="13"/>
</g>
</svg>
<ol class="anim-steps">
<li>在原本的資料夾打 <code>git worktree add ../a-ai ai-try</code>，開出第二個資料夾。</li>
<li>打 <code>git worktree list</code>：兩個資料夾各開著一條 branch。</li>
<li>在原本的資料夾切到 ai-try 被擋：它已經在 a-ai 開著。</li>
<li>a-ai 裡有沒存的修改，<code>git worktree remove</code> 會被擋。</li>
<li>先 commit 或丟掉修改，再 remove；list 只剩原本的資料夾。</li>
</ol>
</div>
</figure>

## 說明

worktree（同一個 repo 的另一個工作資料夾）共用歷史，但檔案和沒存的修改各自分開 [G72][V20]。適合讓 AI 在第二個資料夾改 ai-try，你在原本的資料夾繼續看 main。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 開第二個資料夾放某條 branch | **Source Control Repositories** 區選 repo → **More Actions**（**...**）→ **Worktrees** → **Create Worktree**，照提示選 branch 和資料夾 [V20] | `git worktree add ../a-ai ai-try`（`../` 是上一層資料夾） | `Preparing worktree (checking out 'ai-try')` |
| 看開了哪些 | 新的 worktree 在 **Source Control Repositories** 另列一項 [V20] | `git worktree list` | 每行一個資料夾、代號、`[branch 名]`，原本的資料夾在第一行 [G72] |
| 打開第二個資料夾 | 在那一項按右鍵 → **Open Worktree in New Window** [V20] | 用 VS Code 開 `../a-ai` 資料夾 | 狀態列顯示 `ai-try` |
| 用完刪掉 | 回到原本的資料夾，**Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）打 **Git: Delete Worktree...** [V20] | `git worktree remove ../a-ai` | 資料夾不見，branch ai-try 還在 |
| 有沒存的修改也要刪 | 跳出 **Force Delete**：按了會丟掉那些修改 [V20] | `git worktree remove --force ../a-ai`（同樣丟掉修改）[G72] | — |

同一條 branch 不能同時在兩個資料夾開著 [V20]（實測，路徑換成 `<tmp>`）：

```text
$ git switch ai-try
fatal: 'ai-try' is already used by worktree at '<tmp>/a-ai'
$ git worktree add ../a-main2 main
Preparing worktree (checking out 'main')
fatal: 'main' is already used by worktree at '<tmp>/a'
```

```text
$ git worktree add ../a-ai ai-try
Preparing worktree (checking out 'ai-try')
HEAD is now at 71e25f3 屋頂改藍
$ git worktree list
<tmp>/a     71e25f3 [main]
<tmp>/a-ai  71e25f3 [ai-try]
$ git worktree remove ../a-ai
fatal: '../a-ai' contains modified or untracked files, use --force to delete it
```

## 常見狀況

- [分支（branch）](git-branch.md)
- [合併分支（merge）](git-merge.md)（第二個資料夾的 commit 要合回 main）
- [存成一版（add、commit）](../git/git-commit.md)

## 來源

- [G72] git-worktree — <https://git-scm.com/docs/git-worktree>（官方）
- [V20] VS Code：Git branches and worktrees in VS Code — <https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees>（官方）
