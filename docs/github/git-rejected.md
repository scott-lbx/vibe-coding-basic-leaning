---
slug: git-rejected
type: problem
title: "push 被拒（rejected、fetch first）"
area: github
rhino: []
errors:
  - "! [rejected]        main -> main (fetch first)"
  - "error: failed to push some refs to"
  - "hint: Updates were rejected because the remote contains work that you do not"
  - "! [rejected] main -> main (non-fast-forward)"
errors_when: "之後的 push"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-28
sources: [L1, G20]
priority: P1
related: [git-publish, git-conflict, git-overwritten]
---

# push 被拒（rejected、fetch first）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="GitHub 有電腦沒有的 commit，push 被拒；pull 下來自動合併後再 push 就上去了">
<rect class="zone" x="16" y="40" width="688" height="84" rx="6"/>
<text class="remote" x="28" y="62">GitHub</text>
<rect class="zone" x="16" y="150" width="688" height="120" rx="6"/>
<text class="local" x="28" y="172">你的電腦</text>
<path class="line" d="M130 86 H 300"/>
<circle class="node" cx="150" cy="86" r="10"/>
<circle class="node" cx="220" cy="86" r="10"/>
<circle class="node remote" cx="300" cy="86" r="12" data-hl="1"/>
<text class="sub remote" x="300" y="66" text-anchor="middle">另一台或網頁改的</text>
<path class="line" d="M130 236 H 300"/>
<circle class="node" cx="150" cy="236" r="10"/>
<circle class="node" cx="220" cy="236" r="10"/>
<circle class="node local" cx="300" cy="236" r="12" data-hl="2"/>
<text class="sub local" x="300" y="262" text-anchor="middle">你的新 commit</text>
<g data-s="=2">
<path class="arrow bad" d="M306 224 C 330 180, 340 150, 340 130" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="322" y="90" width="36" height="36"/>
<text class="sub bad" x="560" y="142" text-anchor="middle">rejected（fetch first）</text>
</g>
<g data-s="3">
<path class="line" d="M220 236 C 260 236, 300 186, 348 186"/>
<circle class="node remote" cx="360" cy="186" r="12"/>
<path class="arrow remote flow" d="M306 98 C 330 130, 350 150, 358 170" marker-end="url(#a-arrow-remote)"/>
<text class="sub remote" x="380" y="142" text-anchor="middle">pull</text>
</g>
<g data-s="4">
<path class="line" d="M312 236 H 418"/>
<path class="line" d="M372 186 C 400 186, 410 230, 420 233"/>
<circle class="node ok" cx="430" cy="236" r="12" data-hl="4"/>
<text class="sub ok" x="430" y="262" text-anchor="middle">自動合併</text>
</g>
<g data-s="5">
<path class="line" d="M312 86 H 418"/>
<circle class="node ok" cx="430" cy="86" r="12"/>
<path class="arrow ok flow" d="M430 222 V 102" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="520" y="142" text-anchor="middle">push 成功</text>
</g>
</svg>
<ol class="anim-steps">
<li>GitHub 上有你電腦裡還沒有的 commit：另一台電腦或網頁上改的。</li>
<li>這時 push 會被拒：<code>rejected（fetch first）</code>，Git 不讓你蓋掉它。</li>
<li>先 commit 手上的修改，再 <b>Sync Changes</b> 或 <code>git pull</code> 把它拉下來。</li>
<li>沒有衝突的話，pull 完會自動合併。</li>
<li>再按一次 <b>Sync Changes</b>（或 <code>git push</code>）就上去了。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 按 Sync Changes 失敗跳出錯誤對話框，終端機顯示 rejected；pull 後再 Sync Changes 就上去了">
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
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2" data-hl="3"/>
<text class="v-btn-t" x="173" y="118" text-anchor="middle">Sync Changes</text>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="138" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="80" height="8" rx="2"/>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="120" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="260" height="9" rx="2"/>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text><rect class="v-code" x="336" y="140" width="210" height="9" rx="2"/>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><rect class="v-code" x="336" y="160" width="300" height="9" rx="2"/>
<rect class="v-bar" x="300" y="210" width="419.5" height="22"/>
<rect class="v-code" x="310" y="217" width="60" height="7" rx="2"/>
<rect class="t-bg" x="300.5" y="232" width="419" height="164"/>
<g data-s="2">
<text class="t-prompt" x="310" y="250">PS&gt;</text>
<text class="t" x="342" y="250">git push</text>
<text class="t-err" x="310" y="266">! [rejected] main -&gt; main (fetch first)</text>
<text class="t-err" x="310" y="282">error: failed to push some refs to '...'</text>
<text class="t-dim" x="310" y="298">hint: Updates were rejected because the…</text>
<rect x="304" y="256" width="310" height="48" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
</g>
<g data-s="3">
<text class="t-prompt" x="310" y="320">PS&gt;</text>
<text class="t" x="342" y="320">git pull</text>
</g>
<rect x="310" y="328" width="220" height="8" rx="2" style="fill:#3a3a3a" data-s="4"/>
<rect x="304" y="308" width="240" height="34" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
<g data-s="5">
<text class="t-prompt" x="310" y="356">PS&gt;</text>
<text class="t" x="342" y="356">git push</text>
<rect x="310" y="364" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="=1">
<rect class="m-box" x="330" y="76" width="340" height="114" rx="4"/>
<use xlink:href="#i-warn" x="346" y="92" width="36" height="36" style="color:#b4474a"/>
<rect class="v-code" x="394" y="100" width="240" height="8" rx="2"/>
<rect class="v-code" x="394" y="116" width="200" height="8" rx="2"/>
<rect class="v-code" x="394" y="132" width="160" height="8" rx="2"/>
<rect class="v-btn" x="480" y="154" width="80" height="24" rx="2"/>
<rect x="500" y="162" width="40" height="7" rx="2" style="fill:#ffffff;opacity:.7"/>
<rect class="v-input" x="570" y="154" width="84" height="24" rx="2"/>
<rect class="v-code" x="590" y="162" width="44" height="7" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<text class="v-status-t" x="70" y="412">⟳</text>
<g data-s="=1"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-at="2:327,162 4:247,216">
<path class="v-cursor" transform="translate(173,114)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>按 <b>Sync Changes</b> 或 push 失敗，VS Code 跳出錯誤對話框。</li>
<li>終端機的訊息是 <code>! [rejected] … (fetch first)</code>。</li>
<li>手上有修改就先 commit，再按 <b>Sync Changes</b>（或 <code>git pull</code>）。</li>
<li>沒有衝突的話，pull 完會自動合併。</li>
<li>再按一次 <b>Sync Changes</b>（或 <code>git push</code>）就上去了。</li>
</ol>
</div>
</figure>

