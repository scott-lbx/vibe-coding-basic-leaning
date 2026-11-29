---
slug: proj-layout
type: concept
title: 專案資料夾樣板：README 給人、AGENTS.md 給 AI
area: proj
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L3, L1, A3]
priority: P1
related: [proj-path, ai-rules, git-ignore, git-still-tracked]
---

# 專案資料夾樣板：README 給人、AGENTS.md 給 AI

**根目錄放 README.md 給人看、AGENTS.md 給 AI 看，其餘照用途分資料夾。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="專案資料夾樣板：README.md 給人、AGENTS.md 給 AI、其餘照用途分資料夾，outputs 不上傳">
<use class="local" xlink:href="#i-folder" x="16" y="22" width="22" height="22"/>
<text class="mono" x="44" y="40">my-project/</text>
<path class="thin" d="M27 48 V 247 M27 67 H 44 M27 97 H 44 M27 127 H 44 M27 157 H 44 M27 187 H 44 M27 217 H 44 M27 247 H 44"/>
<rect x="40" y="54" width="440" height="26" rx="4" style="fill:none;stroke:none;stroke-width:2" data-hl="1"/>
<use class="mute" xlink:href="#i-file" x="50" y="57" width="20" height="20"/>
<text class="mono" x="76" y="72">README.md</text>
<rect x="40" y="84" width="440" height="26" rx="4" style="fill:none;stroke:none;stroke-width:2" data-hl="2"/>
<use class="mute" xlink:href="#i-file" x="50" y="87" width="20" height="20"/>
<text class="mono" x="76" y="102">AGENTS.md</text>
<use class="mute" xlink:href="#i-list" x="50" y="117" width="20" height="20"/>
<text class="mono" x="76" y="132">.gitignore</text>
<use class="mute" xlink:href="#i-folder" x="50" y="147" width="20" height="20"/>
<text class="mono" x="76" y="162">docs/</text>
<use class="mute" xlink:href="#i-folder" x="50" y="177" width="20" height="20"/>
<text class="mono" x="76" y="192">src/</text>
<use class="mute" xlink:href="#i-folder" x="50" y="207" width="20" height="20"/>
<text class="mono" x="76" y="222">gh/</text>
<rect x="40" y="234" width="440" height="26" rx="4" style="fill:none;stroke:none;stroke-width:2" data-hl="4"/>
<use class="mute" xlink:href="#i-folder" x="50" y="237" width="20" height="20"/>
<text class="mono" x="76" y="252">outputs/</text>
<g data-s="1">
<use class="local" xlink:href="#i-user" x="216" y="55" width="22" height="22"/>
<text class="sub local" x="246" y="72">給人看：是什麼、怎麼用</text>
</g>
<g data-s="2">
<use class="ai" xlink:href="#i-robot" x="216" y="85" width="22" height="22"/>
<text class="sub" x="246" y="102">給 AI 看：專案規則，開工先讀</text>
</g>
<g data-s="3">
<text class="sub" x="246" y="162">想法、筆記、開發日誌</text>
<text class="sub" x="246" y="192">程式碼</text>
<use class="mute" xlink:href="#i-file-gh" x="216" y="205" width="22" height="22"/>
<text class="sub" x="246" y="222">Grasshopper 檔（.gh）</text>
</g>
<g data-s="4">
<text class="sub" x="246" y="132">哪些檔不進 Git</text>
<text class="sub bad" x="246" y="252">圖片、影片、渲染成果</text>
<rect class="zone" x="520" y="60" width="184" height="200" rx="6"/>
<text x="612" y="50" text-anchor="middle">GitHub</text>
<use class="remote" xlink:href="#i-cloud" x="572" y="76" width="80" height="80"/>
<text class="sub" x="612" y="178" text-anchor="middle">其餘上傳</text>
<use class="bad" xlink:href="#i-no" x="596" y="194" width="32" height="32"/>
<text class="sub bad" x="612" y="248" text-anchor="middle">outputs 不上傳</text>
<path class="arrow remote" d="M440 140 H 560" marker-end="url(#a-arrow-remote)"/>
</g>
</svg>
<ol class="anim-steps">
<li>根目錄放 <code>README.md</code>：給人看，這個專案是什麼、怎麼用。</li>
<li><code>AGENTS.md</code>：給 AI 看的專案規則，AI 開工先讀。</li>
<li>其餘照用途分資料夾，名稱直白：<code>docs</code>、<code>src</code>、<code>gh</code>。</li>
<li><code>outputs</code> 放成果，寫進 <code>.gitignore</code>，大檔不上傳 GitHub。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Explorer 裡看樣板資料夾，依序打開 README.md、AGENTS.md、.gitignore，展開 src">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="360" y="20" text-anchor="middle">my-project</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect class="v-row" x="5" y="38" width="36" height="34" rx="4" data-hl="1"/>
<rect x="0.5" y="38" width="2.5" height="34" style="fill:#005fb8"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="43" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">EXPLORER</text>
<text class="v-dim" x="54" y="76">⌄</text>
<text class="v-head" x="66" y="76">MY-PROJECT</text>
<text class="v-dim" x="58" y="100">›</text>
<use class="v-icon" xlink:href="#i-folder" x="68" y="88" width="16" height="16"/>
<text x="90" y="100">docs</text>
<text x="200" y="100" style="fill:#9a6b34;font-size:11px">筆記、日誌</text>
<text class="v-dim" x="58" y="122">›</text>
<use class="v-icon" xlink:href="#i-folder" x="68" y="110" width="16" height="16"/>
<text x="90" y="122">gh</text>
<text x="200" y="122" style="fill:#9a6b34;font-size:11px">.gh 檔</text>
<text class="v-dim" x="58" y="144">›</text>
<use class="v-icon" xlink:href="#i-folder" x="68" y="132" width="16" height="16"/>
<text x="90" y="144">outputs</text>
<text x="200" y="144" style="fill:#9a6b34;font-size:11px">成果，不上傳</text>
<rect class="v-row" x="50" y="151" width="246" height="22" data-hl="5"/>
<text class="v-dim" x="58" y="166" data-s="1-4">›</text>
<text class="v-dim" x="56" y="166" data-s="5">⌄</text>
<use class="v-icon" xlink:href="#i-folder" x="68" y="154" width="16" height="16"/>
<text x="90" y="166">src</text>
<text x="200" y="166" style="fill:#9a6b34;font-size:11px">程式碼</text>
<g data-s="5">
<rect class="v-row-hl" x="50" y="173" width="246" height="22"/>
<use class="v-icon" xlink:href="#i-file" x="84" y="176" width="16" height="16"/>
<text x="106" y="188">README.md</text>
<text x="200" y="188" style="fill:#9a6b34;font-size:11px">保留空資料夾</text>
</g>
<g data-at="1:0,-22 2:0,-22 3:0,-22 4:0,-22">
<rect class="v-row" x="50" y="195" width="246" height="22" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="68" y="198" width="16" height="16"/>
<text x="90" y="210">.gitignore</text>
<text x="200" y="210" style="fill:#9a6b34;font-size:11px">不進 Git 的清單</text>
<rect class="v-row" x="50" y="217" width="246" height="22" data-hl="3"/>
<use class="v-icon" xlink:href="#i-file" x="68" y="220" width="16" height="16"/>
<text x="90" y="232">AGENTS.md</text>
<text x="200" y="232" style="fill:#9a6b34;font-size:11px">給 AI 看</text>
<rect class="v-row" x="50" y="239" width="246" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="68" y="242" width="16" height="16"/>
<text x="90" y="254">README.md</text>
<text x="200" y="254" style="fill:#9a6b34;font-size:11px">給人看</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<g data-s="2">
<rect x="300" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50" data-s="=2">README.md</text>
<text x="330" y="50" data-s="=3">AGENTS.md</text>
<text x="330" y="50" data-s="=4">.gitignore</text>
<text x="330" y="50" data-s="=5">README.md</text>
</g>
<g data-s="2-3">
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="140" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="300" height="9" rx="2"/>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text><rect class="v-code" x="336" y="140" width="250" height="9" rx="2"/>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><rect class="v-code" x="336" y="160" width="280" height="9" rx="2"/>
<text class="v-dim" x="322" y="188" text-anchor="end">6</text>
<text class="v-dim" x="322" y="208" text-anchor="end">7</text><rect class="v-code2" x="336" y="200" width="110" height="9" rx="2"/>
<text class="v-dim" x="322" y="228" text-anchor="end">8</text><rect class="v-code" x="336" y="220" width="230" height="9" rx="2"/>
</g>
<g data-s="=4">
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code" x="336" y="80" width="90" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text x="336" y="108" style="font-family:Consolas,monospace;fill:#1f1f1f">outputs/</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="70" height="9" rx="2"/>
</g>
<g data-s="=5">
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="100" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="220" height="9" rx="2"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="23" cy="54" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="100" cy="228" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="100" cy="206" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="100" cy="184" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="90" cy="162" r="12"/></g>
<g data-at="1:-67,-108 2:10,66 3:10,44 4:10,22">
<path class="v-cursor" transform="translate(90,162)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點左邊的 <b>Explorer</b> 圖示，看專案根目錄的資料夾與檔案。</li>
<li>點 <code>README.md</code>：給人看的專案說明。</li>
<li>點 <code>AGENTS.md</code>：給 AI 看的專案規則，AI 開工先讀。</li>
<li>點 <code>.gitignore</code>：裡面寫了 <code>outputs/</code>，成果不上傳。</li>
<li>展開 <code>src</code>：空資料夾放一個 <code>README.md</code> 才會上 GitHub。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>VS Code 的 Explorer｜樣板資料夾樹全部展開｜每個資料夾旁註一句用途</div>

