---
slug: github-remote
type: concept
title: "遠端 repo（remote）"
area: github
rhino: []
errors:
  - "error: remote origin already exists."
  - "fatal: Could not read from remote repository."
  - "error: No such remote 'origin'"
errors_when: "設定 remote 時"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G55, G56, G57, V1]
priority: P1
related: [github-first-upload, git-first-push, git-repo-not-found, git-publish, github-clone, github-fork]
---

# 遠端 repo（remote）

**remote 是本機 repo 記下的 GitHub 網址；第一個慣用的名字叫 origin。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="remote 觀念：本機 repo 記下一個叫 origin 的網址，push 與 pull 照網址找到 GitHub 上的 repo">
<rect class="zone" x="16" y="40" width="300" height="170" rx="6"/>
<text x="166" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="404" y="40" width="300" height="170" rx="6" data-hl="6"/>
<text x="554" y="30" text-anchor="middle">GitHub</text>
<use class="local" xlink:href="#i-laptop" x="30" y="70" width="64" height="64"/>
<text class="sub" x="62" y="152" text-anchor="middle">my-project</text>
<rect class="box" x="112" y="56" width="190" height="104" rx="6" data-hl="2"/>
<text class="sub" x="207" y="76" text-anchor="middle">remote 清單</text>
<text class="sub" x="207" y="116" text-anchor="middle" data-s="=1">（空的）</text>
<text class="sub" x="207" y="116" text-anchor="middle" data-s="6">（空的）</text>
<g data-s="2-5">
<text class="mono local" x="126" y="106">origin</text>
<text class="sub" x="126" y="130" data-s="2-3">https://github.com/…</text>
<text class="sub bad" x="126" y="130" data-s="=4">網址打錯了</text>
<text class="sub ok" x="126" y="130" data-s="=5" data-hl="5">換成正確網址</text>
</g>
<use class="remote" xlink:href="#i-cloud" x="518" y="54" width="72" height="72"/>
<text class="remote" x="554" y="150" text-anchor="middle">&lt;帳號&gt;/site</text>
<text class="sub" x="554" y="172" text-anchor="middle">GitHub 上的 repo</text>
<text class="sub ok" x="554" y="196" text-anchor="middle" data-s="6">repo 還在</text>
<path class="arrow ok flow" d="M306 108 C 380 108, 440 92, 512 90" marker-end="url(#a-arrow-ok)" data-s="=3"/>
<path class="arrow ok flow" d="M306 108 C 380 108, 440 92, 512 90" marker-end="url(#a-arrow-ok)" data-s="=5"/>
<g data-s="=4">
<path class="arrow bad" d="M306 108 C 340 108, 352 104, 366 102" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="368" y="84" width="34" height="34"/>
</g>
<text class="mono" x="360" y="244" text-anchor="middle" data-s="=1">git remote -v</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=1">剛建的 repo 沒有 remote，什麼都不印</text>
<text class="mono" x="360" y="244" text-anchor="middle" data-s="=2">git remote add origin &lt;網址&gt;</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=2">記下一個叫 origin 的網址</text>
<text class="mono ok" x="360" y="244" text-anchor="middle" data-s="=3">git push -u origin main</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=3">寫 origin，Git 就照網址找到 GitHub 上的 repo</text>
<text class="mono bad" x="360" y="244" text-anchor="middle" data-s="=4">fatal: … does not appear to be a git repository</text>
<text class="sub bad" x="360" y="272" text-anchor="middle" data-s="=4">網址打錯：找不到 repo，push 失敗</text>
<text class="mono ok" x="360" y="244" text-anchor="middle" data-s="=5">git remote set-url origin &lt;網址&gt;</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="=5">換掉網址；不要再 add 一次</text>
<text class="mono" x="360" y="244" text-anchor="middle" data-s="6">git remote remove origin</text>
<text class="sub" x="360" y="272" text-anchor="middle" data-s="6">只刪本機記的網址，GitHub 上的 repo 不會被刪</text>
</svg>
<ol class="anim-steps">
<li>剛 <code>git init</code> 的資料夾沒有 remote，<code>git remote -v</code> 什麼都不印。</li>
<li><code>git remote add origin &lt;網址&gt;</code>：記下一個叫 origin 的網址。</li>
<li>之後 push、pull 寫 origin，Git 就照這個網址找 repo。</li>
<li>網址打錯：push 出現 <code>does not appear to be a git repository</code>。</li>
<li>用 <code>git remote set-url</code> 換網址，不要再 add 一次。</li>
<li><code>git remote remove</code>：只刪本機記的網址，GitHub 上的 repo 還在。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：git remote -v、git remote add origin、重複 add 的錯誤、git remote set-url 後 push、git remote remove">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="0.5" y="20" width="719" height="14" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<use xlink:href="#i-terminal" x="16" y="12" width="16" height="16" style="color:#cccccc"/>
<text class="t" x="38" y="25">PowerShell</text>
<text class="t-dim" x="640" y="23">—</text><text class="t-dim" x="666" y="23">☐</text><text class="t-dim" x="692" y="23">✕</text>
<text class="t-prompt" x="16" y="60">PS&gt;</text><text class="t" x="48" y="60">git remote -v</text>
<rect x="10" y="46" width="150" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<rect class="t-caret" x="16" y="70" width="7" height="13" data-s="=1"/>
<g data-s="2">
<text class="t-prompt" x="16" y="80">PS&gt;</text><text class="t" x="48" y="80">git remote add origin &lt;網址&gt;</text>
<text class="t-prompt" x="16" y="100">PS&gt;</text><text class="t" x="48" y="100">git remote -v</text>
<text class="t" x="16" y="120">origin  &lt;網址&gt; (fetch)</text>
<text class="t" x="16" y="140">origin  &lt;網址&gt; (push)</text>
<rect x="10" y="106" width="180" height="40" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
</g>
<rect class="t-caret" x="16" y="150" width="7" height="13" data-s="=2"/>
<g data-s="3">
<text class="t-prompt" x="16" y="160">PS&gt;</text><text class="t" x="48" y="160">git remote add origin &lt;網址&gt;</text>
<text class="t-err" x="16" y="180">error: remote origin already exists.</text>
<rect x="10" y="166" width="272" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="3"/>
</g>
<rect class="t-caret" x="16" y="190" width="7" height="13" data-s="=3"/>
<g data-s="4">
<text class="t-prompt" x="16" y="200">PS&gt;</text><text class="t" x="48" y="200">git remote set-url origin &lt;網址&gt;</text>
<text class="t-prompt" x="16" y="220">PS&gt;</text><text class="t" x="48" y="220">git push -u origin main</text>
<text class="t" x="16" y="240">branch 'main' set up to track 'origin/main'.</text>
<text class="t" x="16" y="260">To &lt;網址&gt;</text>
<text class="t-ok" x="16" y="280"> * [new branch]      main -&gt; main</text>
<rect x="10" y="186" width="290" height="40" rx="3" style="fill:none;stroke-width:1.5" data-hl="4"/>
</g>
<rect class="t-caret" x="16" y="290" width="7" height="13" data-s="=4"/>
<g data-s="5">
<text class="t-prompt" x="16" y="300">PS&gt;</text><text class="t" x="48" y="300">git remote remove origin</text>
<text class="t-prompt" x="16" y="320">PS&gt;</text><text class="t" x="48" y="320">git remote -v</text>
<rect x="10" y="286" width="220" height="40" rx="3" style="fill:none;stroke-width:1.5" data-hl="5"/>
<rect class="t-caret" x="16" y="330" width="7" height="13"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git remote -v</code>：還沒設 remote，什麼都不印。</li>
<li><code>git remote add origin &lt;網址&gt;</code> 後再打 <code>-v</code>：fetch、push 各一行。</li>
<li>同名再 add 一次會出現 <code>error: remote origin already exists.</code></li>
<li>改網址用 <code>git remote set-url</code>，再 <code>git push -u origin main</code>。</li>
<li><code>git remote remove origin</code> 後，<code>-v</code> 又什麼都不印。</li>
</ol>
</div>
</figure>

