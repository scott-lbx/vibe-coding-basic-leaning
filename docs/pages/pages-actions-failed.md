---
slug: pages-actions-failed
type: problem
title: 部署失敗：Get Pages site failed 等
area: pages
rhino: []
errors:
  - "Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions"
  - 'Branch "x" is not allowed to deploy to github-pages due to environment protection rules.（未驗證）'
  - "Resource not accessible by integration（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G29, G16, S5]
priority: P1
related: [pages-what, pages-404, pages-stale]
---

# 部署失敗：Get Pages site failed 等

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="部署失敗的原因：workflow 要發布時被 Pages 設定擋下；Source 改成 GitHub Actions 後重跑成功">
<rect class="zone" x="16" y="50" width="140" height="180" rx="6"/>
<text x="86" y="40" text-anchor="middle">本機</text>
<use class="local" xlink:href="#i-laptop" x="46" y="86" width="80" height="80"/>
<path class="arrow local" d="M130 126 H 200" marker-end="url(#a-arrow-local)"/>
<text class="sub local" x="166" y="116" text-anchor="middle">push</text>
<rect class="zone" x="186" y="50" width="270" height="180" rx="6" data-hl="1"/>
<text x="321" y="40" text-anchor="middle">Actions：workflow</text>
<rect class="box" x="206" y="100" width="100" height="50" rx="6"/>
<text x="256" y="131" text-anchor="middle">建置</text>
<path class="arrow" d="M306 125 H 330" marker-end="url(#a-arrow)"/>
<rect class="box" x="336" y="100" width="100" height="50" rx="6"/>
<text x="386" y="131" text-anchor="middle">發布</text>
<use class="mute" xlink:href="#i-gear" x="305" y="168" width="32" height="32" data-s="=1"/>
<use class="bad" xlink:href="#i-no" x="305" y="168" width="32" height="32" data-s="2-3"/>
<use class="ok" xlink:href="#i-ok" x="305" y="168" width="32" height="32" data-s="4"/>
<text class="sub bad" x="321" y="218" text-anchor="middle" data-s="2-3">紅叉：部署失敗</text>
<text class="sub ok" x="321" y="218" text-anchor="middle" data-s="4">綠勾：部署成功</text>
<path class="arrow flow" d="M436 125 H 466" marker-end="url(#a-arrow)" data-s="=1"/>
<path class="arrow bad" d="M436 125 H 466" marker-end="url(#a-arrow-bad)" data-s="2-3"/>
<use class="bad" xlink:href="#i-lock" x="470" y="105" width="40" height="40" data-s="2-3"/>
<path class="arrow ok flow" d="M436 125 H 584" marker-end="url(#a-arrow-ok)" data-s="4"/>
<rect class="zone" x="540" y="50" width="164" height="180" rx="6"/>
<text x="622" y="40" text-anchor="middle">GitHub Pages</text>
<use class="mute" xlink:href="#i-globe" x="590" y="93" width="64" height="64" data-s="1-3"/>
<use class="ok" xlink:href="#i-globe" x="590" y="93" width="64" height="64" data-s="4"/>
<g data-s="=2">
<rect class="box bad" x="420" y="246" width="284" height="34" rx="4"/>
<text class="sub bad" x="562" y="268" text-anchor="middle">Source 不是 GitHub Actions</text>
</g>
<g data-s="3">
<rect class="box ok" x="420" y="246" width="284" height="34" rx="4" data-hl="3"/>
<text class="sub ok" x="562" y="268" text-anchor="middle">Source 改成 GitHub Actions</text>
</g>
</svg>
<ol class="anim-steps">
<li>push 後 workflow 開始跑：先建置、再發布。</li>
<li>發布時被擋下：Pages 沒開，或 <b>Source</b> 不是 <b>GitHub Actions</b>，出現紅叉。</li>
<li>到 <b>Settings</b> &gt; <b>Pages</b>，把 <b>Source</b> 改成 <b>GitHub Actions</b>。</li>
<li>再 push 一次，workflow 重跑，這次發布得出去。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁操作：Actions 分頁點進紅叉的 run、展開失敗步驟看錯誤行，到 Pages 把 Source 改成 GitHub Actions，重跑變綠勾">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="34"/>
<text class="v-dim" x="14" y="22">←</text><text class="v-dim" x="34" y="22">→</text><text class="v-dim" x="54" y="22">↻</text>
<rect class="v-input" x="76" y="6" width="580" height="22" rx="11"/>
<rect class="v-code" x="92" y="13" width="200" height="8" rx="2"/>
<text class="v-dim" x="666" y="22">—</text><text class="v-dim" x="684" y="22">☐</text><text class="v-dim" x="702" y="22">✕</text>
<rect class="g-head" x="0.5" y="34" width="719" height="76"/>
<text class="g-link" x="24" y="62" style="font-size:14px;font-weight:600">&lt;帳號&gt; / &lt;repo&gt;</text>
<rect class="v-code" x="24" y="90" width="44" height="9" rx="2"/>
<rect class="v-row" x="76" y="84" width="72" height="20" rx="4" data-hl="1"/>
<text x="88" y="99">Actions</text>
<rect x="80" y="106" width="64" height="3" style="fill:#c9822e" data-s="1-3"/>
<rect x="80" y="106" width="64" height="3" style="fill:#c9822e" data-s="=5"/>
<rect class="v-code" x="160" y="90" width="52" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-gear" x="226" y="87" width="14" height="14"/>
<text x="244" y="99">Settings</text>
<rect x="222" y="106" width="78" height="3" style="fill:#c9822e" data-s="=4"/>
<g data-s="1-2">
<rect class="g-box" x="24" y="128" width="672" height="160" rx="6"/>
<rect class="g-head" x="24" y="128" width="672" height="36" rx="6"/>
<rect class="v-code" x="40" y="142" width="110" height="9" rx="2"/>
<rect class="v-row" x="25" y="165" width="670" height="38" data-hl="2"/>
<circle cx="44" cy="184" r="8" style="fill:#d1242f"/>
<text x="44" y="188" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✕</text>
<rect class="v-code2" x="62" y="176" width="180" height="9" rx="2"/>
<rect class="v-code" x="62" y="190" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="204" x2="695" y2="204"/>
<circle cx="44" cy="224" r="8" style="fill:#1a7f37"/>
<text x="44" y="228" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="216" width="150" height="9" rx="2"/>
<rect class="v-code" x="62" y="230" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="244" x2="695" y2="244"/>
<circle cx="44" cy="264" r="8" style="fill:#1a7f37"/>
<text x="44" y="268" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="256" width="200" height="9" rx="2"/>
<rect class="v-code" x="62" y="270" width="120" height="7" rx="2"/>
</g>
<g data-s="=3">
<rect class="v-code" x="32" y="140" width="110" height="9" rx="2"/>
<rect class="v-row-hl" x="24" y="160" width="160" height="28" rx="4"/>
<circle cx="40" cy="174" r="7" style="fill:#d1242f"/>
<text x="40" y="178" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✕</text>
<rect class="v-code" x="54" y="170" width="90" height="9" rx="2"/>
<rect x="200" y="128" width="496" height="272" rx="6" class="t-bg"/>
<rect x="216" y="144" width="160" height="10" rx="2" style="fill:#3a3f46"/>
<text class="t-ok" x="216" y="186">✓</text>
<rect x="236" y="178" width="170" height="9" rx="2" style="fill:#3a3f46"/>
<text class="t-ok" x="216" y="210">✓</text>
<rect x="236" y="202" width="140" height="9" rx="2" style="fill:#3a3f46"/>
<rect x="208" y="215" width="480" height="24" rx="3" style="fill:none;stroke:none;stroke-width:2" data-hl="3"/>
<text class="t-dim" x="216" y="232">⌄</text>
<text class="t-err" x="230" y="232">✕</text>
<rect x="248" y="224" width="150" height="9" rx="2" style="fill:#5a3a3a"/>
<text class="t-dim" x="232" y="258" text-anchor="end">1</text>
<rect x="244" y="250" width="200" height="8" rx="2" style="fill:#3a3f46"/>
<rect x="208" y="264" width="480" height="44" rx="3" style="fill:none;stroke:none;stroke-width:2" data-hl="3"/>
<text class="t-dim" x="232" y="280" text-anchor="end">2</text>
<text class="t-err" x="244" y="280">Get Pages site failed. Please verify that the repository has</text>
<text class="t-err" x="244" y="298">Pages enabled and configured to build using GitHub Actions</text>
<text class="t-dim" x="216" y="334">⊘</text>
<rect x="236" y="326" width="130" height="9" rx="2" style="fill:#2a2e33"/>
<text class="t-dim" x="216" y="358">⊘</text>
<rect x="236" y="350" width="110" height="9" rx="2" style="fill:#2a2e33"/>
</g>
<g data-s="=4">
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
<rect class="m-box" x="210" y="252" width="220" height="62" rx="6"/>
<text class="m-t" x="226" y="274">Deploy from a branch</text>
<rect class="m-sel" x="211" y="283" width="218" height="28"/>
<text class="m-t" x="226" y="302">GitHub Actions</text>
</g>
<g data-s="=5">
<rect class="g-box" x="24" y="128" width="672" height="200" rx="6"/>
<rect class="g-head" x="24" y="128" width="672" height="36" rx="6"/>
<rect class="v-code" x="40" y="142" width="110" height="9" rx="2"/>
<rect class="v-row-hl" x="25" y="165" width="670" height="38"/>
<circle cx="44" cy="184" r="8" style="fill:#1a7f37"/>
<text x="44" y="188" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="176" width="160" height="9" rx="2"/>
<rect class="v-code" x="62" y="190" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="204" x2="695" y2="204"/>
<circle cx="44" cy="224" r="8" style="fill:#d1242f"/>
<text x="44" y="228" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✕</text>
<rect class="v-code2" x="62" y="216" width="180" height="9" rx="2"/>
<rect class="v-code" x="62" y="230" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="244" x2="695" y2="244"/>
<circle cx="44" cy="264" r="8" style="fill:#1a7f37"/>
<text x="44" y="268" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="256" width="150" height="9" rx="2"/>
<rect class="v-code" x="62" y="270" width="120" height="7" rx="2"/>
<line class="m-sep" x1="25" y1="284" x2="695" y2="284"/>
<circle cx="44" cy="304" r="8" style="fill:#1a7f37"/>
<text x="44" y="308" text-anchor="middle" style="fill:#ffffff;font-size:11px;font-weight:700">✓</text>
<rect class="v-code2" x="62" y="296" width="200" height="9" rx="2"/>
<rect class="v-code" x="62" y="310" width="120" height="7" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="112" cy="95" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="200" cy="181" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="300" cy="228" r="14"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="297" r="14"/></g>
<g data-at="1:-88,-86 3:100,47 4:100,116">
<path class="v-cursor" transform="translate(200,181)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點 repo 上方的 <b>Actions</b> 分頁，最上面那次 run 是紅叉。</li>
<li>點進紅叉的 run。</li>
<li>展開失敗的步驟，找到錯誤那一行：<code>Get Pages site failed…</code>。</li>
<li>到 <b>Settings</b> &gt; <b>Pages</b>，把 <b>Source</b> 改成 <b>GitHub Actions</b>。</li>
<li>再 push 一次讓 workflow 重跑：最上面多一次 run，這次是綠勾。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>repo 的 Actions 分頁｜最近一次 run 是紅叉｜框失敗的那次 run</div>

