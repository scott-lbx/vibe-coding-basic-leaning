---
slug: git-setup
type: concept
title: 裝好 Git 先設：版本、編輯器、身分（noreply）
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [L1, G2, G4, G5, G8, G9, G30]
priority: P1
related: [git-who, git-harmless, git-first-push, win-not-found]
---

# 裝好 Git 先設：版本、編輯器、身分（noreply）

**裝 Git for Windows 2.56.1 以上，編輯器選 VS Code，再設好主線名稱與 noreply 信箱；整台電腦只做一次。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="裝好 Git 後的五項設定：版本、編輯器、主線名稱、中文檔名、身分，整台電腦只做一次">
<rect class="zone" x="16" y="40" width="184" height="220" rx="6" data-hl="6"/>
<text x="108" y="30" text-anchor="middle">這台電腦</text>
<use class="local" xlink:href="#i-laptop" x="56" y="70" width="104" height="104"/>
<g data-s="6">
<use class="ok" xlink:href="#i-ok" x="88" y="178" width="40" height="40"/>
<text class="sub ok" x="108" y="240" text-anchor="middle">整台電腦只做一次</text>
</g>
<g data-s="1">
<path class="thin" d="M170 120 C 200 120, 200 59, 230 59"/>
<rect class="box" x="230" y="40" width="474" height="38" rx="4" data-hl="1"/>
<use class="local" xlink:href="#i-terminal" x="240" y="45" width="28" height="28"/>
<text x="280" y="65">版本</text>
<text class="mono" x="372" y="64">git --version</text>
<text class="sub" x="500" y="64">2.56.1 以上</text>
<use class="ok" xlink:href="#i-ok" x="668" y="45" width="28" height="28"/>
</g>
<g data-s="2">
<path class="thin" d="M170 122 C 200 122, 200 103, 230 103"/>
<rect class="box" x="230" y="84" width="474" height="38" rx="4" data-hl="2"/>
<use class="local" xlink:href="#i-editor" x="240" y="89" width="28" height="28"/>
<text x="280" y="109">編輯器</text>
<text x="372" y="109">VS Code</text>
<text class="sub" x="500" y="108">不會跳出 Vim</text>
<use class="ok" xlink:href="#i-ok" x="668" y="89" width="28" height="28"/>
</g>
<g data-s="3">
<path class="thin" d="M170 124 C 200 124, 200 147, 230 147"/>
<rect class="box" x="230" y="128" width="474" height="38" rx="4" data-hl="3"/>
<use class="local" xlink:href="#i-list" x="240" y="133" width="28" height="28"/>
<text x="280" y="153">主線名稱</text>
<text class="mono" x="372" y="152">main</text>
<text class="sub" x="500" y="152">預設叫 master</text>
<use class="ok" xlink:href="#i-ok" x="668" y="133" width="28" height="28"/>
</g>
<g data-s="4">
<path class="thin" d="M170 126 C 200 126, 200 191, 230 191"/>
<rect class="box" x="230" y="172" width="474" height="38" rx="4" data-hl="4"/>
<use class="local" xlink:href="#i-file" x="240" y="177" width="28" height="28"/>
<text x="280" y="197">中文檔名</text>
<text class="mono" x="372" y="196">core.quotepath false</text>
<use class="ok" xlink:href="#i-ok" x="668" y="177" width="28" height="28"/>
</g>
<g data-s="5">
<path class="thin" d="M170 128 C 200 128, 200 235, 230 235"/>
<rect class="box" x="230" y="216" width="474" height="38" rx="4" data-hl="5"/>
<use class="local" xlink:href="#i-user" x="240" y="221" width="28" height="28"/>
<text x="280" y="241">身分</text>
<text class="mono" x="372" y="240">ID+帳號@users.noreply.github.com</text>
<use class="ok" xlink:href="#i-ok" x="668" y="221" width="28" height="28"/>
</g>
</svg>
<ol class="anim-steps">
<li>終端機打 <code>git --version</code>：要 2.56.1 以上，這版修了 6 個漏洞。</li>
<li>安裝程式的編輯器選 VS Code，合併時才不會跳出 Vim。</li>
<li>主線名稱設成 GitHub 用的 <code>main</code>（Git for Windows 預設叫 <code>master</code>）。</li>
<li>設 <code>core.quotepath false</code>，中文檔名才不會變成一串代碼。</li>
<li>身分用 GitHub 的 noreply 信箱，公開 repo 才不會露出真實信箱。</li>
<li>這些都記在這台電腦，整台電腦只做一次。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="PowerShell 裡依序打 git --version 與四行 git config，最後印出 noreply 信箱">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<g data-s="1">
<text class="t-prompt" x="16" y="58">PS&gt;</text>
<text class="t" x="48" y="58">git --version</text>
<rect x="16" y="68" width="180" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="44" width="200" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="1"/>
</g>
<g data-s="2">
<text class="t-prompt" x="16" y="110">PS&gt;</text>
<text class="t" x="48" y="110">git config --global init.defaultBranch main</text>
<rect x="10" y="96" width="350" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
</g>
<g data-s="3">
<text class="t-prompt" x="16" y="136">PS&gt;</text>
<text class="t" x="48" y="136">git config --global core.quotepath false</text>
<rect x="10" y="122" width="330" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="3"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="162">PS&gt;</text>
<text class="t" x="48" y="162">git config --global user.name "你的名字"</text>
<text class="t-prompt" x="16" y="182">PS&gt;</text>
<text class="t" x="48" y="182">git config --global user.email "ID+帳號@users.noreply.github.com"</text>
<rect x="10" y="148" width="500" height="40" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="212">PS&gt;</text>
<text class="t" x="48" y="212">git config --global user.email</text>
<text class="t-ok" x="16" y="232">ID+帳號@users.noreply.github.com</text>
<rect x="10" y="198" width="260" height="40" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="5"/>
<text class="t-prompt" x="16" y="262">PS&gt;</text>
<rect class="t-caret" x="48" y="252" width="7" height="13"/>
</g>
<g data-s="=1"><circle class="v-click" cx="240" cy="58" r="14"/></g>
<g data-at="1:-16,-178 2:114,-130 3:84,-104 4:254,-58">
<path class="v-cursor" transform="translate(256,236)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點一下終端機，打 <code>git --version</code> 看版本；低於 2.56.1 就更新。</li>
<li>打 <code>init.defaultBranch main</code> 那行：新 repo 的主線叫 <code>main</code>。</li>
<li>打 <code>core.quotepath false</code> 那行：中文檔名正常顯示。</li>
<li>設 <code>user.name</code> 與 <code>user.email</code>，信箱填 noreply 地址。</li>
<li>打 <code>git config --global user.email</code>，印出 noreply 地址就設好了。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Git for Windows 安裝程式｜Choosing the default editor 頁｜框下拉選單</div>