## 說明

remote（本機記下的遠端網址）讓 push、pull 不用每次打網址；`origin` 只是慣用名字。從 GitHub clone 下來的 repo 會自動設好 origin [G56]。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 看現在記了哪些網址 | — | `git remote -v` | 每個 remote 兩行：fetch（下載）、push（上傳）；沒設過就什麼都不印 |
| 第一次接上 GitHub | **Source Control** 面板的 **More Actions**（**...**）→ **Remotes** → **Add Remote**，名字打 `origin` [V1] | `git remote add origin <網址>`；`<網址>` 從哪來見[第一次上傳到 GitHub](github-first-upload.md) | 沒有輸出；再打 `git remote -v` 就看得到 |
| 網址打錯、換 repo | — | `git remote set-url origin <網址>` | 沒有輸出；`git remote -v` 顯示新網址 |
| 換名字 | — | `git remote rename origin backup` | branch 追蹤的對象跟著變成 `backup/main` [G55] |
| 拿掉 | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）的 **Git: Remove Remote** [V1] | `git remote remove origin` | 只拿掉本機記的網址；GitHub 上的 repo 和本機 commit 都還在 [G57] |

實測輸出（節錄；實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git remote -v
origin	https://github.com/<帳號>/<repo>.git (fetch)
origin	https://github.com/<帳號>/<repo>.git (push)

$ git remote add origin https://github.com/<帳號>/<repo>.git
error: remote origin already exists.

$ git remote set-url origin <打錯的網址>
$ git push -u origin main
fatal: '<打錯的網址>' does not appear to be a git repository
fatal: Could not read from remote repository.
（上面兩行是遠端為本機資料夾時的訊息）

$ git remote rename origin backup
$ git branch -vv
* main 3e193f9 [backup/main] 初始版本

$ git remote remove backup
$ git remote set-url origin https://github.com/<帳號>/<repo>.git
error: No such remote 'origin'
```

## 常見狀況

- [第一次 push 失敗（src refspec、unrelated histories）](git-first-push.md)
- [找不到遠端 repo（Repository not found）](git-repo-not-found.md)
- [GitHub 上看不到 commit（Publish、Sync Changes）](git-publish.md)

## 來源

- [G55] git-remote — <https://git-scm.com/docs/git-remote>（官方）
- [G56] git-clone — <https://git-scm.com/docs/git-clone>（官方）
- [G57] GitHub Docs：Managing remote repositories — <https://docs.github.com/en/get-started/git-basics/managing-remote-repositories>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
