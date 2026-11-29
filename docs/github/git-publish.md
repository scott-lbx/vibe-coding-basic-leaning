---
slug: git-publish
type: problem
title: "GitHub 上看不到 commit（Publish、Sync Changes）"
area: github
rhino: []
errors:
  - "Your branch is ahead of 'origin/main' by 1 commit."
  - "has no upstream branch"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V1, V4, G20]
priority: P1
related: [github-first-upload, git-rejected, git-first-push, git-login, git-commit]
---

# GitHub 上看不到 commit（Publish、Sync Changes）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="新的 commit 只在電腦裡；依情況按 Publish to GitHub、Publish Branch 或 Sync Changes 送上 GitHub">
<rect class="zone" x="16" y="40" width="220" height="230" rx="6"/>
<text x="126" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="484" y="40" width="220" height="230" rx="6" data-hl="5"/>
<text x="594" y="30" text-anchor="middle">GitHub</text>
<path class="line" d="M40 150 H 210"/>
<circle class="node" cx="60" cy="150" r="10"/>
<circle class="node" cx="120" cy="150" r="10"/>
<circle class="node local" cx="180" cy="150" r="12" data-hl="1"/>
<text class="local" x="180" y="126" text-anchor="middle" data-s="1-4">↑1</text>
<text class="sub" x="126" y="250" text-anchor="middle" data-s="1-4">commit 只在這裡</text>
<text class="sub ok" x="126" y="250" text-anchor="middle" data-s="5">已經送上去</text>
<path class="line" d="M508 150 H 680"/>
<circle class="node remote" cx="530" cy="150" r="10"/>
<circle class="node remote" cx="590" cy="150" r="10"/>
<circle class="thin" cx="650" cy="150" r="10" style="stroke-dasharray:4 3" data-s="1-4"/>
<circle class="node ok" cx="650" cy="150" r="12" data-s="5"/>
<text class="sub bad" x="594" y="250" text-anchor="middle" data-s="1-4">網頁看不到</text>
<text class="sub ok" x="594" y="250" text-anchor="middle" data-s="5">網頁看得到</text>
<g data-s="2">
<rect class="box" x="256" y="50" width="208" height="50" rx="6" data-hl="2"/>
<text x="360" y="72" text-anchor="middle">Publish to GitHub</text>
<text class="sub" x="360" y="90" text-anchor="middle">還沒接 GitHub：新建 repo</text>
</g>
<g data-s="3">
<rect class="box" x="256" y="120" width="208" height="50" rx="6" data-hl="3"/>
<text x="360" y="142" text-anchor="middle">Publish Branch</text>
<text class="sub" x="360" y="160" text-anchor="middle">新 branch：設好追蹤</text>
</g>
<g data-s="4">
<rect class="box" x="256" y="190" width="208" height="50" rx="6" data-hl="4"/>
<text x="360" y="212" text-anchor="middle">Sync Changes ↑1</text>
<text class="sub" x="360" y="230" text-anchor="middle">先 pull 再 push</text>
</g>
<g data-s="=2">
<path class="arrow ok flow" d="M194 150 C 225 150, 225 75, 254 75" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M466 75 C 520 75, 640 100, 650 134" marker-end="url(#a-arrow-ok)"/>
</g>
<g data-s="=3">
<path class="arrow ok flow" d="M194 150 C 225 150, 225 145, 254 145" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M466 145 C 520 120, 600 100, 645 137" marker-end="url(#a-arrow-ok)"/>
</g>
<g data-s="4">
<path class="arrow ok flow" d="M194 150 C 225 150, 225 215, 254 215" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M466 215 C 540 215, 650 200, 650 166" marker-end="url(#a-arrow-ok)"/>
</g>
</svg>
<ol class="anim-steps">
<li>commit 只存在你的電腦，要 push（送上 GitHub）網頁才看得到。</li>
<li>還沒接 GitHub：用 <b>Publish to GitHub</b>，新建 repo 並上傳。</li>
<li>新開的 branch：按 <b>Publish Branch</b>，和 GitHub 上的 branch 接上。</li>
<li>已經接上：按 <b>Sync Changes ↑1</b>，先 pull 再 push。</li>
<li>GitHub 和電腦一樣了：狀態列沒有 ↑ 數字。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 的 Source Control 按鈕依序是 Publish to GitHub、Publish Branch、Sync Changes，狀態列顯示 ↑1">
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
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="150" height="8" rx="2"/>
<g data-s="1-4">
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2" data-hl="4"/>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="1-2">Publish to GitHub</text>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="=3">Publish Branch</text>
<text class="v-btn-t" x="173" y="118" text-anchor="middle" data-s="=4">Sync Changes ↑1</text>
</g>
<g data-s="5">
<rect class="v-input" x="58" y="100" width="230" height="28" rx="2"/>
<rect class="v-code" x="143" y="110" width="60" height="8" rx="2"/>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="138" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="80" height="8" rx="2"/>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="120" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="260" height="9" rx="2"/>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text><rect class="v-code" x="336" y="140" width="210" height="9" rx="2"/>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><rect class="v-code" x="336" y="160" width="300" height="9" rx="2"/>
<text class="v-dim" x="322" y="188" text-anchor="end">6</text>
<text class="v-dim" x="322" y="208" text-anchor="end">7</text><rect class="v-code2" x="336" y="200" width="90" height="9" rx="2"/>
<g data-s="=2">
<rect class="m-box" x="200" y="34" width="320" height="74" rx="4"/>
<rect class="m-sel" x="204" y="42" width="312" height="26" rx="3"/>
<text class="m-t" x="216" y="60">private</text>
<text class="m-t" x="216" y="92">public</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412" data-s="1-2">⎇ main</text>
<text class="v-status-t" x="14" y="412" data-s="3">⎇ feat</text>
<text class="v-status-t" x="80" y="412" data-s="3">⟳</text>
<text class="v-status-t" x="94" y="412" data-s="=4">↑1</text>
<rect x="74" y="399" width="40" height="18" rx="3" style="fill:none;stroke:none" stroke-width="2" data-hl="4"/>
<g data-s="=1"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="300" cy="54" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-at="2:127,-60 4:-85,290">
<path class="v-cursor" transform="translate(173,114)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>還沒接 GitHub：Source Control 顯示 <b>Publish to GitHub</b>，按下去（未驗證）。</li>
<li>選 private 或 public，VS Code 在 GitHub 新建 repo 並上傳。</li>
<li>新開 branch 時按鈕變 <b>Publish Branch</b>（未驗證），按一次就和 GitHub 接上。</li>
<li>之後 commit，按鈕變 <b>Sync Changes ↑1</b>，狀態列也有 ↑1。</li>
<li>按下去：先 pull 再 push；狀態列沒有 ↑ 數字，就都送上去了。</li>
</ol>
</div>
</figure>

## 你會看到

在終端機會看到其中一種：

```text
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
```

```text
$ git push
fatal: The current branch feat has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin feat
```

## 原因

commit 只存在你的電腦，要 push（送上 GitHub）之後網頁才看得到。新開的 branch 還沒有追蹤的遠端 branch（GitHub 上對應的那一條），第一次要先 publish。

## 解法

1. 還沒接 GitHub：Source Control 顯示 **Publish to GitHub** 就按下去（未驗證），或從 **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）跑 **Publish to GitHub**，選 private 或 public 後 VS Code 會在 GitHub 新建 repo 並上傳 [V1]，完整步驟見[第一次上傳到 GitHub](github-first-upload.md)。
2. 新 branch：Source Control 顯示 **Publish Branch** 就按下去（未驗證），或按狀態列的 **Publish Branch** [V1]，這條 branch 就送上 GitHub 並設好追蹤；終端機用下面第一行。
3. 顯示 **Sync Changes ↑1**：按下去，VS Code 會先 pull 再 push，狀態列 ↑ 是待送出、↓ 是待拉下的 commit 數 [V1]。
4. 重新整理 GitHub 網頁確認，終端機 `git status` 顯示 `up to date with 'origin/main'` 就對了。

```powershell
git push -u origin feat
git push
```

**Publish to GitHub** 會在 GitHub 新建一個 repo；GitHub 上已經有這個 repo 就不要用，改加 remote，見[遠端 repo](github-remote.md) [V1]。另外看到的 **Fetch** 只查 GitHub 有沒有新的 commit，不會動你的檔。

## 預防

收工前看一眼狀態列，沒有 ↑ 數字才算都送上去了。

## 來源

- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [V4] VS Code：Source control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [G20] GitHub Docs：Pushing changes to GitHub — <https://docs.github.com/en/desktop/making-changes-in-a-branch/pushing-changes-to-github-from-github-desktop>（官方）
