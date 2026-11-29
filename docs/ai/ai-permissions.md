---
slug: ai-permissions
type: concept
title: 權限模式與 Plan 模式（Shift+Tab）
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A1, A4, A13, A16]
priority: P1
related: [ai-auto-acted, ai-rules-ignored, git-undo]
---

# 權限模式與 Plan 模式（Shift+Tab）

**權限模式決定 AI 動手前問不問你；Claude Code 按 Shift+Tab 切換。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="權限模式：AI 動手前經過一道關卡，依模式決定問不問你；Shift+Tab 輪流切換模式">
<use class="ai" xlink:href="#i-robot" x="30" y="70" width="72" height="72"/>
<text x="66" y="165" text-anchor="middle">AI</text>
<rect class="zone" x="220" y="40" width="260" height="170" rx="6" data-hl="2-4"/>
<text x="350" y="30" text-anchor="middle">動手前</text>
<use class="local" xlink:href="#i-folder" x="590" y="70" width="72" height="72"/>
<text x="626" y="165" text-anchor="middle">專案檔案</text>
<path class="arrow" d="M108 106 H 214" marker-end="url(#a-arrow)"/>
<path class="arrow" d="M486 106 H 584" marker-end="url(#a-arrow)"/>
<use class="bad" xlink:href="#i-no" x="515" y="89" width="34" height="34" data-s="=4"/>
<use class="local" xlink:href="#i-lock" x="642" y="42" width="36" height="36" data-s="=4"/>
<text class="big" x="350" y="132" text-anchor="middle" data-s="=1">問不問你？</text>
<g data-s="=2">
<use class="ai" xlink:href="#i-robot" x="314" y="52" width="72" height="72"/>
<text class="sub" x="350" y="150" text-anchor="middle">審查模型先看，多數不問</text>
<text class="mono" x="350" y="182" text-anchor="middle">auto mode on</text>
</g>
<g data-s="=3">
<use class="local" xlink:href="#i-user" x="314" y="52" width="72" height="72"/>
<text class="sub" x="350" y="150" text-anchor="middle">每一步都先問你</text>
<text class="mono" x="350" y="182" text-anchor="middle">manual mode on</text>
</g>
<g data-s="=4">
<use class="local" xlink:href="#i-list" x="314" y="52" width="72" height="72"/>
<text class="sub" x="350" y="150" text-anchor="middle">只讀檔、寫計畫</text>
<text class="mono" x="350" y="182" text-anchor="middle">plan mode on</text>
</g>
<text class="big" x="350" y="132" text-anchor="middle" data-s="5">依模式決定</text>
<text class="sub" x="16" y="259" data-hl="5">Shift+Tab</text>
<rect class="box" x="100" y="236" width="96" height="36" rx="18" data-hl="2"/>
<text class="sub" x="148" y="259" text-anchor="middle">auto</text>
<path class="thin" d="M198 254 H 216" marker-end="url(#a-arrow-mute)"/>
<rect class="box" x="220" y="236" width="96" height="36" rx="18" data-hl="3"/>
<text class="sub" x="268" y="259" text-anchor="middle">manual</text>
<path class="thin" d="M318 254 H 336" marker-end="url(#a-arrow-mute)"/>
<rect class="box" x="340" y="236" width="96" height="36" rx="18"/>
<text class="sub" x="388" y="259" text-anchor="middle">accept edits</text>
<path class="thin" d="M438 254 H 456" marker-end="url(#a-arrow-mute)"/>
<rect class="box" x="460" y="236" width="96" height="36" rx="18" data-hl="4"/>
<text class="sub" x="508" y="259" text-anchor="middle">plan</text>
<path class="thin" d="M558 254 H 576" marker-end="url(#a-arrow-mute)"/>
<rect class="zone" x="580" y="236" width="96" height="36" rx="18"/>
<text class="sub" x="628" y="259" text-anchor="middle">bypass</text>
</svg>
<ol class="anim-steps">
<li>AI 要改檔、跑指令之前，會先經過一道關卡。</li>
<li><code>auto mode on</code>（預設）：審查模型先看過，多數不問你。</li>
<li><code>manual mode on</code>：改檔、跑指令前都先問你。</li>
<li><code>plan mode on</code>：只讀檔、寫計畫，核准前不改原始檔。</li>
<li>按 <b>Shift+Tab</b> 照順序輪流切；bypass 要先啟用才會出現。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Claude Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機裡的 Claude Code：按 Shift+Tab，輸入框下方的模式文字依序改變；plan 模式寫完計畫後列出核准選項">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<rect x="20" y="50" width="10" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="40" y="50" width="320" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="70" width="460" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="90" width="260" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="20" y="114" width="10" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="40" y="114" width="380" height="9" rx="2" style="fill:#3a3a3a"/>
<g data-s="5">
<rect class="cc-box" x="16" y="140" width="688" height="156" rx="6" data-hl="5"/>
<rect x="32" y="158" width="240" height="9" rx="2" style="fill:#5a5a5a"/>
<rect x="32" y="178" width="420" height="9" rx="2" style="fill:#3a3a3a"/>
<rect x="32" y="196" width="360" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="cc-accent" x="32" y="234">❯</text>
<text class="t" x="50" y="234">Yes, and use auto mode</text>
<text class="t" x="50" y="256">Yes, manually approve edits</text>
<text class="t" x="50" y="278">No, keep planning</text>
</g>
<rect class="cc-box-dim" x="16" y="312" width="688" height="36" rx="6"/>
<text class="t" x="30" y="335">&gt;</text>
<rect class="t-caret" x="44" y="324" width="7" height="15"/>
<rect class="cc-box-dim" x="12" y="357" width="160" height="22" rx="3" data-s="1-4" data-hl="1-4"/>
<text class="t-dim" x="20" y="372" data-s="=1">auto mode on</text>
<text class="cc-accent" x="20" y="372" data-s="=2">manual mode on</text>
<text class="cc-accent" x="20" y="372" data-s="=3">accept edits on</text>
<text class="cc-accent" x="20" y="372" data-s="4">plan mode on</text>
<g data-s="2-4">
<rect x="566" y="360" width="64" height="26" rx="4" style="fill:#2a2a2a;stroke:#767676"/>
<text class="t" x="598" y="378" text-anchor="middle">Shift</text>
<text class="t" x="638" y="378" text-anchor="middle">+</text>
<rect x="646" y="360" width="52" height="26" rx="4" style="fill:#2a2a2a;stroke:#767676"/>
<text class="t" x="672" y="378" text-anchor="middle">Tab</text>
</g>
<g data-s="=1"><circle class="v-click" cx="200" cy="330" r="14"/></g>
<g data-at="1:-15,102 2:-33,140 3:-33,140 4:-33,140">
<path class="v-cursor" transform="translate(215,228)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點進輸入框；下方顯示 <code>auto mode on</code>（預設）。</li>
<li>按 <b>Shift+Tab</b>：變成 <code>manual mode on</code>，改檔、跑指令前都問。</li>
<li>再按一次：<code>accept edits on</code>，改檔不問，跑指令會問。</li>
<li>再按一次：<code>plan mode on</code>，只讀檔、寫計畫。</li>
<li>計畫寫完會列出核准選項，例如 <b>Yes, and use auto mode</b>。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Claude Code 底部模式列｜各模式拼成一列｜框模式名稱</div>

