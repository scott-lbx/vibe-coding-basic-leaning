---
slug: git-who
type: problem
title: Please tell me who you are／push 會公開 email
area: git
rhino: []
errors:
  - "Author identity unknown"
  - "*** Please tell me who you are."
  - "fatal: unable to auto-detect email address"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, G9, G8]
priority: P1
related: [git-setup, git-commit, git-publish]
---

# Please tell me who you are／push 會公開 email

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="沒設身分不能 commit；設好 noreply 信箱後可以 commit，真實信箱的 commit 改作者後才能 push">
<rect class="zone" x="16" y="40" width="430" height="230" rx="6"/>
<text x="231" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="470" y="40" width="234" height="230" rx="6"/>
<text x="587" y="30" text-anchor="middle">GitHub</text>
<text class="sub" x="126" y="68" text-anchor="middle">身分（git config）</text>
<rect class="box local" x="36" y="78" width="180" height="94" rx="6" data-hl="1"/>
<use class="local" xlink:href="#i-user" x="44" y="100" width="40" height="40"/>
<text x="94" y="112">名字</text>
<text x="94" y="148">信箱</text>
<text class="big bad" x="150" y="113" data-s="1-3">？</text>
<text class="big bad" x="150" y="149" data-s="1-3">？</text>
<text class="sub ok" x="136" y="112" data-s="4">你的名字</text>
<text class="mono ok" x="136" y="148" data-s="4">noreply</text>
<path class="arrow" d="M218 125 H 300" marker-end="url(#a-arrow)"/>
<circle class="node" cx="320" cy="125" r="14"/>
<circle class="node ok" cx="320" cy="125" r="14" data-s="4"/>
<text class="mono" x="320" y="164" text-anchor="middle">commit</text>
<g data-s="2-3">
<use class="bad" xlink:href="#i-no" x="296" y="101" width="48" height="48"/>
<text class="sub bad" x="320" y="195" text-anchor="middle">Please tell me who you are</text>
</g>
<text class="sub ok" x="320" y="195" text-anchor="middle" data-s="=4">commit 成功</text>
<use class="remote" xlink:href="#i-cloud" x="548" y="85" width="80" height="80"/>
<g data-s="3">
<use class="remote" xlink:href="#i-key" x="565" y="170" width="44" height="44" data-hl="3"/>
<text class="sub remote" x="587" y="232" text-anchor="middle">noreply 地址</text>
</g>
<g data-s="=3">
<path class="arrow remote flow" d="M560 200 C 470 260, 240 250, 160 176" marker-end="url(#a-arrow-remote)"/>
<text class="sub remote" x="356" y="262" text-anchor="middle">複製到 git config</text>
</g>
<g data-s="=5">
<path class="arrow bad" d="M336 125 H 494" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="500" y="107" width="36" height="36"/>
<text class="sub bad" x="320" y="195" text-anchor="middle">作者是真實信箱</text>
<text class="sub bad" x="587" y="70" text-anchor="middle">push 被擋下</text>
</g>
<g data-s="6">
<path class="arrow ok flow" d="M336 125 H 548" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="440" y="115" text-anchor="middle">push</text>
<text class="sub ok" x="320" y="195" text-anchor="middle">--amend 改成新信箱</text>
<text class="sub ok" x="587" y="70" text-anchor="middle">收到 commit</text>
</g>
</svg>
<ol class="anim-steps">
<li>每個 commit 都要記名字與信箱。</li>
<li>這台電腦還沒設，Git 不讓你 commit：<code>Please tell me who you are</code>。</li>
<li>到 GitHub 勾 <b>Keep my email addresses private</b>，複製 noreply 地址。</li>
<li>用 <code>git config</code> 設好名字與 noreply 信箱，再 commit 就成功。</li>
<li>另一種：最新 commit 的作者是真實信箱，push 被 GitHub 擋下。</li>
<li>用 <code>--amend --reset-author</code> 把它改成新信箱，再 push。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機 commit 出現 Author identity unknown，設好 user.name 與 user.email 後重新 commit，push 被擋時用 --amend 改作者">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<text class="t" x="48" y="56">git commit</text>
<g>
<text class="t-err" x="16" y="76">Author identity unknown</text>
<text class="t-err" x="16" y="94">*** Please tell me who you are.</text>
<text class="t-dim" x="16" y="112">Run</text>
<text class="t-dim" x="32" y="130">git config --global user.email "you@example.com"</text>
<text class="t-dim" x="32" y="148">git config --global user.name "Your Name"</text>
<text class="t-err" x="16" y="166">fatal: unable to auto-detect email address (got '&lt;使用者&gt;@&lt;電腦名&gt;.(none)')</text>
<rect x="10" y="62" width="540" height="110" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="1"/>
</g>
<g data-s="2">
<text class="t-prompt" x="16" y="198">PS&gt;</text>
<text class="t" x="48" y="198">git config --global user.name "你的名字"</text>
<text class="t-prompt" x="16" y="218">PS&gt;</text>
<text class="t" x="48" y="218">git config --global user.email "ID+帳號@users.noreply.github.com"</text>
<rect x="10" y="184" width="500" height="40" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
</g>
<g data-s="3">
<text class="t-prompt" x="16" y="246">PS&gt;</text>
<text class="t" x="48" y="246">git commit</text>
<rect x="16" y="256" width="220" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="232" width="240" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="3"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="292">PS&gt;</text>
<text class="t" x="48" y="292">git commit --amend --reset-author --no-edit</text>
<rect x="16" y="302" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="278" width="360" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="336">PS&gt;</text>
<text class="t" x="48" y="336">git push</text>
<rect x="16" y="346" width="240" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="322" width="260" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="5"/>
<text class="t-prompt" x="16" y="380">PS&gt;</text>
<rect class="t-caret" x="48" y="370" width="7" height="13"/>
</g>
<g data-s="=1"><circle class="v-click" cx="330" cy="100" r="14"/></g>
<g data-at="1:218,-242 2:408,-130 3:28,-92 4:268,-46">
<path class="v-cursor" transform="translate(112,342)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>終端機打 <code>git commit</code>，被擋下：<code>Please tell me who you are.</code></li>
<li>設好 <code>user.name</code> 與 noreply 的 <code>user.email</code>，整台電腦只要做一次。</li>
<li>重打 <code>git commit</code>，這次就過了。</li>
<li>如果是 push 被擋：<code>--amend --reset-author</code> 把最新 commit 改成新信箱。</li>
<li>再 <code>git push</code>：GitHub 只檢查最新的 commit。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code｜按 Commit 後｜框錯誤對話框</div>

