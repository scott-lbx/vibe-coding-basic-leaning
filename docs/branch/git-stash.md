---
slug: git-stash
type: concept
title: "暫存修改（stash）"
area: branch
rhino: []
errors:
  - "error: Your local changes to the following files would be overwritten by checkout:"
  - "Please commit your changes or stash them before you switch branches."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G66, V20]
priority: P1
related: [git-branch, git-merge, git-overwritten, conflict-stash, git-conflict]
---

# 暫存修改（stash）

**還不想 commit 的修改先 stash 收到一旁，切完 branch 或 pull 再拿回來。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="stash：修改收到一旁，工作資料夾變乾淨；pop 拿回並刪掉那筆，apply 拿回但留著，衝突時那筆留在清單">
<rect class="zone" x="16" y="40" width="284" height="180" rx="6" data-hl="1"/>
<text x="158" y="30" text-anchor="middle">工作資料夾</text>
<rect class="zone" x="420" y="40" width="284" height="180" rx="6" data-hl="2"/>
<text x="562" y="30" text-anchor="middle">一旁（stash 清單）</text>
<g data-s="=1">
<use class="local" xlink:href="#i-file" x="70" y="66" width="56" height="56"/>
<text class="sub" x="98" y="140" text-anchor="middle">README.md</text>
<text class="sub" x="98" y="160" text-anchor="middle">寫到一半</text>
<use class="bad" xlink:href="#i-no" x="190" y="74" width="40" height="40"/>
<text class="sub bad" x="210" y="134" text-anchor="middle">切不過去</text>
</g>
<g data-s="2-3">
<use class="mute" xlink:href="#i-file-x" x="130" y="70" width="56" height="56"/>
<text class="sub ok" x="158" y="150" text-anchor="middle">乾淨了</text>
</g>
<g data-s="4-5">
<use class="local" xlink:href="#i-file" x="70" y="66" width="56" height="56"/>
<text class="sub" x="98" y="140" text-anchor="middle">README.md</text>
<text class="sub ok" x="98" y="160" text-anchor="middle">修改回來了</text>
</g>
<g data-s="=6">
<use class="bad" xlink:href="#i-file" x="70" y="66" width="56" height="56"/>
<text class="sub" x="98" y="140" text-anchor="middle">README.md</text>
</g>
<text class="sub bad" x="158" y="196" text-anchor="middle" data-s="=6">同一處被改過：衝突，手動解</text>
<path class="arrow local flow" d="M310 100 H 410" marker-end="url(#a-arrow-local)" data-s="=2"/>
<path class="arrow ok flow" d="M410 130 H 310" marker-end="url(#a-arrow-ok)" data-s="4-5"/>
<path class="arrow bad" d="M410 130 H 310" marker-end="url(#a-arrow-bad)" data-s="=6"/>
<g data-s="2-3">
<rect class="box" x="450" y="76" width="224" height="64" rx="4"/>
<text class="mono" x="466" y="102">stash@{0}</text>
<text class="sub" x="466" y="126">寫到一半的說明</text>
</g>
<text class="sub" x="562" y="114" text-anchor="middle" data-s="=4">pop 拿回後，這筆刪掉</text>
<g data-s="5">
<rect class="box" x="450" y="76" width="224" height="64" rx="4"/>
<text class="mono" x="466" y="102">stash@{0}</text>
<text class="sub" x="466" y="126">寫到一半的說明</text>
</g>
<text class="sub" x="562" y="172" text-anchor="middle" data-s="=5">apply 拿回後，這筆還在</text>
<text class="sub bad" x="562" y="172" text-anchor="middle" data-s="=6">衝突時，這筆留在清單</text>
<text class="mono bad" x="360" y="256" text-anchor="middle" data-s="=1">git switch other</text>
<text class="sub bad" x="360" y="282" text-anchor="middle" data-s="=1">Please commit your changes or stash them before you switch branches.</text>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="=2">git stash push -m "寫到一半的說明"</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=2">修改收到一旁，工作資料夾變乾淨</text>
<text class="mono ok" x="360" y="256" text-anchor="middle" data-s="=3">git switch other</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=3">現在可以切 branch 或 pull</text>
<text class="mono ok" x="360" y="256" text-anchor="middle" data-s="=4">git stash pop</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=4">拿回修改，清單裡那筆刪掉</text>
<text class="mono" x="360" y="256" text-anchor="middle" data-s="=5">git stash apply → git stash drop</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=5">apply 拿回但留著；確定不要了再 drop</text>
<text class="mono bad" x="360" y="256" text-anchor="middle" data-s="=6">The stash entry is kept in case you need it again.</text>
<text class="sub" x="360" y="282" text-anchor="middle" data-s="=6">解完衝突、git add，再 git stash drop</text>
</svg>
<ol class="anim-steps">
<li>README.md 寫到一半、還不想 commit，<code>git switch other</code> 被擋下來。</li>
<li><code>git stash push -m</code>：修改收到一旁，工作資料夾變乾淨。</li>
<li>現在可以切 branch 或 pull；做完再切回原來那條。</li>
<li><code>git stash pop</code>：修改拿回來，清單裡那筆刪掉。</li>
<li><code>git stash apply</code> 拿回但清單留著；確定不要了才 <code>drop</code>。</li>
<li>拿回時同一處已被改過：衝突，那筆留在清單，解完再 drop。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Command Palette 打 Git: Stash 收起修改，Changes 清空；之後打 Git: Pop Stash... 選那一筆拿回">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="580" y="11" width="40" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<g data-s="1-2">
<circle class="v-badge" cx="34" cy="168" r="8"/>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px">1</text>
</g>
<g data-s="6">
<circle class="v-badge" cx="34" cy="168" r="8"/>
<text class="v-badge-t" x="34" y="172" text-anchor="middle" style="font-size:11px">1</text>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Changes</text>
<g data-s="1-2">
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">README.md</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
</g>
<g data-s="6">
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="6"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">README.md</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
</g>
<text class="v-dim" x="58" y="294">⌄</text>
<text class="v-head" x="72" y="294">GRAPH</text>
<circle class="v-node" cx="70" cy="317" r="5"/>
<text x="86" y="321">初始版本</text>
<rect class="v-code" x="236" y="313" width="44" height="8" rx="2"/>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<rect x="300" y="30" width="120" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<rect class="v-code" x="330" y="41" width="60" height="8" rx="2"/>
<rect class="v-code" x="336" y="180" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="200" width="160" height="9" rx="2"/>
<rect class="v-code2" x="336" y="220" width="260" height="9" rx="2"/>
<rect class="v-code" x="336" y="240" width="190" height="9" rx="2"/>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="6" y="399" width="76" height="18" rx="3" style="fill:none;stroke-width:1.5" data-hl="3"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=2">
<rect class="m-box" x="200" y="36" width="320" height="118" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2" data-hl="2"/>
<text x="216" y="61" style="fill:#1f1f1f">&gt;Git: Stash</text>
<rect class="m-sel" x="204" y="74" width="312" height="22" rx="3"/>
<text class="m-t" x="216" y="89">Git: Stash</text>
<rect class="v-code" x="216" y="106" width="190" height="8" rx="2"/>
<rect class="v-code" x="216" y="128" width="130" height="8" rx="2"/>
</g>
<g data-s="=4">
<rect class="m-box" x="200" y="36" width="320" height="118" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2" data-hl="4"/>
<text x="216" y="61" style="fill:#1f1f1f">&gt;Git: Pop Stash</text>
<rect class="m-sel" x="204" y="74" width="312" height="22" rx="3"/>
<text class="m-t" x="216" y="89">Git: Pop Stash...</text>
<rect class="v-code" x="216" y="106" width="170" height="8" rx="2"/>
<rect class="v-code" x="216" y="128" width="140" height="8" rx="2"/>
</g>
<g data-s="=5">
<rect class="m-box" x="200" y="36" width="320" height="96" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2"/>
<rect class="v-code" x="216" y="52" width="140" height="8" rx="2"/>
<rect class="m-sel" x="204" y="74" width="312" height="22" rx="3" data-hl="5"/>
<rect class="v-code" x="216" y="81" width="200" height="8" rx="2"/>
<rect class="v-code" x="216" y="106" width="160" height="8" rx="2"/>
</g>
<g data-s="=2"><circle class="v-click" cx="300" cy="85" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="85" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="85" r="12"/></g>
<g data-at="2:150,-86 3:-104,234 4:150,-86 5:150,-86">
<path class="v-cursor" transform="translate(150,171)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li><b>Source Control</b> 的 <b>Changes</b> 裡有寫到一半的 README.md。</li>
<li>開 <b>Command Palette</b>（<code>Ctrl+Shift+P</code>，打指令名稱的輸入列），選 <b>Git: Stash</b>。</li>
<li><b>Changes</b> 清空了；現在可以點左下角狀態列切 branch。</li>
<li>要拿回來：<b>Command Palette</b> 選 <b>Git: Pop Stash...</b>。</li>
<li>清單列出收起來的修改，選要拿回的那一筆。</li>
<li>README.md 回到 <b>Changes</b>，修改還在。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候用 | VS Code（**Command Palette**，或 Source Control 的 **More Actions** **...**）[V20] | 終端機 | 會看到什麼 |
|---|---|---|---|
| 修改先收起來 | **Git: Stash** | `git stash push -m "寫到一半的說明"` | `Saved working directory and index state On main: 寫到一半的說明` |
| 連新檔一起收 | **Git: Stash (Include Untracked)** | `git stash push -u -m "連新檔一起"` | 不加 `-u`、只有新檔時是 `No local changes to save` |
| 看收了哪些 | **Git: View Stash** | `git stash list` | `stash@{0}: On main: 寫到一半的說明`（`{0}` 是最新那筆） |
| 拿回來，並刪掉那筆 | **Git: Pop Stash...** | `git stash pop` | 修改回到 Changes，最後一行 `Dropped refs/stash@{0} (…)` |
| 拿回來，但清單留著 | **Git: Apply Stash...** | `git stash apply` | 修改回到 Changes，`git stash list` 還看得到那筆 |
| 刪掉那筆 | **Git: Drop Stash...** | `git stash drop` | `Dropped refs/stash@{0} (…)` |

