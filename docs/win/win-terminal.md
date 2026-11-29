---
slug: win-terminal
type: concept
title: 終端機有三種：PowerShell、cmd、Git Bash
area: win
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [V6]
priority: P1
related: [win-not-found, win-exec-policy, ai-shell]
---

# 終端機有三種：PowerShell、cmd、Git Bash

**終端機（打字下指令的視窗）在 Windows 上常見三種，指令寫法不完全通用；看提示字元就知道現在是哪一種。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="三種終端機：PowerShell、cmd、Git Bash，用提示字元分辨">
<rect class="zone" x="16" y="70" width="220" height="180" rx="6" data-hl="2"/>
<rect class="zone" x="250" y="70" width="220" height="180" rx="6" data-hl="3"/>
<rect class="zone" x="484" y="70" width="220" height="180" rx="6" data-hl="4-5"/>
<use class="local" xlink:href="#i-terminal" x="98" y="84" width="56" height="56"/>
<use class="local" xlink:href="#i-terminal" x="332" y="84" width="56" height="56"/>
<use class="local" xlink:href="#i-terminal" x="566" y="84" width="56" height="56"/>
<text x="126" y="164" text-anchor="middle">PowerShell</text>
<text x="360" y="164" text-anchor="middle">cmd</text>
<text x="594" y="164" text-anchor="middle">Git Bash</text>
<text class="mono local" x="126" y="196" text-anchor="middle" data-s="2">PS C:\Users\...&gt;</text>
<text class="mono local" x="360" y="196" text-anchor="middle" data-s="3">C:\Users\...&gt;</text>
<text class="mono local" x="594" y="196" text-anchor="middle" data-s="4">user@電腦 MINGW64 ~ $</text>
<text class="sub" x="126" y="228" text-anchor="middle" data-s="2">Windows 預設</text>
<text class="sub" x="360" y="228" text-anchor="middle" data-s="3">舊教學、.bat 檔</text>
<text class="sub" x="594" y="228" text-anchor="middle" data-s="4">裝 Git for Windows 才有</text>
<g data-s="5">
<use class="ai" xlink:href="#i-robot" x="396" y="8" width="44" height="44"/>
<text class="sub" x="446" y="36">AI 給的 bash 指令</text>
<path class="arrow ok flow" d="M572 32 C 610 32, 622 44, 622 66" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-ok" x="660" y="78" width="32" height="32"/>
</g>
</svg>
<ol class="anim-steps">
<li>終端機是打字下指令的視窗，Windows 上常見三種。</li>
<li>提示字元開頭是 <code>PS</code>：PowerShell，Windows 的預設。</li>
<li>只有路徑加 <code>&gt;</code>：cmd（命令提示字元）。</li>
<li>有 <code>MINGW64</code> 加 <code>$</code>：Git Bash，裝 Git 才有。</li>
<li>AI 給的 bash 指令，貼進 Git Bash 跑。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 終端機面板：從加號旁的下拉選單改開 Git Bash">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-bar" x="46.5" y="30" width="673" height="30"/>
<rect x="46.5" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="54" y="37" width="16" height="16"/>
<rect class="v-code" x="76" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="70" y="80" width="140" height="9" rx="2"/>
<rect class="v-code" x="70" y="100" width="300" height="9" rx="2"/>
<rect class="v-code" x="90" y="120" width="240" height="9" rx="2"/>
<rect class="v-code" x="90" y="140" width="320" height="9" rx="2"/>
<rect class="v-code2" x="70" y="170" width="110" height="9" rx="2"/>
<rect class="v-code" x="90" y="190" width="260" height="9" rx="2"/>
<rect class="v-bar" x="46.5" y="222" width="673" height="28"/>
<rect class="v-code" x="60" y="232" width="60" height="8" rx="2"/>
<rect x="56" y="247" width="68" height="2" style="fill:#005fb8"/>
<text x="596" y="241" style="font-size:15px;fill:#3b3b3b">+</text>
<rect class="v-row" x="606" y="226" width="20" height="20" rx="3" data-hl="2"/>
<text x="616" y="240" text-anchor="middle" style="fill:#3b3b3b">⌄</text>
<use class="v-icon" xlink:href="#i-trash" x="640" y="228" width="16" height="16"/>
<rect class="t-bg" x="46.5" y="250" width="673" height="146"/>
<rect class="v-row" x="54" y="261" width="126" height="19" style="fill:none" data-hl="1"/>
<text class="t" x="60" y="274" data-s="1-4">PS C:\Users\...&gt;</text>
<rect class="t-caret" x="172" y="263" width="7" height="14" data-s="1-4"/>
<text class="t-ok" x="60" y="274" data-s="5">user@電腦 MINGW64 ~</text>
<text class="t" x="60" y="294" data-s="5">$</text>
<rect class="t-caret" x="74" y="283" width="7" height="14" data-s="5"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<g data-s="3-4">
<rect class="m-box" x="470" y="250" width="160" height="74" rx="4"/>
<rect class="m-sel" x="471" y="302" width="158" height="20" data-s="=4"/>
<text class="m-t" x="484" y="270">PowerShell</text>
<text class="m-t" x="484" y="292">Command Prompt</text>
<text class="m-t" x="484" y="316">Git Bash</text>
</g>
<g data-s="=2"><circle class="v-click" cx="616" cy="236" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="520" cy="312" r="12"/></g>
<g data-at="1:-320,-22 2:96,-76 3:96,-76">
<path class="v-cursor" transform="translate(520,312)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>終端機面板預設是 PowerShell，提示字元開頭是 <code>PS</code>。</li>
<li>點面板右上 <b>+</b> 旁的下拉箭頭。</li>
<li>選單列出 <b>PowerShell</b>、<b>Command Prompt</b>、<b>Git Bash</b>。</li>
<li>點 <b>Git Bash</b>，切換成 Git Bash。</li>
<li>提示字元變成 <code>MINGW64</code> 加 <code>$</code>：bash 指令在這裡跑。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>VS Code 終端機｜「+」旁的下拉選單展開｜框 PowerShell、Command Prompt、Git Bash 三項</div>

<div class="shot-todo"><b>②</b>PowerShell 與 cmd 並排｜剛開啟｜框提示字元 <code>PS C:\&gt;</code> 與 <code>C:\&gt;</code></div>

## 說明

| 提示字元長這樣 | 是哪一種 | 什麼時候會碰到 |
|---|---|---|
| `PS C:\Users\...>` | PowerShell | Windows 與 VS Code 的預設終端機 |
| `C:\Users\...>` | cmd（命令提示字元） | 舊教學、`.bat` 檔 |
| `user@電腦 MINGW64 ~` 加 `$` | Git Bash | 裝 Git for Windows 才有；AI 給的 bash 指令在這裡跑 |

網路上或 AI 給的指令，先看它是寫給哪一種的再貼。在 VS Code 裡，用終端機面板右上「+」旁的下拉選單切換（按 `Ctrl+Shift+P` 打 Terminal: Select Default Profile 可改預設）。

## 常見狀況

- [打指令說找不到：git、python、pip、claude、uv](win-not-found.md)
- [running scripts is disabled](win-exec-policy.md)
- [AI 給 bash 指令，我的終端機是 PowerShell](../ai/ai-shell.md)

## 來源

- [V6] VS Code：Terminal Profiles — <https://code.visualstudio.com/docs/terminal/profiles>（官方）
