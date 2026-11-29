---
slug: git-ignore
type: concept
title: .gitignore：什麼進 Git、什麼不進
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G3, G21, W10, A7, L1]
priority: P1
related: [git-still-tracked, git-secret, git-too-large, proj-layout]
---

# .gitignore：什麼進 Git、什麼不進

**`.gitignore` 是「不要追蹤」的清單：重跑就能產生的、只有你這台電腦用得到的、密鑰，都寫進去。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label=".gitignore 像一道門：程式碼與文件進 Git，環境、產出、個人設定、密鑰、大檔留在外面">
<rect class="zone" x="16" y="40" width="250" height="230" rx="6"/>
<text x="141" y="30" text-anchor="middle">專案資料夾</text>
<rect class="zone" x="454" y="40" width="250" height="230" rx="6" data-hl="2"/>
<text x="579" y="30" text-anchor="middle">Git 追蹤</text>
<rect class="box" x="296" y="70" width="128" height="170" rx="6"/>
<use xlink:href="#i-list" x="336" y="88" width="48" height="48"/>
<text class="mono" x="360" y="166" text-anchor="middle">.gitignore</text>
<text class="sub" x="360" y="188" text-anchor="middle">不要追蹤</text>
<text class="sub bad" x="360" y="226" text-anchor="middle" data-s="=3">重跑就能產生</text>
<text class="sub bad" x="360" y="226" text-anchor="middle" data-s="=4">只有這台電腦用</text>
<text class="sub bad" x="360" y="226" text-anchor="middle" data-s="5">大檔放雲端硬碟</text>
<g data-s="2">
<path class="arrow ok" d="M272 58 H 448" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="360" y="50" text-anchor="middle">進 Git</text>
</g>
<g class="mute">
<use xlink:href="#i-folder" x="36" y="56" width="40" height="40" data-hl="3"/>
<text class="sub" x="56" y="110" text-anchor="middle">.venv/</text>
<use xlink:href="#i-folder" x="110" y="56" width="40" height="40" data-hl="3"/>
<text class="sub" x="130" y="110" text-anchor="middle">outputs/</text>
<use xlink:href="#i-key" x="184" y="56" width="40" height="40" data-hl="4"/>
<text class="sub" x="204" y="110" text-anchor="middle">.env</text>
<use xlink:href="#i-cube" x="36" y="126" width="40" height="40" data-hl="5"/>
<text class="sub" x="56" y="180" text-anchor="middle">*.3dm</text>
<use xlink:href="#i-gear" x="110" y="126" width="40" height="40" data-hl="4"/>
<text class="sub" x="130" y="180" text-anchor="middle">個人設定</text>
</g>
<g class="bad">
<use xlink:href="#i-no" x="64" y="48" width="22" height="22" data-s="3"/>
<use xlink:href="#i-no" x="138" y="48" width="22" height="22" data-s="3"/>
<use xlink:href="#i-no" x="212" y="48" width="22" height="22" data-s="4"/>
<use xlink:href="#i-no" x="138" y="118" width="22" height="22" data-s="4"/>
<use xlink:href="#i-no" x="64" y="118" width="22" height="22" data-s="5"/>
</g>
<g class="local" data-at="1:-306,60">
<use xlink:href="#i-py" x="490" y="66" width="40" height="40"/>
<text class="sub" x="510" y="120" text-anchor="middle">程式碼</text>
</g>
<g class="local" data-at="1:-564,130">
<use xlink:href="#i-file-gh" x="600" y="66" width="40" height="40"/>
<text class="sub" x="620" y="120" text-anchor="middle">.gh</text>
</g>
<g class="local" data-at="1:-380,30">
<use xlink:href="#i-file" x="490" y="166" width="40" height="40"/>
<text class="sub" x="510" y="220" text-anchor="middle">AGENTS.md</text>
</g>
<g class="local" data-at="1:-416,30">
<use xlink:href="#i-file" x="600" y="166" width="40" height="40"/>
<text class="sub" x="620" y="220" text-anchor="middle">uv.lock</text>
</g>
</svg>
<ol class="anim-steps">
<li>專案資料夾裡什麼都有：程式碼、環境、產出、設定、密鑰。</li>
<li>程式碼、<code>.gh</code>、<code>AGENTS.md</code>、lock 檔進 Git。</li>
<li>重跑就能產生的 <code>.venv/</code>、<code>outputs/</code> 寫進 <code>.gitignore</code>。</li>
<li>只有你這台電腦用得到的個人設定、密鑰 <code>.env</code> 也寫進去。</li>
<li>大檔 <code>.3dm</code> 不進 Git：放雲端硬碟，README 寫連結。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：新增 .gitignore、寫規則、存檔後，變更清單只剩要進 Git 的檔">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<rect class="v-row" x="5" y="38" width="36" height="32" rx="4" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="138" width="36" height="38" rx="4" data-hl="1"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8" data-at="2:0,-98 3:0,-98 4:0,-98"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<g data-s="=1">
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="143" y="110" width="60" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<rect class="v-code" x="72" y="146" width="70" height="8" rx="2"/>
<rect class="v-row" x="50" y="160" width="246" height="88" data-hl="1"/>
<use class="v-icon" xlink:href="#i-key" x="66" y="162" width="17" height="17"/><text x="88" y="175">.env</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="184" width="17" height="17"/><text x="88" y="197">.venv/…</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="206" width="17" height="17"/><text x="88" y="219">.venv/…</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="228" width="17" height="17"/><text x="88" y="241">outputs/…</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="250" width="17" height="17"/><text x="88" y="263">AGENTS.md</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="272" width="17" height="17"/><text x="88" y="285">uv.lock</text>
</g>
<g data-s="2-4">
<rect class="v-code" x="60" y="44" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="66" y="66" width="17" height="17"/><text x="88" y="79">.venv</text>
<use class="v-icon" xlink:href="#i-folder" x="66" y="88" width="17" height="17"/><text x="88" y="101">outputs</text>
<use class="v-icon" xlink:href="#i-key" x="66" y="110" width="17" height="17"/><text x="88" y="123">.env</text>
<rect class="v-row" x="50" y="130" width="246" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="132" width="17" height="17"/><text x="88" y="145">.gitignore</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="154" width="17" height="17"/><text x="88" y="167">AGENTS.md</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="176" width="17" height="17"/><text x="88" y="189">uv.lock</text>
</g>
<g data-s="5">
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="143" y="110" width="60" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<rect class="v-code" x="72" y="146" width="70" height="8" rx="2"/>
<rect class="v-row" x="50" y="160" width="246" height="66" data-hl="5"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/><text x="88" y="175">.gitignore</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="184" width="17" height="17"/><text x="88" y="197">AGENTS.md</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="206" width="17" height="17"/><text x="88" y="219">uv.lock</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<g data-s="2">
<rect x="300" y="30" width="130" height="30" style="fill:#ffffff" data-hl="4"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">.gitignore</text>
<text class="v-dim" x="412" y="50" data-s="=3">●</text>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text>
</g>
<g data-s="3">
<text x="336" y="88" style="fill:#4b7a57"># Python</text>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text><text x="336" y="108">.venv/</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><text x="336" y="128">__pycache__/</text>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><text x="336" y="168" style="fill:#4b7a57"># 產出</text>
<text class="v-dim" x="322" y="188" text-anchor="end">6</text><text x="336" y="188">outputs/</text>
<text class="v-dim" x="322" y="208" text-anchor="end">7</text>
<text class="v-dim" x="322" y="228" text-anchor="end">8</text><text x="336" y="228" style="fill:#4b7a57"># 密鑰</text>
<text class="v-dim" x="322" y="248" text-anchor="end">9</text><text x="336" y="248">.env</text>
</g>
<line class="v-caret" x1="364" y1="236" x2="364" y2="252" data-s="=3"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="23" cy="54" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="420" cy="150" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-at="2:0,-103 3:397,-7 4:357,-111">
<path class="v-cursor" transform="translate(23,157)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點 <b>Source Control</b>：<code>.venv</code>、<code>.env</code> 這些檔也列在變更清單。</li>
<li>點 Explorer，在 repo 根目錄新增 <code>.gitignore</code>。</li>
<li>一行一條規則，例如 <code>.venv/</code>、<code>outputs/</code>、<code>.env</code>。</li>
<li>存檔。別用 PowerShell 的 <code>echo</code> 寫入，可能存成 UTF-16 而失效。</li>
<li>回 <b>Source Control</b>：被擋的檔不再列在變更清單。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>VS Code Explorer＋Source Control｜已忽略 .venv｜框 .gitignore 內容與變更清單</div>

