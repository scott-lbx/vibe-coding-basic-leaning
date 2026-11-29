---
slug: pages-what
type: concept
title: GitHub Pages：網址、一律公開、發布來源
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G15, G16, G17]
priority: P1
related: [pages-404, pages-actions-failed, pages-stale, pages-images]
---

# GitHub Pages：網址、一律公開、發布來源

**GitHub Pages 把 repo 變成網站；免費帳號只能從 public repo 發布，網站任何人都看得到。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="GitHub Pages 流程：本機 push 到 repo，依發布來源建置，網站上線">
<rect class="zone" x="16" y="50" width="160" height="180" rx="6"/>
<text x="96" y="40" text-anchor="middle">本機</text>
<use class="local" xlink:href="#i-laptop" x="56" y="78" width="80" height="80"/>
<text class="sub" x="96" y="200" text-anchor="middle">改檔、push</text>
<rect class="zone" x="196" y="50" width="160" height="180" rx="6"/>
<text x="276" y="40" text-anchor="middle">GitHub repo</text>
<use class="remote" xlink:href="#i-folder" x="236" y="78" width="80" height="80"/>
<text class="sub" x="276" y="200" text-anchor="middle">免費帳號：public</text>
<path class="arrow local" d="M140 118 H 230" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="186" y="108" text-anchor="middle">push</text>
<rect class="zone" x="376" y="50" width="160" height="180" rx="6" data-hl="2"/>
<text x="456" y="40" text-anchor="middle">發布來源 Source</text>
<use class="remote" xlink:href="#i-gear" x="432" y="62" width="48" height="48"/>
<rect class="box" x="382" y="124" width="148" height="30" rx="4"/>
<text class="sub" x="456" y="144" text-anchor="middle">Deploy from a branch</text>
<rect class="box" x="382" y="164" width="148" height="30" rx="4" data-hl="3"/>
<rect class="box ok" x="382" y="164" width="148" height="30" rx="4" data-s="4"/>
<text x="456" y="184" text-anchor="middle" style="font-size:13px">GitHub Actions</text>
<text class="sub ok" x="456" y="216" text-anchor="middle" data-s="3">先建置、再發布</text>
<text class="sub" x="456" y="256" text-anchor="middle" data-s="2">Settings &gt; Pages</text>
<g data-s="3">
<path class="arrow ok flow" d="M316 118 C 350 118, 350 179, 378 179" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M532 179 C 560 179, 560 100, 590 100" marker-end="url(#a-arrow-ok)"/>
</g>
<rect class="zone" x="556" y="50" width="148" height="180" rx="6"/>
<text x="630" y="40" text-anchor="middle">網站</text>
<use class="mute" xlink:href="#i-globe" x="598" y="68" width="64" height="64" data-s="1-3"/>
<g data-s="4">
<use class="ok" xlink:href="#i-globe" x="598" y="68" width="64" height="64"/>
<use class="mute" xlink:href="#i-user" x="580" y="148" width="30" height="30"/>
<use class="mute" xlink:href="#i-user" x="615" y="148" width="30" height="30"/>
<use class="mute" xlink:href="#i-user" x="650" y="148" width="30" height="30"/>
<text class="sub" x="630" y="206" text-anchor="middle">任何人都看得到</text>
<text class="mono ok" x="630" y="256" text-anchor="middle" style="font-size:12px">&lt;帳號&gt;.github.io/&lt;repo&gt;</text>
</g>
</svg>
<ol class="anim-steps">
<li>你在本機改檔，push 到 GitHub 的 repo（免費帳號要 public）。</li>
<li>在 repo 的 <b>Settings</b> &gt; <b>Pages</b> 選發布來源（<b>Source</b>）。</li>
<li>選 <b>GitHub Actions</b>：workflow 先建置、再發布。</li>
<li>網站上線在 <code>&lt;帳號&gt;.github.io/&lt;repo&gt;</code>，任何人都看得到。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁操作：Settings、Pages、Source 下拉選單選 GitHub Actions，再開網站網址">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="34"/>
<text class="v-dim" x="14" y="22">←</text><text class="v-dim" x="34" y="22">→</text><text class="v-dim" x="54" y="22">↻</text>
<rect class="v-input" x="76" y="6" width="580" height="22" rx="11" data-hl="5"/>
<rect class="v-code" x="92" y="13" width="200" height="8" rx="2" data-s="1-4"/>
<text x="92" y="21" data-s="=5">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text class="v-dim" x="666" y="22">—</text><text class="v-dim" x="684" y="22">☐</text><text class="v-dim" x="702" y="22">✕</text>
<rect class="g-head" x="0.5" y="34" width="719" height="76"/>
<text class="g-link" x="24" y="62" style="font-size:14px;font-weight:600">&lt;帳號&gt; / &lt;repo&gt;</text>
<rect class="v-code" x="24" y="90" width="44" height="9" rx="2"/>
<rect class="v-code" x="84" y="90" width="52" height="9" rx="2"/>
<rect class="v-code" x="152" y="90" width="60" height="9" rx="2"/>
<rect class="v-row" x="218" y="84" width="86" height="20" rx="4" data-hl="1"/>
<use class="v-icon" xlink:href="#i-gear" x="226" y="87" width="14" height="14"/>
<text x="244" y="99">Settings</text>
<rect x="222" y="106" width="78" height="3" style="fill:#c9822e" data-s="2"/>
<g data-s="=1">
<rect class="g-box" x="24" y="128" width="672" height="250" rx="6"/>
<rect class="v-code" x="40" y="146" width="160" height="9" rx="2"/>
<rect class="v-code" x="40" y="180" width="120" height="9" rx="2"/>
<rect class="v-code" x="40" y="214" width="140" height="9" rx="2"/>
<rect class="v-code" x="40" y="248" width="100" height="9" rx="2"/>
<rect class="v-code" x="40" y="282" width="130" height="9" rx="2"/>
<rect class="v-code" x="40" y="316" width="110" height="9" rx="2"/>
</g>
<g data-s="2-4">
<rect class="v-code" x="32" y="134" width="100" height="9" rx="2"/>
<rect class="v-code" x="32" y="160" width="80" height="9" rx="2"/>
<rect class="v-code" x="32" y="186" width="110" height="9" rx="2"/>
<rect class="v-code" x="32" y="212" width="90" height="9" rx="2"/>
<rect class="v-row" x="20" y="250" width="160" height="24" rx="4" data-hl="2"/>
<rect x="20" y="250" width="3" height="24" style="fill:#0969da" data-s="3-4"/>
<text x="36" y="266">Pages</text>
<rect class="v-code" x="32" y="296" width="96" height="9" rx="2"/>
<rect class="v-code" x="32" y="322" width="70" height="9" rx="2"/>
</g>
<g data-s="=2">
<rect class="v-code2" x="210" y="134" width="180" height="12" rx="2"/>
<rect class="v-code" x="210" y="170" width="420" height="9" rx="2"/>
<rect class="v-code" x="210" y="196" width="360" height="9" rx="2"/>
<rect class="v-code" x="210" y="222" width="400" height="9" rx="2"/>
<rect class="v-code" x="210" y="262" width="300" height="9" rx="2"/>
</g>
<g data-s="3-4">
<text x="210" y="142" style="font-size:18px;font-weight:600">GitHub Pages</text>
<line class="m-sep" x1="210" y1="154" x2="700" y2="154"/>
<text x="210" y="184" style="font-size:14px;font-weight:600">Build and deployment</text>
<text x="210" y="210" style="font-weight:600">Source</text>
<rect class="g-btn2" x="210" y="220" width="200" height="28" rx="6"/>
<text x="222" y="238" data-s="=3">Deploy from a branch</text>
<text x="222" y="238" data-s="=4">GitHub Actions</text>
<text class="v-dim" x="398" y="238" text-anchor="end">▾</text>
<rect class="m-box" x="210" y="252" width="220" height="62" rx="6"/>
<text class="m-t" x="226" y="274">Deploy from a branch</text>
<rect class="m-sel" x="211" y="283" width="218" height="28" data-s="=4"/>
<text class="m-t" x="226" y="302">GitHub Actions</text>
<rect class="v-code" x="210" y="344" width="380" height="9" rx="2"/>
<rect class="v-code" x="210" y="366" width="320" height="9" rx="2"/>
</g>
<g data-s="=5">
<rect x="0.5" y="34" width="719" height="385" style="fill:#ffffff"/>
<rect x="0.5" y="34" width="719" height="52" style="fill:#eef1f4"/>
<rect class="v-code2" x="28" y="54" width="140" height="12" rx="2"/>
<rect class="v-code2" x="60" y="118" width="300" height="18" rx="3"/>
<rect class="v-code" x="60" y="160" width="560" height="9" rx="2"/>
<rect class="v-code" x="60" y="182" width="520" height="9" rx="2"/>
<rect class="v-code" x="60" y="204" width="580" height="9" rx="2"/>
<rect class="v-code" x="60" y="246" width="480" height="9" rx="2"/>
<rect class="v-code" x="60" y="268" width="540" height="9" rx="2"/>
<rect class="v-code" x="60" y="290" width="300" height="9" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="262" cy="95" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="60" cy="262" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="300" cy="234" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="297" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="330" cy="17" r="12"/></g>
<g data-at="1:-68,78 2:-270,245 3:-30,217 4:-30,280">
<path class="v-cursor" transform="translate(330,17)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 repo 上方點 <b>Settings</b>。</li>
<li>左側點 <b>Pages</b>。</li>
<li>在 <b>Build and deployment</b> 底下點 <b>Source</b> 下拉選單。</li>
<li>選 <b>GitHub Actions</b>：先建置再發布，本手冊就是這種。</li>
<li>部署好後開 <code>https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</code>，網站上線。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>repo 的 Settings &gt; Pages｜Source 下拉選單展開｜框 Deploy from a branch、GitHub Actions 兩個選項</div>

<div class="shot-todo"><b>②</b>瀏覽器｜網站已上線｜框網址列的 <code>&lt;帳號&gt;.github.io/&lt;repo&gt;</code></div>

## 說明

| 項目 | 內容 |
|---|---|
| 網址 | `https://<帳號>.github.io/<repo>/` |
| 誰看得到 | GitHub Free：repo 必須是 public；付費方案可從 private repo 發布，網站照樣公開 [G17] |
| 設定位置 | repo 上方的 **Settings** → 左側 **Pages** → Build and deployment 底下的 **Source** [G16] |
| Source：**Deploy from a branch** | 選一個 branch（分支）和資料夾（`/` 或 `/docs`），按 **Save**；push 後自動發布 [G16] |
| Source：**GitHub Actions** | 用 workflow（自動執行的腳本設定）先建置再發布；本手冊就是這種 [G16] |

網站一律公開，上線前先拿掉真名、學號與 `C:\Users\` 路徑。`.nojekyll`（叫 GitHub 不要用 Jekyll 處理的空檔）[G17] 只有選 **Deploy from a branch** 才需要放。

## 常見狀況

- [網站顯示 404](pages-404.md)
- [部署失敗：Get Pages site failed 等](pages-actions-failed.md)
- [push 了，網站沒更新](pages-stale.md)
- [本機正常，網站上破圖](pages-images.md)

## 來源

- [G15] GitHub Docs：About GitHub Pages — <https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages>（官方）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
