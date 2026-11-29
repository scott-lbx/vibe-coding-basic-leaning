---
slug: git-login
type: problem
title: push 要我打密碼、登入視窗沒跳出來
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G10, L1]
priority: P1
related: [git-repo-not-found, git-publish, git-setup]
---

# push 要我打密碼、登入視窗沒跳出來

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="打密碼 push 會失敗；Git Credential Manager 用瀏覽器登入一次，記在認證管理員，之後 push 不再問">
<rect class="zone" x="16" y="40" width="434" height="230" rx="6"/>
<text x="233" y="30" text-anchor="middle">你的電腦</text>
<rect class="zone" x="474" y="40" width="230" height="230" rx="6"/>
<text x="589" y="30" text-anchor="middle">GitHub</text>
<use class="remote" xlink:href="#i-cloud" x="548" y="90" width="80" height="80"/>
<g class="local">
<use xlink:href="#i-terminal" x="36" y="150" width="52" height="52" data-hl="1"/>
<text class="mono" x="62" y="218" text-anchor="middle">git push</text>
</g>
<g data-s="=1">
<path class="arrow bad" d="M62 226 V 262 H 514" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="518" y="240" width="36" height="36"/>
<text class="sub bad" x="300" y="254" text-anchor="middle">帳號＋密碼</text>
<text class="sub bad" x="589" y="200" text-anchor="middle">已經不接受</text>
</g>
<g data-s="2">
<path class="arrow" d="M62 146 C 62 100, 120 82, 164 82" marker-end="url(#a-arrow)"/>
<use class="local" xlink:href="#i-key" x="170" y="56" width="52" height="52" data-hl="2"/>
<text x="196" y="128" text-anchor="middle">登入小程式</text>
<text class="mono" x="196" y="148" text-anchor="middle">manager</text>
</g>
<g data-s="3">
<path class="arrow ok" d="M226 82 H 314" marker-end="url(#a-arrow-ok)"/>
<use class="local" xlink:href="#i-globe" x="320" y="56" width="52" height="52" data-hl="3"/>
<text x="346" y="128" text-anchor="middle">瀏覽器登入</text>
<path class="arrow ok flow" d="M376 82 C 460 82, 520 100, 560 118" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="430" y="72" text-anchor="middle">授權</text>
</g>
<g data-s="4">
<path class="arrow ok" d="M196 154 V 172" marker-end="url(#a-arrow-ok)"/>
<use class="local" xlink:href="#i-lock" x="170" y="176" width="52" height="52" data-hl="4"/>
<text x="196" y="246" text-anchor="middle">認證管理員</text>
<path class="arrow ok flow" d="M62 226 V 262 H 560 C 580 262, 588 245, 588 158" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="380" y="254" text-anchor="middle">之後 push 不再問</text>
</g>
<g data-s="5">
<use class="bad" xlink:href="#i-trash" x="222" y="166" width="30" height="30"/>
<text class="mono" x="256" y="200">git:https://github.com</text>
<text class="sub" x="256" y="222">移除後重新登入</text>
</g>
</svg>
<ol class="anim-steps">
<li>打 GitHub 密碼 push 會失敗：GitHub 已經不接受用帳號密碼做 Git 操作。</li>
<li>Git for Windows 內建 Git Credential Manager，設定值是 <code>manager</code>。</li>
<li>第一次 push 跳出視窗，選瀏覽器登入，在瀏覽器按授權。</li>
<li>登入一次後記在 Windows 的認證管理員，之後 push 不再問。</li>
<li>登成別的帳號：移除 <code>git:https://github.com</code> 再登入（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機與登入視窗）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機確認 credential.helper 是 manager，push 時 Git Credential Manager 視窗選瀏覽器登入，登入記在認證管理員">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<text class="t" x="48" y="56">git config --get credential.helper</text>
<text class="t" x="16" y="74">manager</text>
<rect x="10" y="42" width="300" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="16" y="104">PS&gt;</text>
<text class="t" x="48" y="104">git push</text>
<rect x="10" y="90" width="120" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
</g>
<rect x="16" y="116" width="230" height="8" rx="2" style="fill:#3a3a3a" data-s="4"/>
<g data-s="2-3">
<rect class="m-box" x="190" y="120" width="340" height="210" rx="4"/>
<rect class="v-bar" x="190.5" y="120.5" width="339" height="28"/>
<text x="202" y="139">Git Credential Manager</text>
<text class="v-dim" x="512" y="139">✕</text>
<use class="v-icon" xlink:href="#i-key" x="338" y="160" width="44" height="44"/>
<rect class="v-code" x="260" y="216" width="200" height="8" rx="2"/>
<rect class="v-code" x="285" y="232" width="150" height="8" rx="2"/>
<rect class="v-btn" x="230" y="258" width="260" height="30" rx="3" data-hl="3"/>
<use xlink:href="#i-globe" x="300" y="264" width="18" height="18" style="color:#ffffff"/>
<rect x="326" y="269" width="110" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<rect class="v-input" x="230" y="296" width="260" height="24" rx="3"/>
<rect class="v-code" x="300" y="304" width="120" height="8" rx="2"/>
</g>
<g data-s="4">
<rect class="m-box" x="300" y="150" width="400" height="240" rx="4"/>
<rect class="v-bar" x="300.5" y="150.5" width="399" height="28"/>
<use class="v-icon" xlink:href="#i-lock" x="310" y="155" width="18" height="18"/>
<text x="334" y="169">認證管理員</text>
<text class="v-dim" x="682" y="169">✕</text>
<rect class="v-input" x="316" y="190" width="100" height="28" rx="3"/>
<rect class="v-code" x="336" y="200" width="60" height="8" rx="2"/>
<rect class="v-input" x="424" y="190" width="110" height="28" rx="3" style="fill:#cfe3fa" data-hl="4"/>
<text x="479" y="209" text-anchor="middle">Windows 認證</text>
<rect class="v-code" x="316" y="232" width="120" height="8" rx="2"/>
<rect class="v-row" x="316" y="246" width="368" height="26" data-hl="5"/>
<use class="v-icon" xlink:href="#i-key" x="322" y="250" width="17" height="17"/>
<text x="344" y="264">git:https://github.com</text>
<rect class="v-code" x="344" y="290" width="160" height="7" rx="2"/>
<text class="g-link" x="600" y="300">移除</text>
<line class="m-sep" x1="316" y1="314" x2="684" y2="314"/>
<use class="v-icon" xlink:href="#i-key" x="322" y="324" width="17" height="17"/>
<rect class="v-code" x="344" y="329" width="180" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-key" x="322" y="352" width="17" height="17"/>
<rect class="v-code" x="344" y="357" width="140" height="8" rx="2"/>
</g>
<g data-s="=3"><circle class="v-click" cx="360" cy="273" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="612" cy="296" r="12"/></g>
<g data-at="1:-522,-216 2:-192,-146 3:-252,-23 4:-132,-92">
<path class="v-cursor" transform="translate(612,296)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>終端機打 <code>git config --get credential.helper</code>，要印出 <code>manager</code>。</li>
<li>再 <code>git push</code>，跳出 <b>Git Credential Manager</b> 視窗。</li>
<li>選用瀏覽器登入，到瀏覽器按授權。</li>
<li>push 完成，登入記在 Windows 的認證管理員。</li>
<li>登成別的帳號：<b>Windows 認證</b> 裡移除 <code>git:https://github.com</code>，再 push 重新登入（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>Git Credential Manager 視窗｜第一次 push｜框瀏覽器登入</div>

