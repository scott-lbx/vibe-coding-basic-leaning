---
slug: conflict-why
type: concept
title: "衝突的成因（CONFLICT）"
area: conflict
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G65, G62, G70, G66, G67, V3]
priority: P1
related: [git-conflict, git-conflict-gh, conflict-merge, conflict-rebase, conflict-stash, conflict-prevent, git-branch]
---

# 衝突的成因（CONFLICT）

**兩邊改了同一個檔的同一段，Git 不知道要留哪個，就停下來讓你選。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="兩條 branch 合併：改不同檔或同檔不同段會自動合併，改同一段或改 .gh 檔會衝突">
<text class="sub" x="174" y="30" text-anchor="middle">從同一版分出來的兩條 branch</text>
<rect class="box local" x="24" y="44" width="300" height="100" rx="6" data-hl="3"/>
<text class="sub local" x="40" y="68">main（目前所在）</text>
<rect class="box remote" x="24" y="170" width="300" height="100" rx="6" data-hl="3"/>
<text class="sub remote" x="40" y="194">b1（要合進來）</text>
<text x="40" y="112" data-s="=1">README.md：樓層數 8</text>
<text x="40" y="238" data-s="=1">notes.txt：加一行</text>
<text x="40" y="112" data-s="2-3">README.md 第 2 行：樓層數 8</text>
<text x="40" y="238" data-s="=2">README.md 第 6 行：玻璃帷幕</text>
<text x="40" y="238" data-s="=3">README.md 第 2 行：樓層數 4</text>
<g data-s="4">
<use class="local" xlink:href="#i-file-gh" x="40" y="84" width="40" height="40"/>
<text x="90" y="112">site.gh：改過</text>
<use class="remote" xlink:href="#i-file-gh" x="40" y="210" width="40" height="40"/>
<text x="90" y="238">site.gh：改過</text>
</g>
<path class="arrow local" d="M326 92 C 390 92, 400 140, 456 140" marker-end="url(#a-arrow-local)"/>
<path class="arrow remote" d="M326 218 C 390 218, 400 170, 456 170" marker-end="url(#a-arrow-remote)"/>
<text class="mono" x="390" y="160" text-anchor="middle">git merge b1</text>
<rect class="box" x="460" y="44" width="236" height="226" rx="6"/>
<g data-s="1-2">
<use class="ok" xlink:href="#i-ok" x="550" y="64" width="56" height="56"/>
<text class="big ok" x="578" y="156" text-anchor="middle">自動合併</text>
<text class="sub" x="578" y="236" text-anchor="middle">Merge made by the 'ort' strategy.</text>
</g>
<text class="sub" x="578" y="190" text-anchor="middle" data-s="=1">兩個改動都留下</text>
<text class="sub" x="578" y="190" text-anchor="middle" data-s="=2">樓層數 8＋玻璃帷幕</text>
<g data-s="3">
<use class="bad" xlink:href="#i-warn" x="550" y="64" width="56" height="56"/>
<text class="big bad" x="578" y="156" text-anchor="middle">CONFLICT</text>
</g>
<text class="sub" x="578" y="190" text-anchor="middle" data-s="=3">要留 8 還是 4？</text>
<text class="sub bad" x="578" y="236" text-anchor="middle" data-s="=3">停下來讓你選</text>
<text class="sub" x="578" y="190" text-anchor="middle" data-s="4">二進位檔，Git 看不懂內容</text>
<text class="sub bad" x="578" y="236" text-anchor="middle" data-s="4">Cannot merge binary files</text>
</svg>
<ol class="anim-steps">
<li>兩邊改的是不同檔：Git 自動合併，兩個改動都留下。</li>
<li>同一個檔、不同段落（第 2 行與第 6 行）：也自動合併。</li>
<li>同一個檔的同一段：Git 不知道要留 8 還是 4，停下來標出 CONFLICT。</li>
<li>.gh 是二進位檔（不是純文字的檔）：兩邊都改就一定衝突。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：改不同檔與不同段的 merge 成功；改同一段的 merge 與 pull 出現 CONFLICT；git status 顯示 both modified">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="58">PS&gt;</text><text class="t" x="48" y="58">git merge b1 -m "合併 b1"</text>
<text class="t-dim" x="430" y="58"># 兩邊改不同檔</text>
<text class="t-ok" x="20" y="78">Merge made by the 'ort' strategy.</text>
<text class="t-dim" x="20" y="98">notes.txt | 1 +</text>
<rect x="12" y="64" width="260" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="20" y="128">PS&gt;</text><text class="t" x="48" y="128">git merge b1 -m "合併 b1"</text>
<text class="t-dim" x="430" y="128"># 同一個檔、不同段落</text>
<text class="t" x="20" y="148">Auto-merging README.md</text>
<text class="t-ok" x="20" y="168">Merge made by the 'ort' strategy.</text>
</g>
<rect x="12" y="134" width="260" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="198">PS&gt;</text><text class="t" x="48" y="198">git merge b1</text>
<text class="t-dim" x="430" y="198"># 同一個檔、同一段</text>
<text class="t" x="20" y="218">Auto-merging README.md</text>
<text class="t-err" x="20" y="238">CONFLICT (content): Merge conflict in README.md</text>
<text class="t-err" x="20" y="258">Automatic merge failed; fix conflicts and then commit the result.</text>
</g>
<rect x="12" y="224" width="460" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="288">PS&gt;</text><text class="t" x="48" y="288">git pull</text>
<text class="t-dim" x="430" y="288"># 遠端也改了同一段</text>
<text class="t" x="20" y="308">Auto-merging README.md</text>
<text class="t-err" x="20" y="328">CONFLICT (content): Merge conflict in README.md</text>
</g>
<rect x="12" y="314" width="340" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-s="5">
<text class="t-prompt" x="20" y="358">PS&gt;</text><text class="t" x="48" y="358">git status</text>
<text class="t" x="20" y="378">Unmerged paths:</text>
<text class="t-err" x="60" y="398">both modified:   README.md</text>
</g>
<rect x="52" y="384" width="190" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="5"/>
</svg>
<ol class="anim-steps">
<li>改不同檔：打 <code>git merge b1</code>，看到 <code>Merge made by …</code> 就合好了。</li>
<li>同一個檔、不同段落：先 <code>Auto-merging</code>，一樣合好。</li>
<li>同一段：出現紅字 <code>CONFLICT</code>，合併停在一半。</li>
<li><code>git pull</code> 也一樣：遠端改了同一段，pull 時衝突。</li>
<li>打 <code>git status</code>：衝突的檔標成 <code>both modified</code>。</li>
</ol>
</div>
</figure>

