---
slug: ai-rhino-version
type: problem
title: AI 不知道我用哪版 Rhino
area: ai
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH1]
priority: P1
related: [ai-rules, gh-runtime, gh-script-errors]
---

# AI 不知道我用哪版 Rhino

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="AI 不知道 Rhino 版本只能猜，猜錯就跑不動；在 AGENTS.md 寫上版本後，AI 照你的版本回答">
<rect class="zone" x="16" y="40" width="200" height="190" rx="6"/>
<text x="116" y="30" text-anchor="middle">你的電腦</text>
<use class="local" xlink:href="#i-cube" x="76" y="70" width="80" height="80"/>
<text x="116" y="180" text-anchor="middle">你的 Rhino</text>
<use class="ai" xlink:href="#i-robot" x="560" y="70" width="80" height="80"/>
<text x="600" y="180" text-anchor="middle">AI</text>
<text class="big mute" x="600" y="58" text-anchor="middle" data-s="1-2">8？9？</text>
<g data-s="=2">
<path class="arrow bad flow" d="M556 160 H 222" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="364" y="144" width="32" height="32"/>
<text class="sub bad" x="380" y="136" text-anchor="middle">8、9 的做法混在一起</text>
<text class="sub bad" x="380" y="196" text-anchor="middle">跑不動</text>
</g>
<g data-s="3">
<use class="local" xlink:href="#i-file" x="326" y="40" width="56" height="56" data-hl="3"/>
<text class="mono" x="354" y="112" text-anchor="middle">AGENTS.md</text>
<text class="sub" x="354" y="130" text-anchor="middle">Rhino 版本、GH1、語言</text>
<path class="arrow local flow" d="M386 70 C 470 70, 510 80, 554 96" marker-end="url(#a-arrow-local)"/>
</g>
<g data-s="4">
<path class="arrow ok flow" d="M556 160 H 222" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-ok" x="364" y="144" width="32" height="32"/>
<text class="sub ok" x="380" y="196" text-anchor="middle">照你的版本回答</text>
<text class="sub" x="380" y="262" text-anchor="middle">出錯時：錯誤原文＋版本一起貼</text>
</g>
</svg>
<ol class="anim-steps">
<li>AI 不會自己知道你用哪版 Rhino、GH、Script 語言，只能猜。</li>
<li>猜錯就把 8、9 的做法混在一起，在你的 Rhino 跑不動。</li>
<li>在 <code>AGENTS.md</code> 第一段寫 Rhino 版本、GH1、Script 語言。</li>
<li>AI 照你的版本回答；出錯時把錯誤原文和版本一起貼給它。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Rhino）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Rhino 操作：Help 選單點 About Rhinoceros 看版本號，再到 VS Code 的 AGENTS.md 第一段寫上環境">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-bar" x="0.5" y="30" width="719" height="22"/>
<rect class="v-code" x="12" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="62" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="112" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="162" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="212" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="262" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="312" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="362" y="37" width="34" height="8" rx="2"/>
<rect class="v-code" x="412" y="37" width="34" height="8" rx="2"/>
<rect class="v-row" x="462" y="32" width="40" height="18" data-hl="1"/>
<text class="m-t" x="470" y="45">Help</text>
<rect class="v-side" x="0.5" y="52" width="719" height="367"/>
<line x1="360" y1="56" x2="360" y2="415" style="stroke:#d0d0d0"/>
<line x1="4" y1="236" x2="716" y2="236" style="stroke:#d0d0d0"/>
<g data-s="2">
<rect class="m-box" x="30" y="110" width="270" height="200"/>
<rect class="v-bar" x="30" y="110" width="270" height="26"/>
<rect class="v-code" x="40" y="119" width="90" height="8" rx="2"/>
<text class="v-dim" x="282" y="128">✕</text>
<rect class="v-code2" x="50" y="152" width="48" height="48" rx="4"/>
<rect class="v-code" x="112" y="160" width="150" height="9" rx="2"/>
<rect class="v-code2" x="112" y="182" width="110" height="12" rx="2" data-hl="3"/>
<rect class="v-code" x="112" y="214" width="170" height="9" rx="2"/>
<rect class="v-code" x="112" y="232" width="130" height="9" rx="2"/>
<rect class="v-input" x="220" y="272" width="64" height="24" rx="2"/>
</g>
<g data-s="1-2">
<rect class="m-box" x="462" y="52" width="200" height="104"/>
<rect class="v-code" x="476" y="62" width="120" height="8" rx="2"/>
<rect class="v-code" x="476" y="80" width="90" height="8" rx="2"/>
<rect class="v-code" x="476" y="98" width="140" height="8" rx="2"/>
<rect class="v-code" x="476" y="116" width="100" height="8" rx="2"/>
<line class="m-sep" x1="466" y1="128" x2="658" y2="128"/>
<rect class="m-sel" x="463" y="134" width="198" height="20" data-s="=2"/>
<text class="m-t" x="476" y="148">About Rhinoceros</text>
</g>
<g data-s="4">
<rect class="v-frame" x="300" y="150" width="410" height="250" rx="4"/>
<rect class="v-bar" x="300" y="150" width="410" height="28"/>
<rect x="300" y="150" width="120" height="28" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="306" y="156" width="16" height="16"/>
<text x="326" y="168">AGENTS.md</text>
<rect class="v-row" x="336" y="186" width="360" height="20" data-hl="4"/>
<text class="v-dim" x="330" y="200" text-anchor="end">1</text>
<text x="342" y="200" style="fill:#1f1f1f">## 環境</text>
<text class="v-dim" x="330" y="222" text-anchor="end">2</text>
<text x="342" y="222" style="fill:#1f1f1f;font-size:11px">- Rhino 9（版本號照關於視窗抄）、Grasshopper 1（GH1）</text>
<text class="v-dim" x="330" y="244" text-anchor="end">3</text>
<text x="342" y="244" style="fill:#1f1f1f">- Script 元件用 Python 3</text>
<text class="v-dim" x="330" y="266" text-anchor="end">4</text>
<text x="342" y="266" style="fill:#1f1f1f">- 回答一律用繁體中文</text>
<line class="v-caret" x1="466" y1="256" x2="466" y2="270"/>
<text class="v-dim" x="330" y="288" text-anchor="end">5</text>
</g>
<g data-s="=1"><circle class="v-click" cx="482" cy="41" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="540" cy="144" r="14"/></g>
<g data-at="1:-48,-209 2:10,-106 3:-300,-60">
<path class="v-cursor" transform="translate(530,250)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 Rhino 點選單列的 <b>Help</b>（選單位置未驗證）。</li>
<li>點 <b>About Rhinoceros</b>，跳出關於視窗（未驗證）。</li>
<li>抄下關於視窗裡的版本號。</li>
<li>打開專案的 <code>AGENTS.md</code>，第一段 <b>## 環境</b> 寫上版本、GH1、語言。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>Rhino 關於視窗｜剛開啟｜框版本號</div>