## 說明

```text
my-project/
├─ README.md      # 給人看：這個專案是什麼、怎麼用
├─ AGENTS.md      # 給 AI 看：專案規則，AI 開工先讀
├─ .gitignore     # 哪些檔不進 Git
├─ docs/          # 想法、筆記、開發日誌
├─ src/           # 程式碼
├─ gh/            # Grasshopper 檔（.gh）
└─ outputs/       # 圖片、影片、渲染成果；寫進 .gitignore，不上傳
```

資料夾名稱要直白，人和 AI 看名字就知道裡面是什麼；原始資料和產出分開，大檔不進 Git [L3]。空資料夾不會上 GitHub，要保留就放一個說明檔，例如 `src/README.md` [L1]。

## 常見狀況

- [規則檔：AGENTS.md 寫什麼](../ai/ai-rules.md)
- [.gitignore：什麼進 Git、什麼不進](../git/git-ignore.md)
- [寫進 .gitignore 了，檔案還在變更清單](../git/git-still-tracked.md)
- [專案放雲端、中文或太深的路徑就出怪事](proj-path.md)

## 來源

- [L3] 1110 AI 工具與專案開工教學大綱（2-2 資料夾結構）— 本機草稿（課程）
- [L1] Git 章草稿（Git 2.46.2、Git Bash 實測；空資料夾不出現在 `git status`）— 本機草稿
- [A3] Claude Code Docs：Memory — <https://code.claude.com/docs/en/memory>（官方）
