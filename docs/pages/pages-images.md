---
slug: pages-images
type: problem
title: 本機正常，網站上破圖
area: pages
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [G7]
priority: P2
related: [pages-what, pages-404, git-too-large]
---

# 本機正常，網站上破圖

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="破圖的原因：Windows 不分大小寫、網站分；檔名大小寫改成一樣後網站也正常">
<rect class="zone" x="16" y="50" width="200" height="200" rx="6" data-hl="1"/>
<text x="116" y="40" text-anchor="middle">Markdown 裡寫</text>
<use class="local" xlink:href="#i-file" x="84" y="66" width="64" height="64"/>
<text class="mono" x="116" y="160" text-anchor="middle" data-s="1-3">plan.png</text>
<text class="mono ok" x="116" y="160" text-anchor="middle" data-s="4">Plan.PNG</text>
<text class="sub" x="116" y="204" text-anchor="middle">實際檔名</text>
<text class="mono" x="116" y="226" text-anchor="middle">Plan.PNG</text>
<path class="arrow local" d="M216 130 C 260 130, 260 95, 304 95" marker-end="url(#a-arrow-local)" data-s="2"/>
<path class="arrow remote" d="M216 170 C 260 170, 260 205, 304 205" marker-end="url(#a-arrow-remote)" data-s="3"/>
<rect class="zone" x="300" y="50" width="404" height="90" rx="6" data-hl="2"/>
<use class="local" xlink:href="#i-laptop" x="316" y="63" width="64" height="64"/>
<use class="ok" xlink:href="#i-ok" x="420" y="68" width="40" height="40" data-s="2"/>
<text class="sub ok" x="440" y="128" text-anchor="middle" data-s="2">照樣顯示</text>
<text x="500" y="90">本機預覽</text>
<text class="sub" x="500" y="112">Windows 不分大小寫</text>
<rect class="zone" x="300" y="160" width="404" height="90" rx="6" data-hl="3"/>
<use class="remote" xlink:href="#i-globe" x="316" y="173" width="64" height="64"/>
<use class="bad" xlink:href="#i-file-x" x="420" y="178" width="40" height="40" data-s="=3"/>
<text class="sub bad" x="440" y="238" text-anchor="middle" data-s="=3">破圖</text>
<use class="ok" xlink:href="#i-ok" x="420" y="178" width="40" height="40" data-s="4"/>
<text class="sub ok" x="440" y="238" text-anchor="middle" data-s="4">正常顯示</text>
<text x="500" y="200">網站</text>
<text class="sub" x="500" y="222">分大小寫</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="4">路徑用相對路徑，例如 images/plan.png</text>
</svg>
<ol class="anim-steps">
<li>Markdown 裡寫 <code>plan.png</code>，實際檔名卻是 <code>Plan.PNG</code>。</li>
<li>Windows 不分大小寫：VS Code 預覽照樣顯示。</li>
<li>網站分大小寫：找不到這個檔，變成破圖（未驗證）。</li>
<li>Markdown 改成和實際檔名大小寫一樣，用相對路徑：網站也正常（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（瀏覽器開發者工具）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="瀏覽器操作：F12 開開發者工具、切到 Network、重新整理找 404 的圖片，看網址哪段不對">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="34"/>
<text class="v-dim" x="14" y="22">←</text><text class="v-dim" x="34" y="22">→</text>
<rect class="v-row" x="48" y="6" width="20" height="22" rx="4" data-hl="3"/>
<rect class="v-row" x="48" y="6" width="20" height="22" rx="4" data-hl="5"/>
<text class="v-dim" x="52" y="22">↻</text>
<rect class="v-input" x="76" y="6" width="580" height="22" rx="11"/>
<text x="92" y="21">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text class="v-dim" x="666" y="22">—</text><text class="v-dim" x="684" y="22">☐</text><text class="v-dim" x="702" y="22">✕</text>
<rect x="0.5" y="34" width="719" height="36" style="fill:#eef1f4"/>
<rect class="v-code2" x="28" y="48" width="140" height="10" rx="2"/>
<rect class="v-code2" x="40" y="86" width="220" height="14" rx="3"/>
<g data-s="1-4">
<rect x="40" y="114" width="200" height="72" style="fill:none;stroke:#b0b0b0;stroke-dasharray:4 3"/>
<use class="v-icon" xlink:href="#i-file-x" x="50" y="124" width="22" height="22"/>
</g>
<g data-s="5">
<rect x="40" y="114" width="200" height="72" style="fill:#c3d3e6"/>
<path d="M48 180 L100 136 L140 164 L168 146 L232 180 Z" style="fill:#8fa6c0"/>
<circle cx="200" cy="132" r="8" style="fill:#e6edf5"/>
</g>
<rect class="v-code" x="270" y="118" width="400" height="9" rx="2"/>
<rect class="v-code" x="270" y="140" width="360" height="9" rx="2"/>
<rect class="v-code" x="270" y="162" width="300" height="9" rx="2"/>
<rect x="0.5" y="198" width="719" height="221.5" style="fill:#ffffff;stroke:#c8c8c8;stroke-width:1"/>
<rect x="0.5" y="198" width="719" height="28" style="fill:#f3f3f3"/>
<rect class="v-code" x="14" y="208" width="52" height="8" rx="2"/>
<rect class="v-code" x="80" y="208" width="40" height="8" rx="2"/>
<rect class="v-code" x="134" y="208" width="44" height="8" rx="2"/>
<rect class="v-row" x="184" y="201" width="66" height="22" rx="3" data-hl="2"/>
<text x="192" y="217">Network</text>
<rect x="184" y="223" width="66" height="3" style="fill:#3f6a94" data-s="2"/>
<rect class="v-code" x="264" y="208" width="48" height="8" rx="2"/>
<rect x="0.5" y="226" width="719" height="22" style="fill:#f8f8f8"/>
<rect class="v-code" x="14" y="233" width="40" height="8" rx="2"/>
<rect class="v-code" x="334" y="233" width="40" height="8" rx="2"/>
<line class="m-sep" x1="320" y1="226" x2="320" y2="419"/>
<g data-s="3">
<rect class="v-code" x="14" y="257" width="120" height="8" rx="2"/>
<rect class="v-code" x="334" y="257" width="24" height="8" rx="2"/>
<line class="m-sep" x1="1" y1="270" x2="719" y2="270"/>
<rect class="v-row" x="1" y="271" width="718" height="22" data-hl="3-4"/>
<text x="14" y="286" data-s="3-4" style="fill:#d1242f">plan.png</text>
<text x="334" y="286" data-s="3-4" style="fill:#d1242f;font-weight:700">404</text>
<text x="14" y="286" data-s="5">Plan.PNG</text>
<rect class="v-code" x="334" y="279" width="24" height="8" rx="2" data-s="5"/>
<line class="m-sep" x1="1" y1="294" x2="719" y2="294"/>
<rect class="v-code" x="14" y="301" width="90" height="8" rx="2"/>
<rect class="v-code" x="334" y="301" width="24" height="8" rx="2"/>
<line class="m-sep" x1="1" y1="316" x2="719" y2="316"/>
<rect class="v-code" x="14" y="323" width="140" height="8" rx="2"/>
<rect class="v-code" x="334" y="323" width="24" height="8" rx="2"/>
</g>
<g data-s="=4">
<rect x="321" y="227" width="398" height="192" style="fill:#ffffff"/>
<rect class="v-code" x="336" y="246" width="70" height="8" rx="2"/>
<text x="336" y="278">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text x="336" y="298">images/</text>
<rect x="386" y="285" width="60" height="18" rx="3" style="fill:#fdf0dd;stroke:#c9822e;stroke-width:1.5"/>
<text x="390" y="298" style="fill:#d1242f;font-weight:700">plan.png</text>
<text class="g-red" x="336" y="330">實際檔名是 Plan.PNG（大小寫不同）</text>
</g>
<g data-s="=1">
<rect class="m-box" x="300" y="108" width="120" height="44" rx="6"/>
<text x="360" y="137" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#1f1f1f">F12</text>
</g>
<g data-s="=2"><circle class="v-click" cx="217" cy="212" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="58" cy="17" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="100" cy="282" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="58" cy="17" r="12"/></g>
<g data-at="1:82,133 2:159,195 4:42,265">
<path class="v-cursor" transform="translate(58,17)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在破圖的頁面按 <code>F12</code>，下方打開開發者工具。</li>
<li>切到 <b>Network</b> 分頁。</li>
<li>按重新整理，找狀態是 404 的圖片。</li>
<li>點那一列看網址：<code>plan.png</code> 和實際檔名 <code>Plan.PNG</code> 大小寫不同（未驗證）。</li>
<li>Markdown 裡的檔名改成一樣，再重新整理：圖片出現（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>瀏覽器開發者工具的 Network 分頁｜圖片請求 404｜框網址裡錯的那段路徑</div>

