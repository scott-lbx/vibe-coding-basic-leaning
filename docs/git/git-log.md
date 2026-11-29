---
slug: git-log
type: concept
title: "commit 歷史查詢（log、show）"
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G45, G46, G49, V2]
priority: P1
related: [git-commit, git-tag, git-undo, git-branch, git-detached]
---

# commit 歷史查詢（log、show）

**`git log` 列出一串 commit，`git show` 打開其中一筆看改了什麼。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="歷史是一串 commit；git log 列出全部，--oneline 一筆一行，--graph 畫出分岔，git show 看一筆的改動，按 q 離開分頁畫面">
<rect class="zone" x="16" y="40" width="330" height="196" rx="6" data-hl="1-3"/>
<text x="181" y="30" text-anchor="middle">歷史（一串 commit）</text>
<rect class="zone" x="366" y="40" width="338" height="196" rx="6" data-hl="5"/>
<text x="535" y="30" text-anchor="middle">終端機看到的</text>
<path class="line" d="M50 150 H 310"/>
<path class="line" d="M120 150 C 160 150, 190 90, 250 90"/>
<path class="line" d="M250 90 C 285 90, 300 120, 310 150"/>
<circle class="node" cx="50" cy="150" r="10"/>
<circle class="node" cx="120" cy="150" r="10"/>
<circle class="node" cx="200" cy="150" r="10" data-hl="4"/>
<circle class="node" cx="250" cy="90" r="10" data-hl="3"/>
<circle class="node" cx="310" cy="150" r="12"/>
<text class="sub" x="250" y="68" text-anchor="middle">78a6186 試做屋頂</text>
<text class="mono" x="50" y="178" text-anchor="middle">3e193f9</text>
<text class="sub" x="50" y="196" text-anchor="middle">初始版本</text>
<text class="mono" x="120" y="178" text-anchor="middle">90a4054</text>
<text class="sub" x="120" y="196" text-anchor="middle">加入柱網</text>
<text class="mono" x="200" y="178" text-anchor="middle">c21c8d7</text>
<text class="sub" x="200" y="196" text-anchor="middle">更新專案說明</text>
<text class="mono" x="310" y="178" text-anchor="middle">49c7508</text>
<text class="sub" x="310" y="196" text-anchor="middle">合併屋頂</text>
<text class="sub" x="181" y="224" text-anchor="middle">左邊舊、右邊新</text>
<g data-s="=1">
<text class="mono" x="380" y="66">commit 49c7508d48ab…</text>
<text class="mono" x="380" y="88">Merge: c21c8d7 78a6186</text>
<text class="mono" x="380" y="110">Author: tester &lt;tester@…&gt;</text>
<text class="mono" x="380" y="132">Date: Sun Nov 29 10:00:00 2026 …</text>
<text class="mono" x="410" y="158">合併屋頂</text>
<text class="mono" x="380" y="184">commit c21c8d71d387…</text>
<text class="mono" x="410" y="206">更新專案說明</text>
</g>
<g data-s="=2">
<text class="mono" x="380" y="72">49c7508 合併屋頂</text>
<text class="mono" x="380" y="98">c21c8d7 更新專案說明</text>
<text class="mono" x="380" y="124">78a6186 試做屋頂</text>
<text class="mono" x="380" y="150">90a4054 加入柱網</text>
<text class="mono" x="380" y="176">3e193f9 初始版本</text>
</g>
<g data-s="=3">
<text class="mono" x="380" y="66">*</text><text class="mono" x="420" y="66">49c7508 合併屋頂</text>
<text class="mono" x="380" y="88">|\</text>
<text class="mono" x="380" y="110">| *</text><text class="mono" x="420" y="110">78a6186 試做屋頂</text>
<text class="mono" x="380" y="132">* |</text><text class="mono" x="420" y="132">c21c8d7 更新專案說明</text>
<text class="mono" x="380" y="154">|/</text>
<text class="mono" x="380" y="176">*</text><text class="mono" x="420" y="176">90a4054 加入柱網</text>
<text class="mono" x="380" y="198">*</text><text class="mono" x="420" y="198">3e193f9 初始版本</text>
</g>
<g data-s="=4">
<text class="mono" x="380" y="66">commit c21c8d71d387…</text>
<text class="mono" x="380" y="88">Author: tester &lt;tester@…&gt;</text>
<text class="mono" x="410" y="114">更新專案說明</text>
<text class="mono" x="380" y="140">--- a/README.md</text>
<text class="mono" x="380" y="162">+++ b/README.md</text>
<text class="mono mute" x="380" y="188">-第一版</text>
<text class="mono ok" x="380" y="210">+第二版</text>
</g>
<g data-s="5">
<text class="mono mute" x="380" y="66">commit 49c7508d48ab…</text>
<text class="mono mute" x="380" y="88">Merge: c21c8d7 78a6186</text>
<text class="mono mute" x="380" y="110">Author: tester &lt;tester@…&gt;</text>
<rect class="box" x="500" y="140" width="52" height="52" rx="6"/>
<text class="big" x="526" y="173" text-anchor="middle">q</text>
<path class="arrow ok" d="M560 166 H 610" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-door" x="618" y="144" width="44" height="44"/>
<text class="sub ok" x="580" y="218" text-anchor="middle">離開分頁畫面，回到終端機</text>
</g>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=1">git log</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=1">完整格式：代號、作者、時間、說明</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=2">git log --oneline</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=2">一筆一行：短代號＋說明</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=3">git log --oneline --graph</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=3">左邊畫線，看出分岔與合併</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=4">git show c21c8d7</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=4">這一筆改了哪幾行：- 舊內容、+ 新內容</text>
<text class="mono ok" x="360" y="262" text-anchor="middle" data-s="5">按 q</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="5">輸出比畫面長時會進分頁畫面，按 q 離開</text>
</svg>
<ol class="anim-steps">
<li><code>git log</code> 從最新的 commit 往回列：代號、作者、時間、說明。</li>
<li>加 <code>--oneline</code>：一筆一行，只留短代號和說明。</li>
<li>再加 <code>--graph</code>：左邊用線畫出 branch（分支）的分岔與合併。</li>
<li><code>git show c21c8d7</code>：打開這一筆，看改了哪個檔、哪幾行。</li>
<li>輸出比畫面長時會進分頁畫面；按 <code>q</code> 回到終端機。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：git log 進分頁畫面、按 q 離開、git log --oneline --graph、git show 看改動、--no-pager 直接印出">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<g data-s="=1">
<text class="t" x="16" y="56">commit 49c7508d48abebdacec25fc4dc9273d2a8edf3ad</text>
<text class="t" x="16" y="74">Merge: c21c8d7 78a6186</text>
<text class="t" x="16" y="92">Author: tester &lt;tester@example.invalid&gt;</text>
<text class="t" x="16" y="110">Date:</text><text class="t" x="72" y="110">Sun Nov 29 10:00:00 2026 +0800</text>
<text class="t" x="44" y="146">合併屋頂</text>
<text class="t" x="16" y="182">commit c21c8d71d38730124d4e86df02fc2855b16b18dc</text>
<text class="t" x="16" y="200">Author: tester &lt;tester@example.invalid&gt;</text>
<text class="t" x="16" y="218">Date:</text><text class="t" x="72" y="218">Sun Nov 29 10:00:00 2026 +0800</text>
<text class="t" x="44" y="254">更新專案說明</text>
<rect x="16" y="282" width="330" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="16" y="300" width="250" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="16" y="318" width="270" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="44" y="354" width="120" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="10" y="42" width="360" height="222" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="1"/>
</g>
<g data-s="=2">
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<rect class="t-caret" x="48" y="46" width="7" height="13"/>
<rect class="m-box" x="330" y="170" width="60" height="60" rx="6" data-hl="2"/>
<text x="360" y="210" text-anchor="middle" style="font-size:28px;fill:#1f1f1f">q</text>
<text class="t" x="360" y="260" text-anchor="middle">按 q：離開分頁畫面</text>
</g>
<g data-s="=3">
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<text class="t" x="48" y="56">git log --oneline --graph</text>
<text class="t" x="16" y="74">*</text><text class="t" x="56" y="74">49c7508 合併屋頂</text>
<text class="t" x="16" y="92">|\</text>
<text class="t" x="16" y="110">| *</text><text class="t" x="56" y="110">78a6186 試做屋頂</text>
<text class="t" x="16" y="128">* |</text><text class="t" x="56" y="128">c21c8d7 更新專案說明</text>
<text class="t" x="16" y="146">|/</text>
<text class="t" x="16" y="164">*</text><text class="t" x="56" y="164">90a4054 加入柱網</text>
<text class="t" x="16" y="182">*</text><text class="t" x="56" y="182">3e193f9 初始版本</text>
<rect x="10" y="62" width="260" height="126" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="3"/>
<text class="t-prompt" x="16" y="210">PS&gt;</text>
<rect class="t-caret" x="48" y="200" width="7" height="13"/>
</g>
<g data-s="=4">
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<text class="t" x="48" y="56">git show c21c8d7</text>
<text class="t" x="16" y="74">commit c21c8d71d38730124d4e86df02fc2855b16b18dc</text>
<text class="t" x="16" y="92">Author: tester &lt;tester@example.invalid&gt;</text>
<text class="t" x="16" y="110">Date:</text><text class="t" x="72" y="110">Sun Nov 29 10:00:00 2026 +0800</text>
<text class="t" x="44" y="146">更新專案說明</text>
<text class="t" x="16" y="182">diff --git a/README.md b/README.md</text>
<text class="t" x="16" y="200">index 83c5cad..5f7c520 100644</text>
<text class="t" x="16" y="218">--- a/README.md</text>
<text class="t" x="16" y="236">+++ b/README.md</text>
<text class="t" x="16" y="254">@@ -1 +1 @@</text>
<text class="t-dim" x="16" y="272">-第一版</text>
<text class="t-ok" x="16" y="290">+第二版</text>
<rect x="10" y="260" width="120" height="36" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
<text class="t-prompt" x="16" y="318">PS&gt;</text>
<rect class="t-caret" x="48" y="308" width="7" height="13"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="56">PS&gt;</text>
<text class="t" x="48" y="56">git --no-pager log --oneline -1</text>
<text class="t" x="16" y="74">49c7508 合併屋頂</text>
<rect x="10" y="42" width="300" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="5"/>
<text class="t-prompt" x="16" y="102">PS&gt;</text>
<rect class="t-caret" x="48" y="92" width="7" height="13"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git log</code>：歷史比一個畫面長，Git 改用分頁畫面顯示。</li>
<li>按 <code>q</code> 離開分頁畫面，回到 <code>PS&gt;</code> 打下一個指令。</li>
<li>打 <code>git log --oneline --graph</code>：一筆一行，左邊的線畫出分岔與合併。</li>
<li>打 <code>git show c21c8d7</code>：<code>-</code> 是舊內容，<code>+</code> 是新內容。</li>
<li>不想進分頁畫面：加 <code>--no-pager</code>，結果直接印在終端機。</li>
</ol>
</div>
</figure>

