---
slug: git-repo-not-found
type: problem
title: "remote: Repository not found（網址或帳號不對）"
area: git
rhino: []
errors:
  - "remote: Repository not found（未驗證）"
  - "error: remote origin already exists."
  - "Permission denied (publickey)（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G10, G11, L1]
priority: P1
related: [git-login, git-publish, github-share]
---

# remote: Repository not found（網址或帳號不對）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="Repository not found：Git 記的網址不對，或電腦記著另一個帳號，就找不到 GitHub 上的 repo">
<rect class="zone" x="16" y="40" width="240" height="220" rx="6"/>
<text x="136" y="30" text-anchor="middle">本機</text>
<rect class="zone" x="464" y="40" width="240" height="220" rx="6"/>
<text x="584" y="30" text-anchor="middle">GitHub</text>
<use class="local" xlink:href="#i-laptop" x="40" y="60" width="56" height="56"/>
<rect class="box local" x="30" y="136" width="212" height="36" rx="6" data-hl="2"/>
<text class="mono" x="136" y="159" text-anchor="middle" data-s="1-2">git@github.com:…</text>
<text class="mono ok" x="136" y="159" text-anchor="middle" data-s="3">https://github.com/…</text>
<text class="sub" x="136" y="190" text-anchor="middle">記住的網址（remote）</text>
<use class="remote" xlink:href="#i-folder" x="540" y="56" width="64" height="64"/>
<use class="remote" xlink:href="#i-lock" x="596" y="94" width="28" height="28"/>
<text class="sub" x="584" y="150" text-anchor="middle">private repo</text>
<path class="arrow" d="M100 88 H 532" marker-end="url(#a-arrow)" data-s="=1"/>
<text class="sub" x="360" y="78" text-anchor="middle" data-s="=1">照網址去找</text>
<g data-s="=2">
<path class="arrow bad" d="M100 88 H 532" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="344" y="96" width="32" height="32"/>
<text class="sub bad" x="360" y="78" text-anchor="middle">找不到</text>
</g>
<g data-s="=3">
<path class="arrow ok flow" d="M100 88 H 532" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="78" text-anchor="middle">改成 HTTPS</text>
</g>
<g data-s="4">
<use class="local" xlink:href="#i-user" x="40" y="200" width="44" height="44"/>
<text class="sub bad" x="94" y="227" data-s="=4">另一個帳號</text>
<text class="sub ok" x="94" y="227" data-s="5">正確帳號</text>
</g>
<g data-s="=4">
<path class="arrow bad" d="M162 222 C 280 222, 420 180, 540 120" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="344" y="166" width="32" height="32"/>
<text class="sub bad" x="360" y="230" text-anchor="middle">看不到這個 repo</text>
</g>
<g data-s="5">
<path class="arrow ok flow" d="M162 222 C 280 222, 420 180, 540 120" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="230" text-anchor="middle">重新登入</text>
</g>
</svg>
<ol class="anim-steps">
<li>push 時，Git 照記住的網址（remote）去找 GitHub 的 repo。</li>
<li>網址打錯，或是 <code>git@github.com:</code> 開頭的 SSH 網址：找不到。</li>
<li>用 <code>git remote set-url</code> 換成 HTTPS 網址，就找得到。</li>
<li>另一種情況：網址對，但電腦記著另一個帳號，看不到這個 private repo。</li>
<li>刪掉認證管理員裡的 <code>git:https://github.com</code>，重新登入（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：看到 Repository not found 後用 git remote -v 查網址，再用 git remote set-url 改成 HTTPS">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="0.5" y="20" width="719" height="14" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<use xlink:href="#i-terminal" x="16" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="38" y="17" width="90" height="7" rx="2" style="fill:#555555"/>
<text class="t-dim" x="640" y="23">—</text><text class="t-dim" x="666" y="23">☐</text><text class="t-dim" x="692" y="23">✕</text>
<text class="t-prompt" x="16" y="60">$</text><rect x="30" y="52" width="130" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t-err" x="16" y="80">remote: Repository not found</text>
<rect x="10" y="66" width="212" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="16" y="100">$</text><text class="t" x="30" y="100">git remote -v</text>
<text class="t" x="16" y="120">origin  &lt;網址&gt; (fetch)</text>
<text class="t" x="16" y="140">origin  &lt;網址&gt; (push)</text>
<rect x="10" y="106" width="180" height="40" rx="3" style="fill:none;stroke-width:1.5" data-hl="3"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="160">$</text><text class="t" x="30" y="160">git remote add origin</text><rect x="190" y="152" width="140" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t-err" x="16" y="180">error: remote origin already exists.</text>
<rect x="10" y="166" width="272" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="200">$</text><text class="t" x="30" y="200">git remote set-url origin https://github.com/&lt;帳號&gt;/&lt;repo&gt;.git</text>
<rect class="t-caret" x="16" y="210" width="7" height="13"/>
</g>
<g data-at="1:-240,-122 2:-330,-100 3:-360,-72 4:-170,-22">
<path class="v-cursor" transform="translate(470,204)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>出現 <code>remote: Repository not found</code>（字樣未驗證）。</li>
<li>打 <code>git remote -v</code>，看 Git 記的網址。</li>
<li>到 GitHub repo 頁按 <b>Code</b>、選 <b>HTTPS</b>，逐字比對網址。</li>
<li>不要再打 <code>git remote add</code>，會出現 <code>already exists</code>。</li>
<li>改用 <code>git remote set-url</code> 換成 HTTPS 網址。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜push 或 clone 失敗｜框 remote 那行</div>

push 或 clone 時出現下面其中一種（第一、三行確切字樣未驗證）：

```text
remote: Repository not found
error: remote origin already exists.
Permission denied (publickey)
```

## 原因

Git 記的遠端網址（remote，GitHub 上那個 repo 的地址）打錯，或是 AI 給了 `git@github.com:` 開頭的 SSH 網址（要另外設金鑰才能用）。網址對的話，多半是電腦記著另一個 GitHub 帳號，那個帳號看不到這個 private repo。

## 解法

1. 打下面第一行，看 Git 記的網址；再到 GitHub 的 repo 頁面按綠色 **Code** 鈕，選 **HTTPS** 分頁，逐字比對帳號與 repo 名稱。
2. 網址不對或是 SSH 網址，用第二行換成 HTTPS 網址；看到 `remote origin already exists` 也用這行改，不要再打一次 `git remote add`。
3. 網址對了還是 not found：打開 Windows「控制台」>「認證管理員」>「Windows 認證」，刪掉 `git:https://github.com` 那一項，下次 push 會跳出登入視窗，改用正確帳號登入（未驗證）。
4. repo 是別人的：請對方把你加成協作者，你要先接受邀請，見 [和別人共用 repo](github-share.md)。

```powershell
git remote -v
git remote set-url origin https://github.com/<帳號>/<repo>.git
```

`git remote -v` 正常時長這樣（實測，網址會是你的 GitHub 網址）：

```text
origin	<網址> (fetch)
origin	<網址> (push)
```

## 預防

從 GitHub 複製網址時一律選 **HTTPS**；學校、個人兩個帳號都用的話，push 前先確認現在登入的是哪一個，登入方式見 [push 要我打密碼](git-login.md)。

## 來源

- [G10] GitHub Docs：Caching your GitHub credentials in Git；Why is Git always asking for my credentials — <https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git>（官方）
- [G11] GitHub Changelog：同一主機支援多個帳號（2026-11-19） — <https://github.blog/changelog/2026-11-19-github-desktop-now-supports-multiple-accounts-per-host>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