在 VS Code 預覽裡圖片正常，上了 `https://<帳號>.github.io/<repo>/` 卻變成破圖或空白框。

## 原因

網站分大小寫、Windows 不分：檔名是 `Plan.PNG`、Markdown 裡寫 `plan.png`，本機照樣顯示，網站就找不到（未驗證）。路徑用 `C:\` 或 `/` 開頭時，在 `<帳號>.github.io/<repo>/` 底下會指到錯的位置（未驗證）。

## 解法

1. 在破圖的頁面按 ++f12++ 開開發者工具，切到 **Network** 分頁後重新整理，找狀態是 404 的圖片，看它要的網址哪一段不對。
2. 把 Markdown 裡寫的檔名改成和實際檔名大小寫完全一樣（未驗證）。
3. 路徑改成從這一頁出發的相對路徑，例如 `images/plan.png`、`../assets/plan.png`，不要用 `C:\` 或 `/` 開頭（未驗證）。
4. 圖片不要放 Git LFS（把大檔另外存的機制），Pages 不能用 LFS 的檔 [G7]。

## 預防

圖片檔名一律用小寫英文，不含空格（未驗證）。

## 來源

- [G7] GitHub Docs：About Git Large File Storage — <https://docs.github.com/repositories/working-with-files/managing-large-files/about-git-large-file-storage>（官方）