<div class="shot-todo"><b>②</b>Windows 認證管理員｜已登入｜框 git:https://github.com</div>

push 或 clone 時，終端機要你輸入帳號與密碼；打了 GitHub 密碼還是失敗，訊息裡有 `Support for password authentication was removed`（未驗證）。也可能登入視窗一直沒跳出來。

## 原因

GitHub 已經不接受用帳號密碼做 Git 操作 [G10]。Git for Windows 內建 Git Credential Manager（替你登入並記住的小程式），第一次 push 會跳出瀏覽器登入，登入一次後記在 Windows 的認證管理員 [L1]。

## 解法

1. 終端機打 `git config --get credential.helper`，要印出 `manager`（Git for Windows 的預設 [L1]）。
2. 再 push 一次，跳出 Git Credential Manager 視窗時選用瀏覽器登入，在瀏覽器按授權。
3. 視窗沒跳出來：改在 VS Code 登入 GitHub 後再 push [L1]（未驗證）。
4. 登成別的帳號：開 Windows「控制台」>「認證管理員」>「Windows 認證」，移除 `git:https://github.com` 那一項，再 push 重新登入（未驗證）。

```powershell
git config --get credential.helper
git push
```

## 預防

不要把密碼或 token（代替密碼的長字串）貼進 repo 網址或貼給 AI。

## 來源

- [G10] GitHub Docs：Caching your GitHub credentials in Git — <https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git>；Why is Git always asking for my credentials? — <https://docs.github.com/en/get-started/git-basics/why-is-git-always-asking-for-my-credentials>（官方）
- [L1] Git 章草稿（Git 2.46.2，Git Bash）— 本機草稿
