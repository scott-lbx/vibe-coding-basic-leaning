---
slug: git-too-large
type: problem
title: push 被擋：檔案太大（.3dm、影片放哪）
area: git
rhino: []
errors:
  - "GH001: Large files detected（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G6, G7, L1]
priority: P2
related: [git-still-tracked, git-ignore, pages-what]
---

# push 被擋：檔案太大（.3dm、影片放哪）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="單一檔案 50 MiB 以上警告、100 MiB 以上擋下；大檔放雲端硬碟，README 寫連結，代表圖壓小放進 repo">
<rect class="zone" x="16" y="16" width="688" height="128" rx="6"/>
<text x="30" y="40">單一檔案大小</text>
<rect class="fill-ok" x="40" y="110" width="240" height="12"/>
<rect x="280" y="110" width="240" height="12" style="fill:#b39a5c;stroke-width:2" data-hl="1"/>
<rect class="fill-bad" x="520" y="110" width="160" height="12" style="stroke-width:2" data-hl="2"/>
<path class="thin" d="M280 100 V 126 M520 100 V 126"/>
<text class="sub" x="40" y="96" text-anchor="middle">0</text>
<text class="sub" x="280" y="96" text-anchor="middle">50 MiB</text>
<text class="sub" x="520" y="96" text-anchor="middle">100 MiB</text>
<text class="sub ok" x="160" y="138" text-anchor="middle">可以 push</text>
<text class="sub" x="400" y="138" text-anchor="middle">警告，仍成功</text>
<text class="sub bad" x="600" y="138" text-anchor="middle">擋下</text>
<use class="bad" xlink:href="#i-no" x="648" y="40" width="28" height="28" data-s="=2"/>
<rect class="zone" x="16" y="158" width="340" height="128" rx="6"/>
<text x="30" y="182">雲端硬碟</text>
<rect class="zone" x="370" y="158" width="334" height="128" rx="6" data-hl="4"/>
<text class="remote" x="384" y="182">GitHub repo</text>
<g data-s="2" data-at="2:410,-162">
<use class="local" xlink:href="#i-cube" x="180" y="196" width="52" height="52"/>
<text class="mono" x="206" y="268" text-anchor="middle">big.3dm</text>
<text class="sub bad" x="174" y="226" text-anchor="end" data-s="=2">120.00 MB</text>
</g>
<path class="arrow local flow" d="M600 92 C 520 160, 330 170, 240 200" marker-end="url(#a-arrow-local)" data-s="=3"/>
<g data-s="3">
<path class="thin" d="M392 222 H 244" style="stroke-dasharray:4 3"/>
<use class="local" xlink:href="#i-file" x="392" y="196" width="52" height="52"/>
<text class="mono" x="418" y="268" text-anchor="middle">README.md</text>
<text class="sub" x="300" y="214" text-anchor="middle">連結</text>
</g>
<g data-s="4">
<use class="local" xlink:href="#i-camera" x="500" y="196" width="52" height="52"/>
<text class="sub" x="526" y="268" text-anchor="middle">代表圖壓小</text>
<use class="ok" xlink:href="#i-ok" x="626" y="196" width="40" height="40"/>
<text class="ok" x="646" y="262" text-anchor="middle">push 過了</text>
</g>
</svg>
<ol class="anim-steps">
<li>GitHub 看單一檔案：50 MiB 以上會警告，但 push 仍成功。</li>
<li>超過 100 MiB 就擋下，例如 120 MB 的 <code>big.3dm</code>。</li>
<li><code>.3dm</code>、影片放雲端硬碟，<code>README.md</code> 寫連結。</li>
<li>代表圖壓小再放進 repo，push 就過了。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機：push 被 GH001 擋下，git rm --cached 大檔、.gitignore 加 *.3dm、amend 後再 push 成功">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-terminal" x="12" y="6" width="18" height="18"/>
<rect class="v-code" x="36" y="11" width="110" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="70">PS&gt;</text><text class="t" x="48" y="70">git push</text>
<text class="t-err" x="20" y="90">remote: error: GH001: Large files detected.</text>
<text class="t-err" x="20" y="110">remote: error: File big.3dm is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB</text>
<rect x="20" y="121" width="240" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="12" y="76" width="312" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<rect x="12" y="96" width="672" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="150">PS&gt;</text><text class="t" x="48" y="150">git rm --cached big.3dm</text>
<rect x="20" y="161" width="120" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="12" y="136" width="200" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="5">
<text class="t-prompt" x="20" y="190">PS&gt;</text><text class="t" x="48" y="190">git add .gitignore</text>
<text class="t-prompt" x="20" y="210">PS&gt;</text><text class="t" x="48" y="210">git commit --amend --no-edit</text>
<rect x="20" y="221" width="260" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="12" y="176" width="236" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
<g data-s="6">
<text class="t-prompt" x="20" y="250">PS&gt;</text><text class="t" x="48" y="250">git push</text>
<rect x="20" y="261" width="220" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="20" y="281" width="140" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t" x="170" y="290">main -&gt; main</text>
</g>
<rect x="12" y="236" width="260" height="60" rx="3" style="fill:none;stroke-width:2" data-hl="6"/>
<g data-at="1:0,-160 2:0,-160 3:0,-120 4:0,-120 5:0,-60">
<text class="t-prompt" x="20" y="310">PS&gt;</text><rect class="t-caret" x="50" y="300" width="7" height="13"/>
</g>
<g data-s="=4">
<rect class="v-frame" x="380" y="180" width="320" height="110"/>
<rect class="v-bar" x="380" y="180" width="320" height="26"/>
<rect x="381" y="181" width="100" height="25" style="fill:#ffffff"/>
<text x="392" y="198">.gitignore</text>
<text class="v-dim" x="404" y="230" text-anchor="end">1</text><rect class="v-code" x="414" y="221" width="120" height="9" rx="2"/>
<rect class="v-row" x="408" y="239" width="60" height="20" data-hl="4"/>
<text class="v-dim" x="404" y="254" text-anchor="end">2</text>
<text x="414" y="254" style="fill:#1f1f1f">*.3dm</text>
<line class="v-caret" x1="450" y1="242" x2="450" y2="257"/>
</g>
<g data-at="1:66,-200 2:6,-172 3:-46,-140 4:208,-40 5:-10,-80">
<path class="v-cursor" transform="translate(262,286)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><code>git push</code> 被擋：<code>GH001: Large files…</code>（字樣未驗證）</li>
<li>看檔名：<code>big.3dm</code> 要是最後一個 commit 才加的（更早的找人協助）。</li>
<li>打 <code>git rm --cached big.3dm</code>：不再追蹤，檔案留在電腦上。</li>
<li>用 VS Code 打開 <code>.gitignore</code>，加一行 <code>*.3dm</code>，存檔。</li>
<li>打 <code>git add .gitignore</code>、<code>git commit --amend --no-edit</code>。</li>
<li>再打 <code>git push</code>，看到 <code>main -&gt; main</code> 就成功了。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜push 大檔（假檔）｜框錯誤、檔名與大小</div>

