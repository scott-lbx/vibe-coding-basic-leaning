---
slug: github-push
type: concept
title: "上傳 commit（push）"
area: github
rhino: []
errors:
  - "fatal: The current branch main has no upstream branch."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G60, G63, V1]
priority: P1
related: [github-first-upload, git-publish, git-rejected, git-first-push, github-pull, git-login]
---

# 上傳 commit（push）

**push 把電腦裡的新 commit 送上 GitHub；第一次加 -u，記住追蹤的遠端 branch。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="push 流程：還沒設追蹤的遠端 branch 時 push 失敗，push -u 上傳並記住追蹤的對象，之後只打 git push">
<rect class="zone" x="16" y="40" width="220" height="200" rx="6" data-hl="1"/>
<text x="126" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="484" y="40" width="220" height="200" rx="6" data-hl="5"/>
<text x="594" y="30" text-anchor="middle">GitHub（origin）</text>
<text class="sub" x="126" y="200" text-anchor="middle">main</text>
<text class="sub" x="594" y="200" text-anchor="middle">main</text>
<path class="line" d="M40 150 H 160"/>
<path class="line" d="M160 150 H 210" data-s="4"/>
<circle class="node" cx="60" cy="150" r="10"/>
<circle class="node" cx="110" cy="150" r="10"/>
<circle class="node local" cx="160" cy="150" r="12" data-hl="1"/>
<circle class="node local" cx="210" cy="150" r="12" data-s="4" data-hl="4"/>
<path class="line" d="M508 150 H 580"/>
<path class="line" d="M580 150 H 630" data-s="3"/>
<path class="line" d="M630 150 H 680" data-s="4"/>
<circle class="node remote" cx="530" cy="150" r="10"/>
<circle class="node remote" cx="580" cy="150" r="10"/>
<circle class="thin" cx="630" cy="150" r="10" style="stroke-dasharray:4 3" data-s="1-2"/>
<circle class="node ok" cx="630" cy="150" r="12" data-s="3"/>
<circle class="node ok" cx="680" cy="150" r="12" data-s="4"/>
<g data-s="=2">
<path class="arrow bad" d="M172 140 C 230 90, 300 90, 340 110" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="346" y="92" width="32" height="32"/>
</g>
<path class="arrow ok flow" d="M172 140 C 280 70, 520 70, 620 138" marker-end="url(#a-arrow-ok)" data-s="=3"/>
<path class="arrow ok flow" d="M222 140 C 330 70, 570 70, 670 138" marker-end="url(#a-arrow-ok)" data-s="=4"/>
<rect class="box" x="248" y="180" width="224" height="60" rx="6" data-s="2" data-hl="2-4"/>
<text class="mono bad" x="360" y="205" text-anchor="middle" data-s="=2">git push</text>
<text class="sub bad" x="360" y="228" text-anchor="middle" data-s="=2">has no upstream branch</text>
<text class="mono" x="360" y="205" text-anchor="middle" data-s="=3">git push -u origin main</text>
<text class="sub ok" x="360" y="228" text-anchor="middle" data-s="=3">上傳並記住追蹤的遠端 branch</text>
<text class="mono" x="360" y="205" text-anchor="middle" data-s="=4">git push</text>
<text class="sub ok" x="360" y="228" text-anchor="middle" data-s="=4">照記住的對象送上去</text>
<text class="mono ok" x="360" y="205" text-anchor="middle" data-s="5">git status</text>
<text class="sub ok" x="360" y="228" text-anchor="middle" data-s="5">up to date with 'origin/main'</text>
<text class="sub" x="126" y="266" text-anchor="middle" data-s="1-2">新 commit 只在這裡</text>
<text class="sub ok" x="126" y="266" text-anchor="middle" data-s="3">已經送上去</text>
<text class="sub bad" x="594" y="266" text-anchor="middle" data-s="1-2">網頁看不到</text>
<text class="sub ok" x="594" y="266" text-anchor="middle" data-s="3">網頁看得到</text>
<text class="sub" x="360" y="266" text-anchor="middle" data-s="3">追蹤：main ↔ origin/main</text>
</svg>
<ol class="anim-steps">
<li>你 commit 了，新的 commit 只在電腦裡，GitHub 還看不到。</li>
<li>還沒設追蹤的遠端 branch 就打 <code>git push</code>：Git 不知道送去哪，停下來。</li>
<li>第一次打 <code>git push -u origin main</code>：上傳，並記住 main 追蹤 origin/main。</li>
<li>之後再 commit，只打 <code>git push</code> 就照記住的對象送上去。</li>
<li><code>git status</code> 顯示 up to date：兩邊一樣了。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：git push 出現 has no upstream branch 而失敗，改打 git push -u origin main，之後 git status 顯示領先，再 git push">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<text class="t-prompt" x="14" y="56">PS&gt;</text><text class="t" x="46" y="56">git push</text>
<rect x="10" y="62" width="420" height="20" rx="3" style="fill:none" data-hl="1"/>
<text class="t-err" x="14" y="76">fatal: The current branch main has no upstream branch.</text>
<text class="t" x="14" y="94">To push the current branch and set the remote as upstream, use</text>
<rect x="10" y="100" width="300" height="20" rx="3" style="fill:none" data-hl="2"/>
<text class="t-warn" x="14" y="114">    git push --set-upstream origin main</text>
<rect x="14" y="126" width="380" height="9" rx="2" style="fill:#4a4a4a"/>
<g data-s="3">
<text class="t-prompt" x="14" y="160">PS&gt;</text><text class="t" x="46" y="160">git push -u origin main</text>
<rect x="10" y="166" width="340" height="20" rx="3" style="fill:none" data-hl="3"/>
<text class="t-ok" x="14" y="180">branch 'main' set up to track 'origin/main'.</text>
<text class="t" x="14" y="198">To</text><rect x="36" y="190" width="160" height="9" rx="2" style="fill:#4a4a4a"/>
<text class="t" x="14" y="216"> * [new branch]      main -&gt; main</text>
</g>
<g data-s="4">
<text class="t-prompt" x="14" y="250">PS&gt;</text><text class="t" x="46" y="250">git status</text>
<text class="t" x="14" y="268">On branch main</text>
<rect x="10" y="274" width="380" height="20" rx="3" style="fill:none" data-hl="4"/>
<text class="t-warn" x="14" y="288">Your branch is ahead of 'origin/main' by 1 commit.</text>
<rect x="14" y="300" width="260" height="9" rx="2" style="fill:#4a4a4a"/>
</g>
<g data-s="5">
<text class="t-prompt" x="14" y="334">PS&gt;</text><text class="t" x="46" y="334">git push</text>
<text class="t" x="14" y="352">To</text><rect x="36" y="344" width="160" height="9" rx="2" style="fill:#4a4a4a"/>
<rect x="10" y="358" width="270" height="20" rx="3" style="fill:none" data-hl="5"/>
<text class="t-ok" x="14" y="372">   3e193f9..83310d1  main -&gt; main</text>
<text class="t-prompt" x="14" y="400">PS&gt;</text>
<rect class="t-caret" x="46" y="390" width="7" height="13"/>
</g>
</svg>
<ol class="anim-steps">
<li>第一次直接打 <code>git push</code>：紅字 <code>has no upstream branch</code>。</li>
<li>下一行是 Git 建議的指令；<code>--set-upstream</code> 可簡寫成 <code>-u</code>。</li>
<li>打 <code>git push -u origin main</code>：看到 <code>set up to track</code>，接上了。</li>
<li>再 commit 一次，<code>git status</code> 顯示領先 1 個 commit。</li>
<li>只打 <code>git push</code>：出現 <code>main -&gt; main</code>，送上去了。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 第一次把 main 送上去 | 見[第一次上傳到 GitHub](github-first-upload.md) | `git push -u origin main` | `branch 'main' set up to track 'origin/main'.` |
| 之後每次 commit 完 | **Sync Changes**（先 pull 再 push），或 **More Actions**（**...**）→ **Push** [V1] | `git push` | `3e193f9..83310d1  main -> main` |
| 確認都送上去了 | 狀態列 ↑ 後面沒有數字 [V1] | `git status` | `Your branch is up to date with 'origin/main'.` |
| GitHub 上有你沒有的 commit | 見 [push 被拒](git-rejected.md) | `git pull` 再 `git push` | `! [rejected]        main -> main (fetch first)` |

`-u` 讓 main 記住追蹤的遠端 branch，設一次，之後只打 `git push` [G60]。push 只送已 commit 的內容 [V1]。不要強制 push；被拒時先 pull 再 push [V1]。

實測輸出（節錄；實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git push
fatal: The current branch main has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin main

…
$ git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/<帳號>/<repo>.git
 * [new branch]      main -> main
```

## 常見狀況

- [GitHub 上看不到 commit（Publish、Sync Changes）](git-publish.md)
- [push 被拒（rejected、fetch first）](git-rejected.md)
- [第一次 push 失敗（src refspec、unrelated histories）](git-first-push.md)
- [下載更新（fetch、pull）](github-pull.md)

## 來源

- [G60] git-push — <https://git-scm.com/docs/git-push>（官方）
- [G63] GitHub Docs：Pushing commits to a remote repository — <https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
