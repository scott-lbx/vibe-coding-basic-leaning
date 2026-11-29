---
slug: git-conflict-gh
type: problem
title: ".gh 衝突：Cannot merge binary files"
area: git
rhino: []
errors:
  - "warning: Cannot merge binary files: site.gh (HEAD vs. b2)"
  - "CONFLICT (content): Merge conflict in site.gh"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G22, G23]
priority: P1
related: [git-conflict, git-rejected, git-branch]
---

# .gh 衝突：Cannot merge binary files

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label=".gh 衝突：兩邊都改了二進位檔，Git 不會合，只能整個檔二選一">
<rect class="zone" x="16" y="40" width="200" height="190" rx="6"/>
<text x="116" y="30" text-anchor="middle">目前 branch</text>
<text class="sub" x="116" y="252" text-anchor="middle">我們的（ours）</text>
<rect class="zone" x="240" y="40" width="240" height="190" rx="6" data-hl="2"/>
<text x="360" y="30" text-anchor="middle">合併結果</text>
<rect class="zone" x="504" y="40" width="200" height="190" rx="6"/>
<text x="604" y="30" text-anchor="middle">要合進來的 b2</text>
<text class="sub" x="604" y="252" text-anchor="middle">他們的（theirs）</text>
<g class="local">
<use xlink:href="#i-file-gh" x="88" y="66" width="56" height="56"/>
<text class="sub" x="116" y="140" text-anchor="middle">site.gh</text>
</g>
<use xlink:href="#i-file-gh" x="576" y="66" width="56" height="56"/>
<text class="sub" x="604" y="140" text-anchor="middle">site.gh</text>
<g data-s="1-2">
<path class="arrow" d="M146 94 H 300" marker-end="url(#a-arrow)"/>
<path class="arrow" d="M574 94 H 420" marker-end="url(#a-arrow)"/>
</g>
<text class="sub" x="360" y="100" text-anchor="middle" data-s="=1">合成一個？</text>
<g data-s="=2">
<use class="bad" xlink:href="#i-no" x="332" y="60" width="56" height="56"/>
<text class="bad" x="360" y="140" text-anchor="middle">看不出差異</text>
<text class="sub" x="360" y="160" text-anchor="middle">.gh 是二進位檔</text>
</g>
<g data-s="=3">
<path class="thin" d="M146 94 H 300" marker-end="url(#a-arrow-mute)"/>
<path class="thin" d="M574 94 H 420" marker-end="url(#a-arrow-mute)"/>
<text class="mono" x="228" y="82" text-anchor="middle">--ours</text>
<text class="bad" x="360" y="100" text-anchor="middle">二選一</text>
</g>
<text class="mono" x="492" y="82" text-anchor="middle" data-s="3">--theirs</text>
<g data-s="4">
<path class="arrow ok flow" d="M574 94 H 396" marker-end="url(#a-arrow-ok)"/>
<use xlink:href="#i-file-gh" x="332" y="66" width="56" height="56"/>
<use class="ok" xlink:href="#i-ok" x="380" y="56" width="28" height="28"/>
<text class="sub" x="360" y="140" text-anchor="middle">site.gh（b2 的）</text>
<text class="sub ok" x="360" y="180" text-anchor="middle">add＋commit 完成</text>
<text class="sub bad" x="116" y="162" text-anchor="middle">改動被捨棄</text>
</g>
<g class="ok" data-s="5">
<use xlink:href="#i-gh-comp" x="52" y="174" width="40" height="40"/>
<text class="sub ok" x="98" y="199">在 GH 重做</text>
</g>
</svg>
<ol class="anim-steps">
<li>兩條 branch 都改了 site.gh，合併時 Git 要把兩份合成一個。</li>
<li>.gh 是二進位檔，Git 看不出兩邊各改了哪個電池，不會幫你合。</li>
<li>只能整個檔二選一：<code>--ours</code> 留目前這條，<code>--theirs</code> 留 b2。</li>
<li>留 b2 的就 <code>git add</code>、<code>git commit</code>；另一邊的改動被捨棄。</li>
<li>在 GH 打開 site.gh，把被捨棄那邊的改動重做一次。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：終端機 merge 出現 .gh 衝突，Merge Changes 沒有 Accept，用 checkout --theirs 二選一後 add 與 commit">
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
<rect class="v-side" x="46.5" y="30" width="213.5" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="190" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="110" height="8" rx="2"/>
<g data-s="1-3">
<text class="v-dim" x="58" y="120">⌄</text>
<text x="72" y="120" style="font-weight:700;font-size:11px">Merge Changes</text>
<text class="v-dim" x="248" y="120" text-anchor="end">1</text>
<rect class="v-row" x="50" y="128" width="206" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file-gh" x="66" y="130" width="17" height="17"/>
<text x="88" y="143">site.gh</text>
</g>
<rect class="v-bar" x="260" y="30" width="459.5" height="30"/>
<rect class="t-bg" x="260" y="210" width="459.5" height="186"/>
<text class="t-prompt" x="272" y="250">$</text><text class="t" x="286" y="250">git merge b2</text>
<text class="t-warn" x="272" y="267">warning: Cannot merge binary files: site.gh (HEAD vs. b2)</text>
<text class="t" x="272" y="284">Auto-merging site.gh</text>
<text class="t-err" x="272" y="301">CONFLICT (content): Merge conflict in site.gh</text>
<text class="t" x="272" y="318">Automatic merge failed; fix conflicts and then…</text>
<rect x="266" y="255" width="446" height="68" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<g data-s="3">
<text class="t-prompt" x="272" y="335">$</text><text class="t" x="286" y="335">git checkout --theirs site.gh</text>
</g>
<g data-s="4">
<text class="t-prompt" x="272" y="352">$</text><text class="t" x="286" y="352">git add site.gh</text>
<text class="t-prompt" x="272" y="369">$</text><text class="t" x="286" y="369">git commit -m "merge: 採用 b2 的 site.gh"</text>
<rect x="272" y="379" width="230" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="420" cy="250" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="480" cy="335" r="12"/></g>
<g data-at="1:-100,-115 2:-370,-225 3:-40,-30">
<path class="v-cursor" transform="translate(520,365)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git merge b2</code>，出現 <code>Cannot merge binary files</code>。</li>
<li>左邊 <b>Merge Changes</b> 列出 site.gh，但沒有 Accept 可按。</li>
<li>留 b2 的：打 <code>git checkout --theirs site.gh</code>。</li>
<li>打 <code>git add site.gh</code>、<code>git commit</code>，完成合併。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code Source Control 的 Merge Changes 區｜.gh 衝突中｜標「沒有 Accept，只能二選一」</div>

