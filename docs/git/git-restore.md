---
slug: git-restore
type: concept
title: "復原的三種方式（restore、reset、revert）"
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G50, G51, G52, G53, V26]
priority: P1
related: [git-undo, git-commit, git-rejected]
---

# 復原的三種方式（restore、reset、revert）

**還沒 commit 用 restore，沒 push 的 commit 用 reset，已 push 的用 revert。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="三種復原：restore 改工作資料夾與準備區，reset 取消 commit，revert 加一筆反向 commit">
<rect class="zone" x="16" y="40" width="210" height="160" rx="6" data-hl="1"/>
<text x="121" y="30" text-anchor="middle">工作資料夾</text>
<text class="sub" x="121" y="190" text-anchor="middle">Changes</text>
<rect class="zone" x="250" y="40" width="190" height="160" rx="6" data-hl="2-3"/>
<text x="345" y="30" text-anchor="middle">準備區</text>
<text class="sub" x="345" y="190" text-anchor="middle">Staged Changes</text>
<rect class="zone" x="464" y="40" width="240" height="160" rx="6" data-hl="6"/>
<text x="584" y="30" text-anchor="middle">歷史</text>
<text class="sub" x="584" y="190" text-anchor="middle">一串 commit</text>
<path class="line" d="M486 110 H 590"/>
<path class="line" d="M590 110 H 670" data-s="6"/>
<circle class="node" cx="510" cy="110" r="10"/>
<text class="sub" x="510" y="140" text-anchor="middle">初始版本</text>
<g data-s="1-2">
<circle class="node" cx="590" cy="110" r="10"/>
<text class="sub" x="590" y="140" text-anchor="middle">最後一筆</text>
</g>
<g data-s="3-5">
<circle class="thin" cx="590" cy="110" r="10"/>
<text class="sub" x="590" y="140" text-anchor="middle">取消了</text>
</g>
<g data-s="6">
<circle class="node bad" cx="590" cy="110" r="10"/>
<text class="sub bad" x="590" y="140" text-anchor="middle">壞掉的那筆</text>
<circle class="node ok" cx="670" cy="110" r="12"/>
<text class="sub ok" x="670" y="140" text-anchor="middle">Revert</text>
<path class="arrow ok flow" d="M664 97 C 650 66, 610 66, 596 96" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="630" y="62" text-anchor="middle">反向抵銷</text>
<text class="sub" x="584" y="166" text-anchor="middle">舊的那筆還在</text>
</g>
<g data-s="=1">
<use class="local" xlink:href="#i-file" x="40" y="66" width="56" height="56"/>
<text class="sub" x="68" y="138" text-anchor="middle">README.md</text>
<use class="ok" xlink:href="#i-undo" x="140" y="74" width="40" height="40"/>
<text class="sub ok" x="121" y="166" text-anchor="middle">回到上次存的樣子</text>
</g>
<g data-s="=2">
<use class="mute" xlink:href="#i-file" x="317" y="66" width="56" height="56"/>
<path class="arrow local flow" d="M312 94 H 104" marker-end="url(#a-arrow-local)"/>
<use class="local" xlink:href="#i-file" x="40" y="66" width="56" height="56"/>
<text class="sub" x="68" y="138" text-anchor="middle">README.md</text>
<text class="sub ok" x="121" y="166" text-anchor="middle">修改還在</text>
</g>
<g data-s="=3">
<path class="arrow ok flow" d="M578 102 C 540 72, 420 72, 380 90" marker-end="url(#a-arrow-ok)"/>
<use class="local" xlink:href="#i-file" x="317" y="66" width="56" height="56"/>
<text class="sub" x="345" y="138" text-anchor="middle">README.md</text>
<text class="sub ok" x="345" y="166" text-anchor="middle">改動留在這裡</text>
</g>
<g data-s="=4">
<path class="arrow local flow" d="M578 100 C 520 52, 180 52, 104 86" marker-end="url(#a-arrow-local)"/>
<use class="local" xlink:href="#i-file" x="40" y="66" width="56" height="56"/>
<text class="sub" x="68" y="138" text-anchor="middle">README.md</text>
<text class="sub ok" x="121" y="166" text-anchor="middle">改動退回這裡</text>
</g>
<g data-s="=5">
<path class="arrow bad" d="M578 100 C 520 52, 180 52, 104 86" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-trash" x="40" y="66" width="56" height="56"/>
<use class="mute" xlink:href="#i-file-x" x="140" y="74" width="40" height="40"/>
<text class="bad" x="121" y="166" text-anchor="middle">修改一起刪掉</text>
</g>
<text class="mono" x="360" y="240" text-anchor="middle" data-s="=1">git restore README.md</text>
<text class="sub" x="360" y="268" text-anchor="middle" data-s="=1">還沒 add 的修改丟掉</text>
<text class="mono" x="360" y="240" text-anchor="middle" data-s="=2">git restore --staged README.md</text>
<text class="sub" x="360" y="268" text-anchor="middle" data-s="=2">從準備區拿出來，修改保留</text>
<text class="mono" x="360" y="240" text-anchor="middle" data-s="=3">git reset --soft HEAD~1</text>
<text class="sub" x="360" y="268" text-anchor="middle" data-s="=3">取消 commit，改動留在準備區</text>
<text class="mono" x="360" y="240" text-anchor="middle" data-s="=4">git reset --mixed HEAD~1</text>
<text class="sub" x="360" y="268" text-anchor="middle" data-s="=4">取消 commit，改動退回 Changes</text>
<text class="mono bad" x="360" y="240" text-anchor="middle" data-s="=5">git reset --hard HEAD~1</text>
<text class="sub bad" x="360" y="268" text-anchor="middle" data-s="=5">取消 commit，還沒存的修改一起刪掉</text>
<text class="mono ok" x="360" y="240" text-anchor="middle" data-s="6">git revert --no-edit &lt;代號&gt;</text>
<text class="sub ok" x="360" y="268" text-anchor="middle" data-s="6">加一筆反向 commit，已 push 也安全</text>
</svg>
<ol class="anim-steps">
<li>還沒放進準備區（這次要存的檔）：<code>git restore</code> 丟掉修改。</li>
<li>已經 add 進準備區：<code>git restore --staged</code> 拿回 Changes，修改還在。</li>
<li>沒 push（還沒送上 GitHub）：<code>git reset --soft HEAD~1</code>（目前這一版的前一版），改動留在準備區。</li>
<li><code>--mixed</code>（不寫模式就是它）：改動退回 Changes，要重新 add。</li>
<li><code>--hard</code>：還沒存的修改一起刪掉，救不回。</li>
<li>已 push：<code>git revert</code> 加一筆反向 commit 抵銷，舊的那筆還在。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：右鍵 Discard Changes、按減號取消準備、More Actions 裡的 Undo Last Commit">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<circle class="v-badge" cx="34" cy="168" r="7.5"/>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px" data-s="1-2">2</text>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px" data-s="3-4">1</text>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px" data-s="5">2</text>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-row" x="266" y="38" width="24" height="18" rx="3" data-hl="4"/>
<text class="v-dim" x="278" y="51" text-anchor="middle">···</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<g data-s="1-3">
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="3"/>
<use class="v-icon" xlink:href="#i-file-gh" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">site.gh</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
<text x="262" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=3">-</text>
</g>
<g data-s="5">
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="5"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">notes.txt</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
</g>
<text class="v-dim" x="58" y="216">⌄</text>
<text x="72" y="216" style="font-weight:700;font-size:11px">Changes</text>
<g data-s="1-2">
<rect class="v-row" x="50" y="224" width="246" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="226" width="17" height="17"/>
<text x="88" y="239">README.md</text>
<text class="v-m" x="280" y="239" text-anchor="end">M</text>
</g>
<g data-s="4">
<use class="v-icon" xlink:href="#i-file-gh" x="66" y="226" width="17" height="17"/>
<text x="88" y="239">site.gh</text>
<text class="v-m" x="280" y="239" text-anchor="end">M</text>
</g>
<text class="v-dim" x="58" y="294">⌄</text>
<text class="v-head" x="72" y="294">GRAPH</text>
<g data-s="1-4">
<circle class="v-node" cx="70" cy="317" r="5"/>
<line class="v-line" x1="70" y1="322" x2="70" y2="336"/>
<text x="86" y="321">加入筆記</text>
<rect class="v-code" x="236" y="313" width="44" height="8" rx="2"/>
</g>
<g data-at="1:0,24 2:0,24 3:0,24 4:0,24">
<circle class="v-node" cx="70" cy="317" r="5"/>
<text x="86" y="321">初始版本</text>
<rect class="v-code" x="236" y="313" width="44" height="8" rx="2"/>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="60" height="8" rx="2"/>
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code" x="336" y="120" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="140" width="190" height="9" rx="2"/>
<rect class="v-code2" x="336" y="160" width="120" height="9" rx="2"/>
<rect class="v-code" x="336" y="180" width="230" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1">
<rect class="m-box" x="150" y="244" width="170" height="76" rx="4"/>
<rect class="v-code" x="164" y="254" width="90" height="8" rx="2"/>
<rect class="m-sel" x="154" y="268" width="162" height="22" rx="3"/>
<text class="m-t" x="166" y="283">Discard Changes</text>
<line class="m-sep" x1="158" y1="298" x2="312" y2="298"/>
<rect class="v-code" x="164" y="306" width="110" height="8" rx="2"/>
</g>
<g data-s="=2">
<rect class="m-box" x="330" y="120" width="340" height="130" rx="6"/>
<use xlink:href="#i-warn" x="350" y="138" width="34" height="34" style="color:#9a6b34"/>
<rect class="v-code" x="396" y="144" width="240" height="9" rx="2"/>
<rect class="v-code" x="396" y="162" width="180" height="9" rx="2"/>
<rect class="g-btn2" x="420" y="210" width="110" height="26" rx="2"/>
<rect class="v-code" x="450" y="219" width="50" height="8" rx="2"/>
<rect class="v-btn" x="540" y="210" width="110" height="26" rx="2" data-hl="2"/>
<rect x="570" y="219" width="50" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
</g>
<g data-s="=4">
<rect class="m-box" x="150" y="58" width="140" height="78" rx="4"/>
<rect class="v-code" x="164" y="70" width="80" height="8" rx="2"/>
<rect class="m-sel" x="154" y="84" width="132" height="22" rx="3"/>
<text class="m-t" x="166" y="99">Commit</text>
<text class="m-t" x="278" y="99" text-anchor="end">›</text>
<rect class="v-code" x="164" y="116" width="96" height="8" rx="2"/>
<rect class="m-box" x="292" y="80" width="150" height="56" rx="4"/>
<rect class="m-sel" x="296" y="86" width="142" height="22" rx="3"/>
<text class="m-t" x="308" y="101">Undo Last Commit</text>
<rect class="v-code" x="308" y="118" width="90" height="8" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="220" cy="279" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="595" cy="223" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="262" cy="171" r="11"/></g>
<g data-s="=4"><circle class="v-click" cx="360" cy="97" r="12"/></g>
<g data-at="1:-140,182 2:235,126 3:-98,74">
<path class="v-cursor" transform="translate(360,97)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>Source Control</b> 面板的 <b>Changes</b> 裡，README.md 按右鍵選 <b>Discard Changes</b>。</li>
<li>跳出確認框：按下去修改就消失、救不回，看清楚檔名再按。</li>
<li><b>Staged Changes</b> 的 site.gh 按 <code>-</code>（<b>Unstage Changes</b>），回到 Changes，修改還在。</li>
<li>按 <b>Source Control</b> 面板上方的 <b>More Actions</b>（<b>...</b>）&gt; <b>Commit</b> &gt; <b>Undo Last Commit</b>。</li>
<li>最上面那筆「加入筆記」從 <b>Graph</b> 消失，它改的 notes.txt 回到 <b>Staged Changes</b>。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 還沒 add 的修改不要了 | **Source Control** 面板的 **Changes** 裡，檔案按右鍵 → **Discard Changes**（會跳確認框） | `git restore README.md` | `git status` 不再列出這個檔，內容回到上次存的樣子 |
| 檔案 add 錯了，修改要留著 | **Staged Changes** 裡的檔按 `-`，或右鍵 → **Unstage Changes** | `git restore --staged README.md` | 檔案回到 `Changes not staged for commit`，內容不變 |
| 剛 commit、還沒 push（送上 GitHub，下一章才教，見[上傳 commit](../github/github-push.md)），想重寫 | **More Actions**（**...**）→ **Commit** → **Undo Last Commit**，改動留在 **Staged Changes** | `git reset --soft HEAD~1`（`HEAD~1` 是目前這一版的前一版） | commit 不見了，`git status --short` 顯示 `M  README.md`（M 在左欄＝在準備區） |
| 同上，但想重新挑要 add 的檔 | — | `git reset --mixed HEAD~1`（不寫模式就是它） | `Unstaged changes after reset:`，檔案回到 Changes |
| commit 和還沒存的修改全部不要 | — | `git reset --hard HEAD~1` | `HEAD is now at 3e193f9 初始版本`，修改全部消失 |
| commit 已經 push 了 | 見[回到之前的版本](git-undo.md) | `git revert --no-edit <代號>` | 多一筆 `Revert "…"` commit，舊的那筆還在，可以正常 push |

