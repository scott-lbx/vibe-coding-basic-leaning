---
slug: pages-stale
type: problem
title: push 了，網站沒更新
area: pages
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G17, G16]
priority: P2
related: [pages-actions-failed, pages-404, git-publish]
---

# push 了，網站沒更新

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="網站沒更新的原因：部署還在跑；黃點變綠勾後網站才換成新內容">
<rect class="zone" x="16" y="50" width="150" height="180" rx="6"/>
<text x="91" y="40" text-anchor="middle">本機</text>
<use class="local" xlink:href="#i-laptop" x="51" y="86" width="80" height="80"/>
<path class="arrow local" d="M136 126 H 236" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="181" y="116" text-anchor="middle">push</text>
<rect class="zone" x="196" y="50" width="220" height="180" rx="6" data-hl="2-3"/>
<text x="306" y="40" text-anchor="middle">Actions 分頁</text>
<circle class="node" cx="306" cy="126" r="20" data-s="=1"/>
<circle cx="306" cy="126" r="20" style="fill:#c9a23a" data-s="=2"/>
<text class="sub" x="306" y="186" text-anchor="middle" data-s="=2">黃點：還在跑</text>
<text class="sub" x="306" y="208" text-anchor="middle" data-s="=2">push 後最多 10 分鐘</text>
<use class="ok" xlink:href="#i-ok" x="282" y="102" width="48" height="48" data-s="3"/>
<text class="sub ok" x="306" y="186" text-anchor="middle" data-s="3">綠勾：跑完了</text>
<path class="thin" d="M332 126 H 536" style="stroke-dasharray:4 4" data-s="1-2"/>
<path class="arrow ok flow" d="M336 126 H 552" marker-end="url(#a-arrow-ok)" data-s="3"/>
<rect class="zone" x="500" y="50" width="204" height="180" rx="6"/>
<text x="602" y="40" text-anchor="middle">網站</text>
<use class="mute" xlink:href="#i-file" x="562" y="82" width="80" height="80" data-s="1-2"/>
<text class="sub bad" x="602" y="190" text-anchor="middle" data-s="1-2">還是舊內容</text>
<use class="ok" xlink:href="#i-file" x="562" y="82" width="80" height="80" data-s="3"/>
<text class="sub ok" x="602" y="190" text-anchor="middle" data-s="3">換成新內容</text>
<g data-s="4">
<text class="sub" x="520" y="268" text-anchor="end">還是舊的就按</text>
<rect class="box" x="530" y="248" width="144" height="32" rx="5"/>
<text class="mono" x="602" y="269" text-anchor="middle">Ctrl+F5</text>
</g>
</svg>
<ol class="anim-steps">
<li>push 完馬上重新整理網站，內容還是舊的，也沒有錯誤訊息。</li>
<li>部署還沒跑完：<b>Actions</b> 是黃點，push 後最多要 10 分鐘。</li>
<li>變綠勾就是跑完了，網站才換成新內容。</li>
<li>綠勾了還是舊的：按 <code>Ctrl+F5</code> 強制重新整理（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁操作：Actions 分頁看最上面那次 run，黃點變綠勾後開網站，還是舊的就按 Ctrl+F5">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="34"/>
<text class="v-dim" x="14" y="22">←</text><text class="v-dim" x="34" y="22">→</text>
<rect class="v-row" x="48" y="6" width="20" height="22" rx="4" data-hl="4"/>
<text class="v-dim" x="52" y="22">↻</text>
<rect class="v-input" x="76" y="6" width="580" height="22" rx="11"/>
<rect class="v-code" x="92" y="13" width="200" height="8" rx="2" data-s="1-3"/>
<text x="92" y="21" data-s="4">https://&lt;帳號&gt;.github.io/&lt;repo&gt;/</text>
<text class="v-dim" x="666" y="22">—</text><text class="v-dim" x="684" y="22">☐</text><text class="v-dim" x="702" y="22">✕</text>
<rect class="g-head" x="0.5" y="34" width="719" height="76"/>
<text class="g-link" x="24" y="62" style="font-size:14px;font-weight:600">&lt;帳號&gt; / &lt;repo&gt;</text>
<rect class="v-code" x="24" y="90" width="44" height="9" rx="2"/>
<rect class="v-row" x="76" y="84" width="72" height="20" rx="4" data-hl="1"/>
<text x="88" y="99">Actions</text>
<rect x="80" y="106" width="64" height="3" style="fill:#c9822e"/>
<rect class="v-code" x="160" y="90" width="52" height="9" rx="2"/>
<rect class="v-code" x="228" y="90" width="60" height="9" rx="2"/>
<rect class="g-box" x="24" y="128" width="672" height="160" rx="6"/>
<rect class="g-head" x="24" y="128" width="672" height="36" rx="6"/>
<rect class="v-code" x="40" y="142" width="110" height="9" rx="2"/>
<rect class="v-row" x="25" y="165" width="670" height="38" data-hl="2-3"/>
<circle cx="44" cy="184" r="8" style="fill:#c9a23a" data-s="1-2"/>
<g data-s="3">
<circle cx="44" cy="184" r="8" style="fill:#1a7f37"/>
<text x="44" y="188" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
</g>
<rect class="v-code2" x="62" y="176" width="180" height="9" rx="2"/>
<rect class="v-code" x="62" y="190" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="204" x2="695" y2="204"/>
<circle cx="44" cy="224" r="8" style="fill:#1a7f37"/>
<text x="44" y="228" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="216" width="150" height="9" rx="2"/>
<rect class="v-code" x="62" y="230" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="244" x2="695" y2="244"/>
<circle cx="44" cy="264" r="8" style="fill:#d1242f"/>
<text x="44" y="268" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✕</text>
<rect class="v-code2" x="62" y="256" width="200" height="9" rx="2"/>
<rect class="v-code" x="62" y="270" width="120" height="7" rx="2"/>
<g data-s="=2">
<rect class="m-box" x="250" y="300" width="250" height="28" rx="4"/>
<text class="m-t" x="262" y="318">黃點：還在跑，等它變綠勾</text>
</g>
<g data-s="=3">
<rect class="m-box" x="250" y="300" width="250" height="28" rx="4"/>
<text class="m-t" x="262" y="318">綠勾：跑完了，可以開網站</text>
</g>
<g data-s="4">
<rect x="0.5" y="34" width="719" height="385" style="fill:#ffffff"/>
<rect x="0.5" y="34" width="719" height="52" style="fill:#eef1f4"/>
<rect class="v-code2" x="28" y="54" width="140" height="12" rx="2"/>
<rect class="v-code2" x="60" y="118" width="300" height="18" rx="3"/>
<rect class="v-code" x="60" y="160" width="560" height="9" rx="2"/>
<rect class="v-code" x="60" y="182" width="520" height="9" rx="2"/>
<rect class="v-code" x="60" y="204" width="580" height="9" rx="2"/>
<rect class="m-box" x="290" y="260" width="140" height="40" rx="6"/>
<text x="360" y="286" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#1f1f1f">Ctrl + F5</text>
<text class="v-dim" x="360" y="324" text-anchor="middle">強制重新整理（未驗證）</text>
</g>
<g data-s="=1"><circle class="v-click" cx="112" cy="95" r="14"/></g>
<g data-at="1:54,78 2:92,169 3:92,169">
<path class="v-cursor" transform="translate(58,17)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點 repo 上方的 <b>Actions</b> 分頁，看最上面那次 run。</li>
<li>前面是黃點：部署還在跑，等它跑完。</li>
<li>變綠勾：跑完了，這時再開網站。</li>
<li>綠勾了還是舊的：按 <code>Ctrl+F5</code> 強制重新整理（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>repo 的 Actions 分頁｜部署中｜框 run 前面的黃點、綠勾或紅叉</div>

push 完重新整理網站，內容還是舊的；沒有錯誤訊息。

## 原因

部署還沒跑完：push 後最多要 10 分鐘網站才會更新 [G17]。也可能部署失敗，或根本沒有觸發部署。

## 解法

1. 到 repo 的 **Actions** 分頁看最上面那次 run（部署跑一次的紀錄）：黃點是還在跑，綠勾是跑完，紅叉是失敗。
2. 黃點：等它變綠勾再開網站；綠勾了還是舊的，按 ++ctrl+f5++ 強制重新整理（未驗證）。
3. 紅叉：照 [部署失敗](pages-actions-failed.md) 處理。
4. 沒有新的 run：push 可能沒上去，照 [commit 了 GitHub 看不到](../git/git-publish.md) 確認；官方範本只在 push 到預設分支（通常是 main）時才部署 [G16]。

## 來源

- [G17] GitHub Docs：Creating a GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site>（官方）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