在終端機 commit 會看到：

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got '<使用者>@<電腦名>.(none)')
```

另一種情況是 commit 成功、push 時被 GitHub 擋下，說會公開你的私人 email（錯誤原文未驗證）。

## 原因

每個 commit 都要記名字與信箱，這台電腦還沒設，Git 就不讓你 commit。push 被擋則是你在 GitHub 開了 **Block command line pushes that expose my email**，而最新 commit 的作者信箱是你的真實信箱 [G9]。

## 解法

1. 到 GitHub 右上頭像 > **Settings** > **Emails**，勾 **Keep my email addresses private**，複製下方的 noreply 地址。
2. 在終端機設好名字與 noreply 信箱（第一段指令），整台電腦只要做一次。
3. 回 VS Code 再按一次 **Commit**，或在終端機重打 `git commit`。
4. 如果是 push 被擋：GitHub 只檢查最新的 commit [G9]，用第二段指令把它改成新信箱再 push。

```powershell
git config --global user.name "你的名字"
git config --global user.email "ID+帳號@users.noreply.github.com"
```

```powershell
git commit --amend --reset-author --no-edit
git push
```

## 預防

裝好 Git 就照 [裝好 Git 先設](git-setup.md) 設定身分。

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G9] GitHub Docs：Blocking command line pushes that expose your personal email address — <https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address>（官方）
- [G8] GitHub Docs：Email addresses reference — <https://docs.github.com/en/account-and-profile/reference/email-addresses-reference>（官方）