AI 給的寫法在你的 Rhino 跑不動，或把 Rhino 8、Rhino 9、不同 Grasshopper 版本的做法混在一起。

## 原因

AI 不會自己知道你用哪一版 Rhino、哪一版 Grasshopper、Script 元件用哪種語言，只能猜；Rhino 9 和 8 本來就有不少差異 [RH1]。AI 也可能編出不存在的 API（程式提供的功能名稱）。

## 解法

1. 在 Rhino 點 **Help** > **About Rhinoceros**，跳出關於視窗（選單位置未驗證），抄下版本號（截圖 ①）。
2. 在規則檔（[AGENTS.md](ai-rules.md)）第一段寫上 Rhino 版本、GH1、Script 元件用的語言（範例如下）。
3. 照 AI 的寫法跑出錯誤時，把錯誤原文和 Rhino 版本一起貼回給它。
4. 錯誤原文怎麼複製，見 [元件變紅：錯誤在哪看、怎麼複製給 AI](../gh/gh-script-errors.md)。

```markdown
## 環境
- Rhino 9（版本號照關於視窗抄）、Grasshopper 1（GH1）
- Script 元件用 Python 3
- 回答一律用繁體中文
```

## 預防

升級 Rhino 後，順手改規則檔第一段的版本號。

## 來源

- [RH1] Rhino Developer Docs：What's new in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