## 說明

| 進 Git | 不進 Git（寫進 `.gitignore`） |
|---|---|
| 程式碼 `.cs`、`.py`，以及 `.gh` | 環境資料夾 `.venv/`、`__pycache__/` |
| 文件、規則檔 `AGENTS.md` | 建置輸出 `bin/`、`obj/` |
| lock 檔，例如 `uv.lock` [W10] | 產出 `outputs/`、Rhino／GH 備份檔 |
| — | 個人設定 `.claude/settings.local.json` [A7]、密鑰 `.env` |
| — | 大檔 `.3dm`（放雲端硬碟，README 寫連結）[L1] |

```gitignore
# 建置輸出
bin/
obj/

# Python
.venv/
__pycache__/

# Rhino / Grasshopper 備份與暫存
*.3dmbak
*.rhl
*.gh.bak
*.ghx.bak

# AI 工具的個人設定
.claude/settings.local.json

# 產出
outputs/

# 大檔：放雲端硬碟，README 寫連結
*.3dm

# 密鑰
.env
```

在 VS Code 新增 repo 根目錄的 `.gitignore`，一行一條規則，存檔後被擋的檔就不再列在變更清單。別用 PowerShell 的 `echo` 寫入，可能存成 UTF-16 而失效 [L1]。查某檔被哪行擋住：`git check-ignore -v 檔名`。

## 常見狀況

- [寫進 .gitignore 了，檔案還在變更清單](git-still-tracked.md)
- [密鑰進了 commit 或對話：GH013](git-secret.md)
- [push 被擋：檔案太大（.3dm、影片放哪）](git-too-large.md)
- [專案資料夾樣板：README 給人、AGENTS.md 給 AI](../proj/proj-layout.md)

## 來源

- [G3] Git：gitignore — <https://git-scm.com/docs/gitignore>（官方）
- [G21] GitHub：gitignore 範本集 — <https://github.com/github/gitignore>（官方）
- [W10] uv：Working on projects — <https://docs.astral.sh/uv/guides/projects>（官方）
- [A7] Claude Code：Permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