## 你會看到

在終端機會看到：

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '...'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally.
```

括號裡是 `(non-fast-forward)` 時，是你用 reset 或 rebase 改寫了已經 push 的 commit，一樣會被拒，見[復原的三種方式](../git/git-restore.md)與[重接分支](../branch/git-rebase.md)。

## 原因

GitHub 上有你電腦裡還沒有的 commit，通常是你在另一台電腦、或在 GitHub 網頁上改過。Git 不讓你直接蓋掉它。

## 解法

1. 先把手上的修改 commit 起來。
2. 在 VS Code 的 Source Control 按 **Sync Changes**；終端機的話打 `git pull`。
3. 沒有衝突：pull 完會自動合併，再按一次 **Sync Changes**（或 `git push`）就上去了；終端機若跳出黑底編輯畫面，見 [無害的警告](../git/git-harmless.md)。
4. 出現衝突：照 [文字檔衝突](../conflict/git-conflict.md) 處理，`.gh` 檔看 [.gh 檔衝突](../conflict/git-conflict-gh.md)。

```powershell
git pull
git push
```

## 預防

開始工作前先按一次 **Sync Changes**（或 `git pull`）。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G20] GitHub Docs：Pushing changes to GitHub — <https://docs.github.com/en/desktop/making-changes-in-a-branch/pushing-changes-to-github-from-github-desktop>（官方）