<div class="shot-todo"><b>②</b>GitHub Settings &gt; Emails｜已勾 Keep my email addresses private｜框 noreply 地址</div>

<div class="shot-todo"><b>③</b>終端機｜git config --global user.email 執行後｜框印出的 user.email</div>

## 說明

| 項目 | 怎麼做 | 為什麼 |
|---|---|---|
| 版本 | 終端機打 `git --version`；低於 2.56.1 就到 [Git for Windows Releases](https://github.com/git-for-windows/git/releases) [G30] 下載新版，或打 `git update-git-for-windows` [G5] | 2.56.1 修了 6 個漏洞 [G4] |
| 編輯器 | 安裝程式的 **Choosing the default editor** 頁選 VS Code | 預防合併時跳出 Vim（黑底、不知怎麼離開的編輯器） |
| 主線名稱 | `git config --global init.defaultBranch main` | Git for Windows 預設叫 `master`，GitHub 叫 `main` [L1][G2] |
| 中文檔名 | `git config --global core.quotepath false` | 不設的話 `屋頂_final.gh` 會顯示成 `"\345\261\213\351\240\202_final.gh"` [L1] |
| 身分 | GitHub 右上頭像 > **Settings** > **Emails**，勾 **Keep my email addresses private**，複製下方的 noreply 地址 | 每個 commit 都帶著信箱，公開 repo 誰都看得到 |

```powershell
git config --global init.defaultBranch main
git config --global core.quotepath false
git config --global user.name "你的名字"
git config --global user.email "ID+帳號@users.noreply.github.com"
git config --global user.email
```

noreply 地址的格式是 `ID+帳號@users.noreply.github.com` [G8]。最後一行印出這個地址，就設好了。

## 常見狀況

- [Please tell me who you are／push 會公開 email](git-who.md)
- [第一次 push：src refspec main、unrelated histories](git-first-push.md)
- [嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器](git-harmless.md)
- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [G2] Git：git-init — <https://git-scm.com/docs/git-init>（官方）
- [G4] GitHub Blog：Git security vulnerabilities announced — <https://github.blog/open-source/git/git-security-vulnerabilities-announced-7>（官方）
- [G5] Git：Install for Windows — <https://git-scm.com/install/windows>（官方）
- [G8] GitHub Docs：Email addresses reference — <https://docs.github.com/en/account-and-profile/reference/email-addresses-reference>（官方）
- [G9] GitHub Docs：Blocking command line pushes that expose your personal email address — <https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address>（官方）
- [G30] Git for Windows：Releases — <https://github.com/git-for-windows/git/releases>（官方）