<div class="shot-todo"><b>②</b>plan 模式產出的計畫｜等待核准｜框核准選項</div>

## 說明

| 輸入框下方顯示 | 模式（設定名） | 動手前 | 適合 |
|---|---|---|---|
| `auto mode on` | auto | 背景的審查模型（代你把關的 AI）先看過，多數不問你 | 預設；一般工作 |
| `manual mode on` | default | 改檔、跑指令前都問 | 想每一步自己看 |
| `accept edits on` | acceptEdits | 改檔不問，跑指令會問 | 只改文件 |
| `plan mode on` | plan | 只讀檔、寫計畫，核准前不改原始檔 | 大改動前先討論 |
| `bypass permissions on` | bypassPermissions | 幾乎不問（刪關鍵路徑仍會問）[A4] | 要先啟用才會出現；只限隔離環境，新手不要開 [A1] |

v2.1.283 起，終端機與 VS Code 的 session（一次對話）預設 auto，原生 Windows 要 v2.1.233 以上 [A1]。Shift+Tab 照上表順序輪流切 [A1]。

| plan 寫完計畫後的選項 [A1] | 意思 |
|---|---|
| **Yes, and use auto mode** | 核准，接著用 auto 做 |
| **Yes, manually approve edits** | 核准，每次改檔都問你 |
| **No, keep planning** | 不核准，告訴它要改哪裡 |

```powershell
# 從 plan 模式開始（plan 可換成 default、acceptEdits、auto）
claude --permission-mode plan
```

| 工具對照 | 在哪裡切 | 會先問的模式 | 少問的模式 |
|---|---|---|---|
| Claude Code | 輸入框下方，按 Shift+Tab | default（Manual） | auto、bypassPermissions |
| Codex | 輸入 `/permissions`（未驗證） | 預設 on-request：越出工作區或連網才問 [A13] | Full access（未驗證；新手不要開） |
| Copilot（VS Code） | Chat 輸入框旁的權限選單（未驗證） | Manual，但不是每次改檔都問 [A16] | Allow all、Autopilot（未驗證） |

## 常見狀況

- [它沒問就動手，或每一步都要我按允許](ai-auto-acted.md)
- [AI 不照規則做（含聊太久、deny）](ai-rules-ignored.md)
- [改壞了想回到之前（自己改的、AI 改的）](../git/git-undo.md)

## 來源

- [A1] Claude Code Docs：Permission modes — <https://code.claude.com/docs/en/permission-modes>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A13] OpenAI Codex：Sandboxing、Permission modes — <https://developers.openai.com/codex/permission-modes>（官方）
- [A16] VS Code：Agent approvals — <https://code.visualstudio.com/docs/agents/run/approvals>（官方）
