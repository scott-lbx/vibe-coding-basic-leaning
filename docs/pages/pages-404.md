---
slug: pages-404
type: problem
title: 網站顯示 404
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G18, G17]
priority: P1
related: [pages-what, pages-actions-failed, pages-stale]
---

# 網站顯示 404

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="404 的原因：發布來源最上層找不到入口檔；放對小寫 index.html 後網站出現">
<rect class="zone" x="16" y="50" width="200" height="190" rx="6"/>
<text x="116" y="40" text-anchor="middle">瀏覽器</text>
<use class="mute" xlink:href="#i-globe" x="76" y="66" width="80" height="80" data-s="1-3"/>
<use class="ok" xlink:href="#i-globe" x="76" y="66" width="80" height="80" data-s="4"/>
<text class="big bad" x="116" y="200" text-anchor="middle" data-s="2-3">404</text>
<text class="sub ok" x="116" y="200" text-anchor="middle" data-s="4">網站出現</text>
<text class="mono" x="116" y="268" text-anchor="middle" style="font-size:12px">&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<path class="arrow flow" d="M160 106 H 306" marker-end="url(#a-arrow)"/>
<text class="sub" x="236" y="96" text-anchor="middle">找入口檔</text>
<rect class="zone" x="256" y="50" width="240" height="190" rx="6" data-hl="1"/>
<text x="376" y="40" text-anchor="middle">發布來源最上層</text>
<use class="local" xlink:href="#i-file" x="316" y="78" width="64" height="64" data-s="1-3"/>
<use class="ok" xlink:href="#i-file" x="316" y="78" width="64" height="64" data-s="4"/>
<use class="bad" xlink:href="#i-no" x="360" y="66" width="32" height="32" data-s="2-3"/>
<text class="mono bad" x="348" y="166" text-anchor="middle" data-s="2-3">Index.html</text>
<text class="mono ok" x="348" y="166" text-anchor="middle" data-s="4">index.html</text>
<text class="sub bad" x="348" y="186" text-anchor="middle" data-s="2-3">大小寫不對</text>
<use class="mute" xlink:href="#i-file" x="416" y="90" width="44" height="44"/>
<text class="sub" x="438" y="166" text-anchor="middle">其他檔</text>
<rect class="zone" x="526" y="50" width="178" height="190" rx="6" data-hl="3"/>
<text x="615" y="40" text-anchor="middle">Settings &gt; Pages</text>
<use class="remote" xlink:href="#i-gear" x="591" y="70" width="48" height="48"/>
<text class="sub" x="615" y="150" text-anchor="middle">分支要選對</text>
<text class="sub" x="615" y="174" text-anchor="middle">資料夾：/ 或 /docs</text>
<text class="sub ok" x="615" y="210" text-anchor="middle" data-s="3">指到放網站的那個</text>
</svg>
<ol class="anim-steps">
<li>打開網站網址，GitHub 去發布來源的最上層找入口檔。</li>
<li>只有 <code>Index.html</code>（大小寫不同）或放錯位置：找不到，顯示 404。</li>
<li>到 <b>Settings</b> &gt; <b>Pages</b>，確認分支和資料夾指到放網站的那個。</li>
<li>最上層放小寫 <code>index.html</code>，push、等部署跑完：網站出現。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁操作：看到 404，檢查發布資料夾裡的入口檔與 Pages 的分支、資料夾，改成 index.html 後重新整理">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="34"/>
<text class="v-dim" x="14" y="22">←</text><text class="v-dim" x="34" y="22">→</text>
<rect class="v-row" x="48" y="6" width="20" height="22" rx="4" data-hl="5"/>
<text class="v-dim" x="52" y="22">↻</text>
<rect class="v-input" x="76" y="6" width="580" height="22" rx="11" data-hl="1"/>
<rect class="v-code" x="92" y="13" width="200" height="8" rx="2" data-s="2-4"/>
<text x="92" y="21" data-s="=1">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text x="92" y="21" data-s="=5">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text class="v-dim" x="666" y="22">—</text><text class="v-dim" x="684" y="22">☐</text><text class="v-dim" x="702" y="22">✕</text>
<g data-s="2-4">
<rect class="g-head" x="0.5" y="34" width="719" height="76"/>
<text class="g-link" x="24" y="62" style="font-size:14px;font-weight:600">&lt;帳號&gt; / &lt;repo&gt;</text>
<rect class="v-code" x="24" y="90" width="44" height="9" rx="2"/>
<rect class="v-code" x="84" y="90" width="52" height="9" rx="2"/>
<rect class="v-code" x="152" y="90" width="60" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-gear" x="226" y="87" width="14" height="14"/>
<text x="244" y="99">Settings</text>
<rect x="222" y="106" width="78" height="3" style="fill:#c9822e" data-s="=3"/>
<rect class="g-box" x="24" y="128" width="672" height="240" rx="6"/>
<rect class="g-head" x="24" y="128" width="672" height="32" rx="6"/>
<text class="g-link" x="40" y="149" style="font-weight:600">&lt;repo&gt; / docs</text>
<use class="v-icon" xlink:href="#i-folder" x="40" y="169" width="16" height="16"/>
<rect class="v-code" x="64" y="173" width="90" height="9" rx="2"/>
<line class="m-sep" x1="25" y1="194" x2="695" y2="194"/>
<rect class="v-row" x="25" y="195" width="670" height="32" data-hl="2-4"/>
<use class="v-icon" xlink:href="#i-file" x="40" y="203" width="16" height="16"/>
<text x="64" y="216" data-s="2-3">Index.html</text>
<text x="64" y="216" data-s="4">index.html</text>
<line class="m-sep" x1="25" y1="228" x2="695" y2="228"/>
<use class="v-icon" xlink:href="#i-file" x="40" y="237" width="16" height="16"/>
<rect class="v-code" x="64" y="241" width="110" height="9" rx="2"/>
<line class="m-sep" x1="25" y1="262" x2="695" y2="262"/>
<use class="v-icon" xlink:href="#i-file" x="40" y="271" width="16" height="16"/>
<rect class="v-code" x="64" y="275" width="80" height="9" rx="2"/>
<line class="m-sep" x1="25" y1="296" x2="695" y2="296"/>
<use class="v-icon" xlink:href="#i-file" x="40" y="305" width="16" height="16"/>
<rect class="v-code" x="64" y="309" width="130" height="9" rx="2"/>
</g>
<g data-s="=1">
<rect x="0.5" y="34" width="719" height="385" style="fill:#ffffff"/>
<text x="360" y="200" text-anchor="middle" style="font-size:64px;font-weight:700;fill:#59636e">404</text>
<rect class="v-code" x="230" y="236" width="260" height="10" rx="2"/>
<rect class="v-code" x="270" y="260" width="180" height="9" rx="2"/>
</g>
<g data-s="=3">
<rect x="0.5" y="111" width="719" height="308" style="fill:#ffffff"/>
<rect class="v-code" x="32" y="134" width="100" height="9" rx="2"/>
<rect class="v-code" x="32" y="160" width="80" height="9" rx="2"/>
<rect class="v-code" x="32" y="186" width="110" height="9" rx="2"/>
<rect class="v-code" x="32" y="212" width="90" height="9" rx="2"/>
<rect x="20" y="250" width="3" height="24" style="fill:#0969da"/>
<text x="36" y="266">Pages</text>
<rect class="v-code" x="32" y="296" width="96" height="9" rx="2"/>
<text x="210" y="142" style="font-size:18px;font-weight:600">GitHub Pages</text>
<line class="m-sep" x1="210" y1="154" x2="700" y2="154"/>
<text x="210" y="184" style="font-size:14px;font-weight:600">Build and deployment</text>
<text x="210" y="210" style="font-weight:600">Source</text>
<rect class="g-btn2" x="210" y="220" width="200" height="28" rx="6"/>
<text x="222" y="238">Deploy from a branch</text>
<text class="v-dim" x="398" y="238" text-anchor="end">▾</text>
<text x="210" y="276" style="font-weight:600">Branch</text>
<rect class="g-btn2" x="210" y="286" width="130" height="28" rx="6"/>
<rect class="v-code" x="222" y="296" width="80" height="9" rx="2"/>
<text class="v-dim" x="328" y="304" text-anchor="end">▾</text>
<rect class="g-btn2" x="350" y="286" width="100" height="28" rx="6"/>
<rect class="v-row" x="350" y="286" width="100" height="28" rx="6" data-hl="3"/>
<text x="362" y="304">/docs</text>
<text class="v-dim" x="438" y="304" text-anchor="end">▾</text>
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
</g>
<g data-s="=1"><circle class="v-click" cx="330" cy="17" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="400" cy="300" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="58" cy="17" r="12"/></g>
<g data-at="1:272,0 2:42,194 3:342,283 4:42,194">
<path class="v-cursor" transform="translate(58,17)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打開 <code>https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</code>，看到 GitHub 的 <b>404</b> 頁。</li>
<li>到 repo 看發布資料夾最上層：入口檔寫成 <code>Index.html</code>，大小寫不對。</li>
<li>到 <b>Settings</b> &gt; <b>Pages</b>，確認 branch 和資料夾（<code>/</code> 或 <code>/docs</code>）選對。</li>
<li>本機改成小寫 <code>index.html</code> 後 push，清單跟著變。</li>
<li>等部署跑完再按重新整理，網站出現。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>瀏覽器｜GitHub Pages 的 404 頁｜框網址列</div>

