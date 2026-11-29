---
slug: git-commit
type: concept
title: "存成一版（add、commit）"
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-28
sources: [L1, V2]
priority: P1
related: [git-what, git-publish, git-undo, git-who]
---

# 存成一版（add、commit）
**commit 是整個專案的一張快照，附一句說明、作者與時間；歷史就是一串 commit。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="commit 流程：改檔、放進準備區、拍快照、接到歷史">
<rect class="zone" x="16" y="40" width="210" height="190" rx="6"/>
<text x="121" y="30" text-anchor="middle">工作資料夾</text>
<text class="sub" x="121" y="252" text-anchor="middle">Changes：改過還沒存的檔</text>
<rect class="zone" x="250" y="40" width="190" height="190" rx="6" data-hl="2"/>
<text x="345" y="30" text-anchor="middle">準備區</text>
<text class="sub" x="345" y="252" text-anchor="middle">Staged：這次要存的檔</text>
<rect class="zone" x="464" y="40" width="240" height="190" rx="6" data-hl="4"/>
<text x="584" y="30" text-anchor="middle">歷史</text>
<text class="sub" x="584" y="252" text-anchor="middle">Graph：一串 commit</text>
<g class="local">
<use xlink:href="#i-file" x="40" y="80" width="56" height="56"/>
<text class="sub" x="68" y="152" text-anchor="middle">README.md</text>
</g>
<g class="local" data-s="1-3" data-at="1:-180,0">
<use xlink:href="#i-file" x="300" y="80" width="56" height="56" data-hl="2"/>
<text class="sub" x="328" y="152" text-anchor="middle">site.gh</text>
</g>
<text class="sub" x="121" y="200" text-anchor="middle" data-s="=1">兩個檔都改過</text>
<text class="sub ok" x="345" y="200" text-anchor="middle" data-s="=2">add：按 + 挑進來</text>
<g data-s="=3">
<path class="arrow ok flow" d="M380 110 C 430 110, 440 150, 600 160" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-camera" x="410" y="58" width="44" height="44"/>
<text class="sub ok" x="470" y="78">Commit：拍快照</text>
</g>
<path class="line" d="M486 170 H 690"/>
<circle class="node" cx="510" cy="170" r="10"/>
<circle class="node" cx="566" cy="170" r="10"/>
<circle class="node ok" cx="640" cy="170" r="12" data-s="3"/>
<text class="mono ok" x="640" y="205" text-anchor="middle" data-s="3">ce641ab</text>
<text class="sub" x="640" y="222" text-anchor="middle" data-s="3">更新專案說明</text>
<text class="sub" x="510" y="140" text-anchor="middle" data-s="4">舊</text>
<text class="sub" x="640" y="140" text-anchor="middle" data-s="4">新</text>
</svg>
<ol class="anim-steps">
<li>你在工作資料夾改了兩個檔，它們出現在 <b>Changes</b> 清單。</li>
<li>按檔名旁的 <code>+</code>（就是 add），把這次要存的檔放進準備區（<b>Staged Changes</b>）。</li>
<li>寫一句說明、按 <b>Commit</b>：Git 替準備區拍一張快照，得到代號 <code>ce641ab</code>。</li>
<li>每次 commit 都接在最後面，連成歷史；沒放進準備區的檔留在原地，下次再存。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Source Control 面板裡把檔案加進 Staged Changes，寫訊息後按 Commit">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="360" y="20" text-anchor="middle">my-project</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-row" x="5" y="138" width="36" height="38" rx="4" data-hl="1"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<circle class="v-badge" cx="34" cy="168" r="7.5"/>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px" data-s="1-4">2</text>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px" data-s="5">1</text>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2" data-hl="4"/>
<text class="v-dim" x="66" y="81" style="font-size:11px" data-s="1-3">Message (Ctrl+Enter to commit on…</text>
<text class="v-dim" x="66" y="81" style="font-size:11px" data-s="5">Message (Ctrl+Enter to commit on…</text>
<text x="66" y="82" style="fill:#1f1f1f" data-s="=4">更新專案說明</text>
<line class="v-caret" x1="141" y1="70" x2="141" y2="86" data-s="=4"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2" data-hl="5"/>
<text class="v-btn-t" x="173" y="118" text-anchor="middle">✓ Commit</text>
<g data-s="3-4">
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<text class="v-dim" x="280" y="152" text-anchor="end">1</text>
</g>
<text class="v-dim" x="58" y="216">⌄</text>
<text x="72" y="216" style="font-weight:700;font-size:11px">Changes</text>
<text class="v-dim" x="280" y="216" text-anchor="end" data-s="1-2">2</text>
<text class="v-dim" x="280" y="216" text-anchor="end" data-s="3">1</text>
<use class="v-icon" xlink:href="#i-file" x="66" y="224" width="17" height="17"/>
<text x="88" y="237">README.md</text>
<text class="v-m" x="280" y="237" text-anchor="end">M</text>
<g data-s="1-4" data-at="1:0,84 2:0,84">
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="2"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">site.gh</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
<text x="262" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=2">+</text>
</g>
<text class="v-dim" x="58" y="294">⌄</text>
<text class="v-head" x="72" y="294">GRAPH</text>
<g data-s="5">
<circle class="v-node" cx="70" cy="317" r="5"/>
<line class="v-line" x1="70" y1="322" x2="70" y2="336"/>
<text x="86" y="321">更新專案說明</text>
<text class="v-dim" x="280" y="321" text-anchor="end">ce641ab</text>
</g>
<g data-at="1:0,-24 2:0,-24 3:0,-24 4:0,-24">
<circle class="v-node" cx="70" cy="341" r="5"/>
<text x="86" y="345">初始版本</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="138" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">README.md</text>
<text class="v-m" x="420" y="50">M</text>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text><rect class="v-code2" x="336" y="80" width="120" height="9" rx="2"/>
<text class="v-dim" x="322" y="108" text-anchor="end">2</text>
<text class="v-dim" x="322" y="128" text-anchor="end">3</text><rect class="v-code" x="336" y="120" width="260" height="9" rx="2"/>
<text class="v-dim" x="322" y="148" text-anchor="end">4</text><rect class="v-code" x="336" y="140" width="210" height="9" rx="2"/>
<text class="v-dim" x="322" y="168" text-anchor="end">5</text><rect class="v-code" x="336" y="160" width="300" height="9" rx="2"/>
<text class="v-dim" x="322" y="188" text-anchor="end">6</text>
<text class="v-dim" x="322" y="208" text-anchor="end">7</text><rect class="v-code2" x="336" y="200" width="90" height="9" rx="2"/>
<text class="v-dim" x="322" y="228" text-anchor="end">8</text><rect class="v-code" x="336" y="220" width="240" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="262" cy="255" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="173" cy="114" r="14"/></g>
<g data-at="1:-150,43 2:89,141 3:89,141 4:-33,-36">
<path class="v-cursor" transform="translate(173,114)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點左邊的 <b>Source Control</b> 圖示；藍色數字 2 表示有兩個檔改過。</li>
<li>滑鼠移到 <b>Changes</b> 裡的 site.gh，按右邊出現的 <code>+</code>（等於 <code>git add site.gh</code>）。</li>
<li>site.gh 移到 <b>Staged Changes</b>：這次要存的檔。</li>
<li>在上方訊息框打一句說明，例如「更新專案說明」。</li>
<li>按藍色的 <b>Commit</b>：Staged 清空、訊息框清空，<b>Graph</b> 最上面多一筆 commit。</li>
</ol>
</div>
</figure>

## 說明

存一版分兩步：先 add（把這次要存的檔挑進準備區），再 commit（替準備區拍一張快照），接到歷史。

| 區 | 裡面是什麼 | 在 VS Code 叫 |
|---|---|---|
| 工作資料夾 | 你正在改的檔案；改過還沒存的檔列在這一區 | **Changes** |
| 準備區 | 這次 commit 要存的檔；add 就是把檔案放進這裡，沒放進來的下次再存 | **Staged Changes** |
| 歷史 | 存好的一串 commit，新的接在最後面 | **Graph** |

| 步驟 | 在 VS Code 點哪裡 | 終端機 |
|---|---|---|
| 1 挑要存的檔（add） | Source Control 的 **Changes** 清單，檔名旁按 `+`，檔案移到 **Staged Changes** | `git add 檔名` |
| 2 寫說明 | 清單上方的訊息框打一句話，寫「做了什麼」，例如 `更新專案說明`，不要寫 `update` | — |
| 3 存成一版（commit） | 按 **Commit** | `git commit -m "說明"` |
| 4 看歷史 | Source Control 面板的 **Graph** 區，點一個 commit 展開看改了哪些檔 | `git log --oneline` |

```text
$ git commit -m "更新專案說明"
[main (root-commit) ce641ab] 更新專案說明
 2 files changed, 3 insertions(+)

$ git log --oneline
ce641ab 更新專案說明
```

`ce641ab` 是這個 commit 的短代號，之後退回或比較都用它。commit 只存在你的電腦，push（送上 GitHub）之後 GitHub 才看得到。

## 常見狀況

- [Git 身分未設定（Please tell me who you are）](git-who.md)
- [GitHub 上看不到 commit（Publish、Sync Changes）](../github/git-publish.md)
- [回到之前的版本](git-undo.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿（範例訊息在實測後改寫過，輸出格式相同）
- [V2] VS Code：Source Control History — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