## 說明

| 想看什麼 | 終端機 | 會看到什麼 | 在 VS Code |
|---|---|---|---|
| 全部歷史 | `git log` | 每筆的完整代號、作者、時間、說明，新的在最上面 [G45] | **Source Control** 面板的 **Graph** 區（見 [存成一版](git-commit.md)） |
| 一筆一行 | `git log --oneline` | `c21c8d7 更新專案說明`：短代號＋說明 | 同上 |
| 分岔與合併 | `git log --oneline --graph` | 左邊多出星號和斜線畫的線。分岔來自 branch，後面的章才教（見[分支](../branch/git-branch.md)），這裡先認得圖就好 | 同上 |
| 只看最近幾筆 | `git log -2` | 最新的 2 筆 [G45] | — |
| 一筆改了什麼 | `git show c21c8d7` | 說明，加上改動：`-` 舊內容、`+` 新內容 [G46] | **Graph** 裡點一個 commit 展開改過的檔，再點檔案看差異 [V2] |
| 只看改了哪些檔 | `git show --stat c21c8d7` | 檔名和改了幾行，例如 `1 file changed` | 右鍵 commit → **Open Changes** 一次看全部 [V2] |
| 最新一筆 | `git show`（不寫代號＝HEAD，目前所在的那一版）[G46] | 同上，對象是最新一筆 | — |
| 離開分頁畫面 | 按 `q` | 回到 `PS>`，可以打下一個指令 | — |
| 不進分頁畫面 | `git --no-pager log --oneline` | 結果直接印在終端機 | — |