## 說明

| 兩邊改了什麼 | 結果 | 實測看到 |
|---|---|---|
| 不同檔 | 自動合併 | `Merge made by the 'ort' strategy.` |
| 同一個檔、不同段落 | 自動合併 | `Auto-merging README.md`，接著 `Merge made by …` |
| 同一個檔、同一段 | 衝突 | `CONFLICT (content): Merge conflict in README.md` |
| .gh 等二進位檔（不是純文字的檔） | 兩邊都改就衝突 | `warning: Cannot merge binary files: site.gh (HEAD vs. b2)` |

| 什麼時候會遇到 | 這個指令在做什麼 | 衝突時會怎樣 | 怎麼處理 |
|---|---|---|---|
| `git merge b1` | 把 b1 這條 branch 合進目前的 branch（見[合併分支](../branch/git-merge.md)） | 停在一半，檔案出現衝突記號（實測） | [merge 衝突的處理](conflict-merge.md) |
| `git pull`（VS Code 的 **Sync Changes** 也會 pull） | 先下載 GitHub 上的新 commit，再合進來 [G62] | 和 merge 一樣停在一半（實測，已設 `pull.rebase false`） | [merge 衝突的處理](conflict-merge.md)；pull 失敗見[分岔的 branch](../github/git-divergent.md) |
| `git rebase main` | 把你的 commit 搬到 main 最新那一版後面，一筆一筆重做（見[重接分支](../branch/git-rebase.md)） | 停在出問題的那筆 commit [G70] | [rebase 衝突的處理](conflict-rebase.md) |
| `git stash pop` | 把先收起來（stash）的修改拿回來 | 拿回失敗，收起來的那份不會刪掉 [G66] | [stash 的衝突（stash pop）](conflict-stash.md) |
| `git cherry-pick <代號>` | 把某一筆 commit 的改動複製到目前的 branch | 停下來，檔案出現 `<<<<<<<` 記號 [G67] | 放棄與繼續見[挑選單一 commit](../branch/git-cherry-pick.md)；記號讀法見[文字檔衝突](git-conflict.md) |

Git 只在兩邊碰到同一段時才停下來，其他改動會自動合併 [G65]。衝突不是壞掉，是 Git 在問你要留哪個；VS Code 會把這些檔列在 **Merge Changes** 區 [V3]。想少遇到，見[衝突的預防](conflict-prevent.md)。

實測輸出（節錄）：

```text
$ git merge b1
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.

$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   README.md
```

## 常見狀況

- [文字檔衝突（<<<<<<< 與 =======）](git-conflict.md)
- [.gh 檔衝突（Cannot merge binary files）](git-conflict-gh.md)
- [分岔的 branch（divergent branches）](../github/git-divergent.md)

## 來源

- [G65] git-merge（HOW CONFLICTS ARE PRESENTED 一節）— <https://git-scm.com/docs/git-merge>（官方）
- [G62] git-pull — <https://git-scm.com/docs/git-pull>（官方）
- [G70] git-rebase — <https://git-scm.com/docs/git-rebase>（官方）
- [G66] git-stash — <https://git-scm.com/docs/git-stash>（官方）
- [G67] git-cherry-pick — <https://git-scm.com/docs/git-cherry-pick>（官方）
- [V3] VS Code：Resolve merge conflicts — <https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts>（官方）