要切 branch 或 pull、修改還不想 commit，就先 stash。新檔（untracked，還沒被 Git 管的檔）要加 `-u` 才收。

!!! warning "drop 之後很難救回"
    drop 刪掉的修改很難救回 [V20]；不確定就先 apply，確認沒問題再 drop。

實測輸出（節錄）：

```text
$ git switch other
error: Your local changes to the following files would be overwritten by checkout:
	README.md
Please commit your changes or stash them before you switch branches.
Aborting
$ git stash push -m "寫到一半的說明"
Saved working directory and index state On main: 寫到一半的說明
$ git stash list
stash@{0}: On main: 寫到一半的說明
$ git switch other
Switched to branch 'other'
…
$ git stash pop
…
Dropped refs/stash@{0} (27b4607a39f45468d3eed7dfe91931b50a59f7d6)

$ git stash pop
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
…
The stash entry is kept in case you need it again.
```

## 常見狀況

- [stash 的衝突（stash pop）](../conflict/conflict-stash.md)
- [pull 前沒存的修改（would be overwritten）](../github/git-overwritten.md)
- [合併分支（merge）](git-merge.md)
- [分支（branch）](git-branch.md)

## 來源

- [G66] git-stash — <https://git-scm.com/docs/git-stash>（官方）
- [V20] VS Code：Git branches and worktrees in VS Code — <https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees>（官方）