三種 reset 差在改動去哪：`--soft` 留在準備區、`--mixed` 退回 Changes、`--hard` 刪掉。

!!! warning "小心 hard 模式"
    還沒 add 的修改會消失、救不回，剛 add 的新檔也會被刪 [G51]；不確定就用 `--soft`。已 push 的 commit 改用 `git revert`，reset 後再 push 會被拒（`! [rejected]`）。

實測輸出（節錄）：

```text
$ git reset --mixed HEAD~1
Unstaged changes after reset:
M	README.md

$ git reset --hard HEAD~1
HEAD is now at 3e193f9 初始版本

$ git revert --no-edit HEAD
[main f63fddc] Revert "壞掉的改動"
…
$ git push
   309388c..f63fddc  main -> main
…
$ git reset --hard HEAD~2
HEAD is now at 3e193f9 初始版本
$ git push
To https://github.com/<帳號>/<repo>.git
 ! [rejected]        main -> main (non-fast-forward)
（實測的遠端是本機資料夾，To 那行換成 GitHub 網址的寫法）
```

## 常見狀況

- [回到之前的版本](git-undo.md)
- [存成一版（add、commit）](git-commit.md)
- [push 被拒（rejected、fetch first）](../github/git-rejected.md)

## 來源

- [G50] git-restore — <https://git-scm.com/docs/git-restore>（官方）
- [G51] git-reset — <https://git-scm.com/docs/git-reset>（官方）
- [G52] git-revert — <https://git-scm.com/docs/git-revert>（官方）
- [G53] git（Reset, restore and revert 一節）— <https://git-scm.com/docs/git>（官方）
- [V26] VS Code：Staging and committing changes — <https://code.visualstudio.com/docs/sourcecontrol/staging-commits>（官方）