<div class="shot-todo"><b>②</b>github.com 的 repo 檔案清單｜發布資料夾展開｜框入口檔 <code>index.html</code> 的位置</div>

打開 `https://<帳號>.github.io/<repo>/`，看到的是 GitHub 的 404 頁（找不到網頁），不是你的網站。

## 原因

GitHub 在發布來源的最上層找不到入口檔（網站首頁的那個檔）。常見是檔名或位置不對，或 **Settings** > **Pages** 選的分支、資料夾不是放網站的那個。

## 解法

1. 到 repo 的 **Settings** > **Pages**，看 **Source** 選的是哪一種（見 [GitHub Pages 是什麼](pages-what.md)）。
2. 選 **Deploy from a branch**：確認 branch 與資料夾（`/` 或 `/docs`）選對，而且那個資料夾最上層有 `index.html`、`index.md` 或 `README.md` [G17]。
3. 選 **GitHub Actions**：workflow 上傳的成品最上層要有 `index.html`；到 **Actions** 分頁看最近一次部署有沒有成功，紅叉就看 [部署失敗](pages-actions-failed.md) [G18]。
4. 檔名大小寫要完全一樣，`Index.html` 不行 [G18]；改好 push 後，等部署跑完再重新整理（見 [網站沒更新](pages-stale.md)）。

## 預防

網站首頁的檔名一律用小寫 `index.html`（或 `index.md`）。

## 來源

- [G18] GitHub Docs：Troubleshooting 404 errors for GitHub Pages sites — <https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites>（官方）
- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