輸出只有一個畫面時直接印出，超過才停在分頁畫面（一頁一頁看的檢視器，通常是 less）[G49]。在終端機上，代號旁還會自動標出 `(HEAD -> main)` 這類 branch、tag 名稱 [G45]。

實測輸出（節錄）：

```text
$ git log --oneline --graph
*   49c7508 合併屋頂
|\
| * 78a6186 試做屋頂
* | c21c8d7 更新專案說明
|/
* 90a4054 加入柱網
* 3e193f9 初始版本

$ git show c21c8d7
commit c21c8d71d38730124d4e86df02fc2855b16b18dc
Author: tester <tester@example.invalid>
…
--- a/README.md
+++ b/README.md
@@ -1 +1 @@
-第一版
+第二版
```

## 常見狀況

- [存成一版（add、commit）](git-commit.md)
- [版本標籤（tag）](../github/git-tag.md)
- [回到之前的版本](git-undo.md)
- [分支（branch）](../branch/git-branch.md)
- [左下只剩代號的 detached 狀態](../branch/git-detached.md)

## 來源

- [G45] git-log — <https://git-scm.com/docs/git-log>（官方）
- [G46] git-show — <https://git-scm.com/docs/git-show>（官方）
- [G49] git-config（core.pager 一節）— <https://git-scm.com/docs/git-config>（官方）
- [V2] VS Code：Source Control History — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