<div class="shot-todo"><b>②</b>run 記錄頁｜展開失敗的步驟｜框錯誤那一行</div>

點進紅叉的 run（部署跑一次的紀錄）、展開失敗的步驟，會看到其中一則：

```text
Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions
```

也可能是下面兩則（確切字樣未驗證）：

```text
Branch "x" is not allowed to deploy to github-pages due to environment protection rules.
Resource not accessible by integration
```

## 原因

workflow（自動建置、部署網站的設定檔）要發布時，repo 的 Pages 設定或權限不讓它發布。例如 **Settings** > **Pages** 的 **Source** 沒設成 **GitHub Actions** [G29][S5]。

| 訊息關鍵字 | 原因 |
|---|---|
| `Get Pages site failed` | Pages 沒開，或 Source 不是 **GitHub Actions** [G29] |
| `not allowed to deploy to github-pages` | 從 main 以外的分支部署，被 `github-pages` 部署環境擋下（未驗證） |
| `Resource not accessible by integration` | workflow 少了發布用的權限（未驗證） |

## 解法

1. 在 **Actions** 分頁點紅叉的 run，展開失敗的步驟，對照上表找出是哪一則。
2. `Get Pages site failed`：到 **Settings** > **Pages**，把 **Source** 改成 **GitHub Actions**，再 push 一次讓 workflow 重跑 [G16]。
3. `not allowed to deploy`：把改動合併到 main，從 main push 部署（未驗證）。
4. `Resource not accessible by integration`：打開 `.github/workflows/` 裡的 workflow 檔，確認 `permissions` 底下有這兩行（未驗證）。

```yaml
permissions:
  pages: write
  id-token: write
```

## 預防

workflow 用建站工具產生的版本（例如 `zensical new`），不要照舊教學自己抄 [S5]。

## 來源

- [G29] actions/configure-pages issue #83 — <https://github.com/actions/configure-pages/issues/83>（單一來源）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
- [S5] Zensical：Publish your site — <https://zensical.org/docs/publish-your-site>（官方）
