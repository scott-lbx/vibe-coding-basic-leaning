---
slug: ai-rules-ignored
type: problem
title: AI 不照規則做（含聊太久、deny）
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A3, A4, A5, A7, A10, A11]
priority: P1
related: [ai-rules, ai-permissions, git-secret]
---

# AI 不照規則做（含聊太久、deny）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="規則傳到 AI 的三條路：規則檔可能沒被讀、對話裡的規則壓縮後不見、deny 規則每次都擋；修好後都變綠">
<rect class="zone" x="16" y="40" width="200" height="220" rx="6"/>
<text x="116" y="30" text-anchor="middle">規則來源</text>
<use class="local" xlink:href="#i-file" x="28" y="56" width="48" height="48"/>
<text class="mono" x="84" y="85">AGENTS.md</text>
<use class="local" xlink:href="#i-chat" x="28" y="126" width="48" height="48"/>
<text x="84" y="156">對話裡講的</text>
<use class="ok" xlink:href="#i-lock" x="28" y="196" width="48" height="48" data-hl="6"/>
<text x="84" y="226">deny 規則</text>
<g data-s="=3">
<text class="sub" x="84" y="104">只是建議</text>
<text class="sub" x="84" y="174">只是建議</text>
</g>
<path class="thin" d="M222 80 C 400 80, 440 140, 552 145" marker-end="url(#a-arrow-mute)"/>
<path class="thin" d="M222 150 H 552" marker-end="url(#a-arrow-mute)"/>
<path class="thin" d="M222 220 C 400 220, 440 160, 552 155" marker-end="url(#a-arrow-mute)"/>
<path class="arrow bad flow" d="M222 80 C 400 80, 440 140, 552 145" marker-end="url(#a-arrow-bad)" data-s="1-3"/>
<path class="arrow ok flow" d="M222 80 C 400 80, 440 140, 552 145" marker-end="url(#a-arrow-ok)" data-s="4"/>
<path class="arrow bad flow" d="M222 150 H 552" marker-end="url(#a-arrow-bad)" data-s="2-4"/>
<path class="arrow ok flow" d="M222 150 H 552" marker-end="url(#a-arrow-ok)" data-s="5"/>
<path class="arrow ok flow" d="M222 220 C 400 220, 440 160, 552 155" marker-end="url(#a-arrow-ok)" data-s="3"/>
<use class="ai" xlink:href="#i-robot" x="560" y="114" width="72" height="72"/>
<text x="596" y="206" text-anchor="middle">AI</text>
<g data-s="=1">
<use class="bad" xlink:href="#i-no" x="396" y="95" width="32" height="32"/>
<text class="sub bad" x="412" y="70" text-anchor="middle">有 CLAUDE.md 就不讀</text>
</g>
<g data-s="2-4">
<use class="bad" xlink:href="#i-no" x="371" y="134" width="32" height="32"/>
<text class="sub bad" x="300" y="140" text-anchor="middle">壓縮後不見</text>
</g>
<text class="sub ok" x="300" y="242" text-anchor="middle" data-s="3">每次都擋</text>
<g data-s="4">
<use class="ok" xlink:href="#i-search" x="396" y="95" width="32" height="32"/>
<text class="sub ok" x="412" y="70" text-anchor="middle">/context all 確認</text>
</g>
<text class="sub ok" x="300" y="140" text-anchor="middle" data-s="5">寫進規則檔</text>
<text class="sub ok" x="596" y="230" text-anchor="middle" data-s="6">auto 模式也擋</text>
</svg>
<ol class="anim-steps">
<li>有 CLAUDE.md 時不讀 AGENTS.md：規則檔根本沒被讀到。</li>
<li>聊太久被壓縮（compact），只在對話裡講過的規則會不見。</li>
<li>規則檔只是建議；只有 deny 規則每次都會擋。</li>
<li>輸入 <code>/context all</code>，確認規則檔有被讀到。</li>
<li>對話裡講過的規則寫進規則檔；換不相干的工作就 <code>/clear</code>。</li>
<li>一定不能發生的事寫成 deny 規則，auto 模式也一樣擋。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：終端機的 Claude Code 輸入 /context all 看 Memory files，編輯 .claude/settings.json 的 deny，再用 /permissions 確認">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="300" y="11" width="120" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon-on" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-box" x="11" y="134" width="24" height="24"/>
<rect class="v-bar" x="46.5" y="30" width="673" height="30"/>
<rect x="46.5" y="30" width="150" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="54" y="37" width="16" height="16"/>
<rect class="v-code" x="76" y="41" width="80" height="9" rx="2" data-s="1-2"/>
<text x="76" y="50" data-s="3">settings.json</text>
<text class="v-dim" x="82" y="92" text-anchor="end">1</text>
<text class="v-dim" x="82" y="112" text-anchor="end">2</text>
<text class="v-dim" x="82" y="132" text-anchor="end">3</text>
<text class="v-dim" x="82" y="152" text-anchor="end">4</text>
<text class="v-dim" x="82" y="172" text-anchor="end">5</text>
<text class="v-dim" x="82" y="192" text-anchor="end">6</text>
<g data-s="1-2">
<rect class="v-code2" x="96" y="84" width="90" height="9" rx="2"/>
<rect class="v-code" x="96" y="104" width="300" height="9" rx="2"/>
<rect class="v-code" x="96" y="124" width="240" height="9" rx="2"/>
<rect class="v-code" x="96" y="144" width="360" height="9" rx="2"/>
<rect class="v-code" x="96" y="164" width="200" height="9" rx="2"/>
</g>
<g data-s="3">
<rect class="v-row" x="90" y="139" width="520" height="20" data-hl="4"/>
<text x="96" y="92" style="font-family:Consolas,monospace;fill:#1f1f1f">{</text>
<text x="110" y="112" style="font-family:Consolas,monospace;fill:#1f1f1f">"permissions": {</text>
<text x="124" y="132" style="font-family:Consolas,monospace;fill:#1f1f1f">"ask": ["Bash(git push *)"],</text>
<text x="124" y="152" style="font-family:Consolas,monospace;fill:#1f1f1f">"deny": ["Read(./.env)", "Read(./.env.local)", "Read(./secrets/**)"]</text>
<text x="110" y="172" style="font-family:Consolas,monospace;fill:#1f1f1f">}</text>
<text x="96" y="192" style="font-family:Consolas,monospace;fill:#1f1f1f">}</text>
</g>
<rect class="v-bar" x="46.5" y="216" width="673" height="24"/>
<rect class="v-code" x="62" y="224" width="60" height="9" rx="2"/>
<rect class="t-bg" x="46.5" y="240" width="673" height="156"/>
<g data-s="1-2">
<text class="t-prompt" x="60" y="262">&gt;</text>
<text class="t" x="74" y="262">/context all</text>
</g>
<g data-s="=2">
<rect class="cc-box-dim" x="54" y="274" width="300" height="70" rx="3" data-hl="2"/>
<text class="t" x="64" y="292">Memory files</text>
<text class="t-dim" x="72" y="314">└</text>
<rect x="88" y="306" width="200" height="9" rx="2" style="fill:#3a3a3a"/>
<text class="t-dim" x="72" y="334">└</text>
<rect x="88" y="326" width="160" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="3-4">
<text class="t-prompt" x="60" y="262">&gt;</text>
<rect class="t-caret" x="74" y="251" width="7" height="15"/>
</g>
<g data-s="5">
<text class="t-prompt" x="60" y="262">&gt;</text>
<text class="t" x="74" y="262">/permissions</text>
</g>
<g data-s="6">
<rect x="64" y="276" width="140" height="9" rx="2" style="fill:#5a5a5a"/>
<rect class="cc-box" x="54" y="290" width="240" height="66" rx="3" data-hl="6"/>
<text class="t" x="66" y="308">Read(./.env)</text>
<text class="t" x="66" y="328">Read(./.env.local)</text>
<text class="t" x="66" y="348">Read(./secrets/**)</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="300" cy="262" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="120" cy="45" r="14"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="262" r="14"/></g>
<g data-at="1:0,-60 2:-140,-38 3:-180,-277 4:310,-176 5:0,-60">
<path class="v-cursor" transform="translate(300,322)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在下方終端機的 Claude Code 輸入 <code>/context all</code>。</li>
<li>看 <b>Memory files</b> 底下有沒有你的規則檔；沒有就是沒讀到。</li>
<li>打開專案的 <code>.claude/settings.json</code>。</li>
<li>在 <code>deny</code> 寫禁止清單，例如 <code>Read(./.env)</code>；<code>ask</code> 是先問你。</li>
<li>存檔後開新 session，輸入 <code>/permissions</code>。</li>
<li>確認 deny 規則有列出來。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>/context｜輸入 <code>/context all</code> 後｜框 Memory files 段</div>

<div class="shot-todo"><b>②</b>settings.json｜範例內容｜框 permissions.deny</div>

規則檔明明寫了，AI 還是照自己的做法；或聊了很久之後，前面講好的規矩不見了。

## 原因

最常見是檔沒被讀：有 CLAUDE.md 或 CLAUDE.local.md 時 Claude Code 就不讀 AGENTS.md，而 AGENTS.local.md、AGENTS.override.md、`.agents/` 資料夾一律不讀 [A3]。其次是聊太久，對話被壓縮（compact，自動摘要舊對話）後，只在對話裡講過的規則會不見 [A3][A5]；而且規則檔本來就只是建議，只有 deny 規則（禁止清單）每次都會擋，auto 模式也一樣 [A4]。

## 解法

1. 輸入 `/context all`，看 **Memory files** 底下有沒有你的規則檔；沒有就是沒讀到，照 [規則檔](ai-rules.md) 建 CLAUDE.md 並寫一行 `@AGENTS.md` [A3]。
2. 只在對話裡講過的規則寫進規則檔；換不相干的工作就 `/clear` 開新對話，要壓縮時用 `/compact` 加上要保留的重點 [A5]。
3. 一定不能發生的事，寫成專案 `.claude/settings.json` 裡的 deny 規則（範例如下，`ask` 是執行前先問你）[A4][A7]。
4. 存檔後開新 session，輸入 `/permissions`，確認 deny 規則有列出來 [A10]。

```text
/context all
/compact 保留 Rhino 版本與註解語言的規則
```

```json
{
  "permissions": {
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./.env.local)", "Read(./secrets/**)"]
  }
}
```

這只是範例，照你的專案改。沒裝 Git for Windows 時 Claude Code 改用 PowerShell 跑指令，`git push` 要另寫成 `PowerShell(git push *)` 才會先問（未驗證）[A7]。

## 預防

規則檔保持短，每份約 200 行內 [A3]。

## 來源

- [A3] Claude Code Docs：How Claude remembers your project — <https://code.claude.com/docs/en/memory>（官方）
- [A4] Claude Code Docs：Best practices — <https://code.claude.com/docs/en/best-practices>（官方）
- [A5] Claude Code Docs：Context window — <https://code.claude.com/docs/en/context-window>（官方）
- [A7] Claude Code Docs：Configure permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
- [A11] Claude Code Docs：Debug your configuration — <https://code.claude.com/docs/en/debug-your-config>（官方）
