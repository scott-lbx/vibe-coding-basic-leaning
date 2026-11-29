---
slug: git-status
type: concept
title: "檔案狀態與差異（status、diff）"
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G40, G41, V4, V26]
priority: P1
related: [git-commit, git-ignore, git-init, git-restore, git-still-tracked]
---

# 檔案狀態與差異（status、diff）

**`git status` 說哪些檔有變、在哪一區；`git diff` 說改了哪幾行。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="三種狀態：untracked、modified、staged；git diff 比工作資料夾與準備區，git diff --staged 比準備區與上次 commit">
<rect class="zone" x="16" y="40" width="210" height="160" rx="6" data-hl="1-2"/>
<text x="121" y="30" text-anchor="middle">工作資料夾</text>
<rect class="zone" x="250" y="40" width="190" height="160" rx="6" data-hl="3"/>
<text x="345" y="30" text-anchor="middle">準備區</text>
<rect class="zone" x="464" y="40" width="240" height="160" rx="6"/>
<text x="584" y="30" text-anchor="middle">上次 commit</text>
<g data-s="1-3">
<use class="local" xlink:href="#i-file" x="36" y="60" width="52" height="52"/>
<text class="sub" x="62" y="128" text-anchor="middle">notes.txt</text>
<text class="mono" x="62" y="150" text-anchor="middle">??</text>
<text class="sub" x="62" y="170" text-anchor="middle">untracked</text>
</g>
<g data-s="2-3" data-at="2:-170,0">
<use class="local" xlink:href="#i-file" x="306" y="60" width="52" height="52"/>
<text class="sub" x="332" y="128" text-anchor="middle">README.md</text>
</g>
<text class="mono" x="162" y="150" text-anchor="middle" data-s="=2">␣M</text>
<text class="sub" x="162" y="170" text-anchor="middle" data-s="=2">modified</text>
<text class="mono ok" x="332" y="150" text-anchor="middle" data-s="=3">M␣</text>
<text class="sub ok" x="332" y="170" text-anchor="middle" data-s="=3">staged</text>
<path class="line" d="M500 110 H 680"/>
<circle class="node" cx="530" cy="110" r="10"/>
<text class="sub" x="530" y="140" text-anchor="middle">初始版本</text>
<g data-s="4">
<circle class="node ok" cx="630" cy="110" r="12"/>
<text class="sub ok" x="630" y="140" text-anchor="middle">加入筆記</text>
</g>
<g data-s="=2">
<path class="arrow local flow" d="M200 86 H 290" marker-end="url(#a-arrow-local)"/>
<text class="sub" x="245" y="76" text-anchor="middle">比</text>
</g>
<g data-s="=3">
<path class="arrow ok flow" d="M400 86 H 500" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="452" y="76" text-anchor="middle">比</text>
</g>
<text class="mono" x="360" y="238" text-anchor="middle" data-s="=1">git status</text>
<text class="sub" x="360" y="264" text-anchor="middle" data-s="=1">Untracked files: notes.txt</text>
<text class="mono" x="360" y="238" text-anchor="middle" data-s="=2">git diff</text>
<text class="sub" x="360" y="264" text-anchor="middle" data-s="=2">+第二版：工作資料夾比準備區多的那行</text>
<text class="mono ok" x="360" y="238" text-anchor="middle" data-s="=3">git diff --staged</text>
<text class="sub" x="360" y="264" text-anchor="middle" data-s="=3">+第二版：準備區比上次 commit 多的那行</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=3">這時 git diff 沒有輸出</text>
<text class="mono ok" x="360" y="238" text-anchor="middle" data-s="4">git status</text>
<text class="sub ok" x="360" y="264" text-anchor="middle" data-s="4">nothing to commit, working tree clean</text>
</svg>
<ol class="anim-steps">
<li>新檔 notes.txt 從沒 add 過：untracked，<code>git status --short</code> 標 <code>??</code>。</li>
<li>改了 README.md、還沒 add：modified，標 <code>␣M</code>（␣ 是空格），用 <code>git diff</code> 看。</li>
<li><code>git add</code> 之後：staged，標 <code>M␣</code>，改用 <code>git diff --staged</code> 看。</li>
<li>commit 之後：<code>nothing to commit, working tree clean</code>。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：點 Changes 裡的檔開差異畫面，按加號後到 Staged Changes 再點一次">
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
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="253" height="366"/>
<text class="v-head" x="60" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="58" y="62" width="230" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="130" height="8" rx="2"/>
<rect class="v-btn" x="58" y="100" width="230" height="28" rx="2"/>
<rect x="133" y="110" width="80" height="8" rx="2" style="fill:#ffffff;opacity:.7"/>
<g data-s="4">
<text class="v-dim" x="58" y="152">⌄</text>
<text x="72" y="152" style="font-weight:700;font-size:11px">Staged Changes</text>
<text class="v-dim" x="280" y="152" text-anchor="end">1</text>
</g>
<text class="v-dim" x="58" y="216">⌄</text>
<text x="72" y="216" style="font-weight:700;font-size:11px">Changes</text>
<text class="v-dim" x="280" y="216" text-anchor="end" data-s="1-3">2</text>
<text class="v-dim" x="280" y="216" text-anchor="end" data-s="4">1</text>
<g data-at="1:0,64 2:0,64 3:0,64">
<rect class="v-row" x="50" y="160" width="246" height="22" data-hl="2-4"/>
<use class="v-icon" xlink:href="#i-file" x="66" y="162" width="17" height="17"/>
<text x="88" y="175">README.md</text>
<text class="v-m" x="280" y="175" text-anchor="end">M</text>
<text x="262" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=3">+</text>
</g>
<g data-at="1:0,24 2:0,24 3:0,24">
<use class="v-icon" xlink:href="#i-file" x="66" y="226" width="17" height="17"/>
<text x="88" y="239">notes.txt</text>
<text class="v-m" x="280" y="239" text-anchor="end">U</text>
</g>
<rect class="v-bar" x="300" y="30" width="419.5" height="30"/>
<g data-s="=1">
<rect class="v-code" x="336" y="80" width="220" height="9" rx="2"/>
<rect class="v-code" x="336" y="100" width="160" height="9" rx="2"/>
<rect class="v-code2" x="336" y="120" width="120" height="9" rx="2"/>
</g>
<g data-s="2">
<rect x="300" y="30" width="190" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="308" y="37" width="16" height="16"/>
<text x="330" y="50">README.md</text>
<rect class="v-code" x="404" y="42" width="70" height="8" rx="2"/>
<line class="m-sep" x1="510" y1="60" x2="510" y2="396"/>
<text class="v-dim" x="322" y="88" text-anchor="end">1</text>
<text x="336" y="88">第一版</text>
<text class="v-dim" x="532" y="88" text-anchor="end">1</text>
<text x="546" y="88">第一版</text>
<rect class="g-flash-ok" x="512" y="96" width="206" height="22" data-hl="2-4"/>
<text class="v-dim" x="532" y="112" text-anchor="end">2</text>
<text x="546" y="112">第二版</text>
<text class="v-dim" x="408" y="380" text-anchor="middle">舊</text>
<text class="v-dim" x="614" y="380" text-anchor="middle">新</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<text class="v-status-t" x="14" y="412">⎇ main</text>
<g data-s="=1"><circle class="v-click" cx="23" cy="157" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="120" cy="235" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="262" cy="235" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="120" cy="171" r="13"/></g>
<g data-at="1:-97,-14 2:0,64 3:142,64">
<path class="v-cursor" transform="translate(120,171)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>點 <b>Source Control</b>：<b>Changes</b> 列出 README.md（<code>M</code>）與 notes.txt（<code>U</code>）。</li>
<li>點 <b>Changes</b> 裡的 README.md：右邊開差異畫面，並排時左舊右新，新增「第二版」。</li>
<li>按 README.md 右邊的 <code>+</code>（<b>Stage Changes</b>）。</li>
<li>README.md 移到 <b>Staged Changes</b>；點它，看這次 commit 會存的改動。</li>
</ol>
</div>
</figure>