push 失敗，`remote:` 開頭的幾行會寫出檔名、大小與 GitHub 的上限（確切字樣未驗證）：

```text
remote: error: GH001: Large files detected.
remote: error: File big.3dm is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB
```

## 原因

GitHub 擋下超過 100 MiB 的單一檔案；50 MiB 以上會警告，但 push 仍會成功 [G6]。只要大檔出現在任何一個還沒 push 的 commit 裡就會被擋，所以之後再 commit 一次刪掉它也沒用 [G6]。

## 解法

1. 看訊息裡的檔名，確認大檔是不是最後一個 commit 才加進來的。
2. 是的話，打下面第一行，讓 Git 不再追蹤它（檔案留在電腦上）；再用 VS Code 打開 `.gitignore` 加一行這個檔名（或 `*.3dm`），存檔。
3. 打下面其餘三行，把最後一個 commit 改寫成不含大檔的版本並 push；看到 `main -> main` 就成功了。
4. 大檔在更早的 commit 裡：不要自己動歷史，找人或請 AI 協助。

```powershell
git rm --cached big.3dm
git add .gitignore
git commit --amend --no-edit
git push
```

大檔放哪：

| 項目 | 數字或做法 |
|---|---|
| 單檔警告／擋下 | 50 MiB／100 MiB [G6] |
| GitHub 網頁上傳單檔 | 最多 25 MiB [G6] |
| Git LFS（大檔另外存、repo 只放指標）免費額度 | 儲存 10 GiB、流量 10 GiB [G7] |
| GitHub Pages 網站 | 不能用 Git LFS 的檔 [G7] |
| `.3dm`、影片、渲染圖 | 放雲端硬碟，`README.md` 寫連結；代表圖壓小再放進 repo [L1] |

## 預防

開專案時就在 `.gitignore` 寫上 `*.3dm` 和影片副檔名，見 [.gitignore：什麼進 Git、什麼不進](git-ignore.md)。

## 來源

- [G6] GitHub Docs：About large files on GitHub — <https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github>（官方）
- [G7] GitHub Docs：About Git Large File Storage — <https://docs.github.com/repositories/working-with-files/managing-large-files/about-git-large-file-storage>（官方）
- [L1] Git 章草稿（大檔放雲端硬碟的建議）— 本機草稿