在終端機會看到：

```text
$ git merge b2
warning: Cannot merge binary files: site.gh (HEAD vs. b2)
Auto-merging site.gh
CONFLICT (content): Merge conflict in site.gh
Automatic merge failed; fix conflicts and then commit the result.
```

`.gh` 會列在 **Merge Changes** 區，但檔案裡沒有 `<<<<<<<` 記號，也沒有 Accept 選項可按。

## 原因

`.gh` 是二進位檔（不是文字，用記事本打開是亂碼），Git 看不出兩邊各改了哪個電池，所以不會幫你合。只能整個檔二選一，被捨棄那邊的改動要自己在 GH 裡重做 [L1]。

## 解法

1. 先決定留哪一邊：ours 或 theirs，各指誰看下表。
2. 在終端機打下面兩段的其中一段，只選一個。
3. 再用 `git add`、`git commit` 完成合併。
4. 在 GH 打開 `.gh`，把被捨棄那邊的改動重做一次。

| 你打的指令 | `--ours`（我們的） | `--theirs`（他們的） |
|---|---|---|
| `git merge b2` | 目前所在的 branch（`HEAD` 那邊） | 要合進來的 `b2` |
| `git pull` 或 **Sync Changes** | 你電腦上的版本 | GitHub 上的版本 |

`git pull` 在 Git for Windows 預設是用合併（`pull.rebase=false`）[L1]，所以和 `git merge` 同一套說法。

留**目前這條 branch** 的（ours）：

```powershell
git checkout --ours site.gh
```

留**要合進來那條**的（theirs）：

```powershell
git checkout --theirs site.gh
```

選完其中一個，再：

```powershell
git add site.gh
git commit -m "merge: 採用 b2 的 site.gh"
```

## 預防

同一個 `.gh` 一次只在一條 branch 上改，分組時一人負責一個 `.gh`，邏輯放 `.cs`／`.py`。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G22] McNeel Discourse：Version control for GH — <https://discourse.mcneel.com/t/version-control-for-gh/128645>（單一來源）
- [G23] Software Carpentry：Conflicts — <https://swcarpentry.github.io/git-novice/09-conflict.html>（課程）