## 說明

工作資料夾、準備區、歷史三區見[存成一版](git-commit.md)。`git status` 列出有變的檔各在哪一區；`git diff` 看還沒 add 的改動，`git diff --staged` 看已 add、下次 commit 會存的改動。

| 狀態 | 意思 | `git status` 列在 | `git status --short` | VS Code |
|---|---|---|---|---|
| untracked（還沒追蹤） | 新檔，從沒 add 過 | `Untracked files:` | `??` | **Changes**，標 `U` [V4] |
| modified（改了還沒 add） | 已追蹤的檔被改了 | `Changes not staged for commit:` | ` M`（M 在右欄，左邊空一格） | **Changes**，標 `M` [V26] |
| staged（已 add） | 下次 commit 會存 [G40] | `Changes to be committed:` | `M `（M 在左欄） | **Staged Changes** |
| add 之後又改 | 兩區都有 | — | `MM` | — |
| 被 [.gitignore](git-ignore.md) 排除 | 不列 [G40] | 不列 | 不列；加 `--ignored` 才顯示 `!!` | — |

| 想知道 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 哪些檔有變 | **Source Control** 面板的 **Changes**、**Staged Changes** | `git status`，精簡版 `git status --short` | 上表的各段；全部存好時是 `nothing to commit, working tree clean` |
| 還沒 add 的改了什麼 | 點 **Changes** 裡的檔，開差異畫面 [V26] | `git diff` | `+` 開頭是新增的行；untracked 的新檔不列 |
| 已 add 的改了什麼 | 點 **Staged Changes** 裡的檔，和上次 commit 比 [V26] | `git diff --staged`（等於 `--cached`）[G41] | add 之後 `git diff` 沒有輸出，要用這個才看得到 |
| 差異畫面合在同一欄 | **More Actions**（**...**）> **Diff View** > **Inline**；左右並排是 **Side by Side** [V26] | — | — |

實測輸出（節錄）：

```text
$ git status --short
 M README.md
?? notes.txt
…
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	notes.txt

$ git status --short
M  README.md
?? notes.txt
…
$ git diff --staged
diff --git a/README.md b/README.md
index 83c5cad..a891866 100644
--- a/README.md
+++ b/README.md
@@ -1 +1,2 @@
 第一版
+第二版
```

## 常見狀況

- [.gitignore 沒生效的檔案](git-still-tracked.md)
- [無害的警告（CRLF、檔名代碼、黑底編輯器）](git-harmless.md)
- [存成一版（add、commit）](git-commit.md)
- [復原的三種方式（restore、reset、revert）](git-restore.md)

## 來源

- [G40] git-status — <https://git-scm.com/docs/git-status>（官方）
- [G41] git-diff — <https://git-scm.com/docs/git-diff>（官方）
- [V4] VS Code：Source Control quickstart — <https://code.visualstudio.com/docs/sourcecontrol/quickstart>（官方）
- [V26] VS Code：Staging and committing changes — <https://code.visualstudio.com/docs/sourcecontrol/staging-commits>（官方）
