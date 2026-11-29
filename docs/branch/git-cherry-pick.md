---
slug: git-cherry-pick
type: concept
title: "挑選單一 commit（cherry-pick）"
area: branch
rhino: []
errors:
  - "error: could not apply"
  - "CONFLICT (content): Merge conflict in"
errors_when: "cherry-pick 時"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G67, V2]
priority: P1
related: [git-branch, git-merge, git-commit, git-conflict]
---

# 挑選單一 commit（cherry-pick）

**只要別條 branch 上的某一筆，用 cherry-pick 複製到目前這條，會得到新代號。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="cherry-pick：把 ai-try 上「修正錯字」那一筆複製到 main，得到新代號；衝突時可放棄或解完再繼續">
<text class="mono local" x="16" y="95">main</text>
<text class="mono" x="16" y="195">ai-try</text>
<path class="line" d="M110 90 H 480"/>
<path class="line" d="M480 90 H 640" data-s="3"/>
<path class="line" d="M110 90 C 150 90, 170 190, 230 190 H 420"/>
<path class="line" d="M420 190 H 600" data-s="3"/>
<circle class="node local" cx="110" cy="90" r="10"/>
<text class="sub" x="110" y="66" text-anchor="middle">初始版本</text>
<circle class="node" cx="280" cy="190" r="10"/>
<text class="mono sub" x="280" y="170" text-anchor="middle">df74452</text>
<text class="sub" x="280" y="222" text-anchor="middle">試新版面</text>
<circle class="node" cx="420" cy="190" r="10" data-hl="1"/>
<text class="mono sub" x="408" y="170" text-anchor="end">da6c002</text>
<text class="sub" x="420" y="222" text-anchor="middle">修正錯字</text>
<g data-s="2">
<path class="arrow ok flow" d="M428 178 C 440 140, 450 110, 468 100" marker-end="url(#a-arrow-ok)"/>
<circle class="node ok" cx="480" cy="90" r="12" data-hl="2"/>
<text class="mono ok" x="480" y="66" text-anchor="middle">2358f62</text>
<text class="sub ok" x="500" y="128">新代號，內容相同</text>
</g>
<g data-s="3">
<circle class="node" cx="600" cy="190" r="10"/>
<text class="sub" x="600" y="222" text-anchor="middle">支線改 README</text>
</g>
<g data-s="=3">
<path class="arrow bad" d="M606 178 C 616 150, 626 124, 634 106" marker-end="url(#a-arrow-bad)"/>
<circle class="node bad" cx="640" cy="90" r="12"/>
<text class="sub bad" x="640" y="66" text-anchor="middle">CONFLICT</text>
</g>
<g data-s="=4">
<circle class="thin" cx="640" cy="90" r="12"/>
<text class="sub" x="640" y="66" text-anchor="middle">取消了</text>
</g>
<g data-s="5">
<path class="arrow ok flow" d="M606 178 C 616 150, 626 124, 634 106" marker-end="url(#a-arrow-ok)"/>
<circle class="node ok" cx="640" cy="90" r="12" data-hl="5"/>
<text class="mono ok" x="640" y="66" text-anchor="middle">9cb6126</text>
</g>
<text x="360" y="258" text-anchor="middle" data-s="=1">只想要 ai-try 上「修正錯字」這一筆</text>
<text class="mono" x="360" y="284" text-anchor="middle" data-s="=1">git log --oneline ai-try</text>
<text class="mono ok" x="360" y="258" text-anchor="middle" data-s="=2">git cherry-pick da6c002</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=2">[main 2358f62] 修正錯字：複製成新的 commit</text>
<text class="mono bad" x="360" y="258" text-anchor="middle" data-s="=3">error: could not apply e97935a... 支線改 README</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=3">兩邊改了同一行：衝突，停在半路</text>
<text class="mono" x="360" y="258" text-anchor="middle" data-s="=4">git cherry-pick --abort</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=4">放棄，回到 cherry-pick 之前</text>
<text class="mono ok" x="360" y="258" text-anchor="middle" data-s="=5">git cherry-pick --continue --no-edit</text>
<text class="sub" x="360" y="284" text-anchor="middle" data-s="=5">解完衝突、git add 之後，繼續完成</text>
</svg>
<ol class="anim-steps">
<li>ai-try 有兩筆 commit，只想要「修正錯字」<code>da6c002</code> 這一筆。</li>
<li>在 main 打 <code>git cherry-pick da6c002</code>：複製成新的 commit <code>2358f62</code>。</li>
<li>兩邊改了同一行：出現 <code>error: could not apply</code>，停在半路。</li>
<li><code>git cherry-pick --abort</code>：放棄，回到 cherry-pick 之前。</li>
<li>或解完衝突、<code>git add</code>，再 <code>--continue</code> 完成。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：查 ai-try 的 commit 代號，cherry-pick 一筆得到新代號；衝突時 --abort，或解完 add 後 --continue">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="0.5" y="20" width="719" height="14" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<use xlink:href="#i-terminal" x="16" y="12" width="16" height="16" style="color:#cccccc"/>
<text class="t" x="38" y="25">PowerShell</text>
<text class="t-dim" x="640" y="23">—</text><text class="t-dim" x="666" y="23">☐</text><text class="t-dim" x="692" y="23">✕</text>
<text class="t-prompt" x="16" y="60">PS&gt;</text><text class="t" x="44" y="60">git log --oneline ai-try</text>
<text class="t" x="16" y="78">da6c002 修正錯字</text>
<text class="t" x="16" y="96">df74452 試新版面</text>
<text class="t" x="16" y="114">3e193f9 初始版本</text>
<rect x="10" y="64" width="112" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="16" y="138">PS&gt;</text><text class="t" x="44" y="138">git cherry-pick da6c002</text>
<text class="t" x="16" y="156">[main 2358f62] 修正錯字</text>
<rect x="10" y="142" width="158" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
<rect x="16" y="166" width="220" height="7" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="3">
<text class="t-prompt" x="16" y="192">PS&gt;</text><text class="t" x="44" y="192">git cherry-pick e97935a</text>
<text class="t-err" x="16" y="210">CONFLICT (content): Merge conflict in README.md</text>
<text class="t-err" x="16" y="228">error: could not apply e97935a... 支線改 README</text>
<rect x="10" y="214" width="318" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="3"/>
<rect x="16" y="238" width="300" height="7" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="264">PS&gt;</text><text class="t" x="44" y="264">git cherry-pick --abort</text>
<rect x="38" y="250" width="172" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="288">PS&gt;</text><text class="t" x="44" y="288">git cherry-pick e97935a</text>
<rect x="16" y="298" width="300" height="7" rx="2" style="fill:#3a3a3a"/>
<text class="t-prompt" x="16" y="324">PS&gt;</text><text class="t" x="44" y="324">git add README.md</text>
<rect x="38" y="310" width="130" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="5"/>
</g>
<g data-s="6">
<text class="t-prompt" x="16" y="342">PS&gt;</text><text class="t" x="44" y="342">git cherry-pick --continue --no-edit</text>
<text class="t" x="16" y="360">[main 9cb6126] 支線改 README</text>
<rect x="10" y="346" width="192" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="6"/>
<rect class="t-caret" x="16" y="376" width="7" height="13"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git log --oneline ai-try</code>，找到要的那一筆代號 <code>da6c002</code>。</li>
<li>打 <code>git cherry-pick da6c002</code>：出現 <code>[main 2358f62]</code>，新代號。</li>
<li>另一筆衝突了：<code>error: could not apply …</code>，停在半路。</li>
<li>不想處理：<code>git cherry-pick --abort</code>，回到之前。</li>
<li>要處理：再挑一次，打開 README.md 解完衝突，<code>git add README.md</code>。</li>
<li><code>git cherry-pick --continue --no-edit</code>：出現 <code>[main 9cb6126]</code> 就完成。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| 找那一筆的代號 | — | `git log --oneline ai-try` | `da6c002 修正錯字` |
| 複製到目前的 branch | **Source Control Graph** 裡那筆按右鍵 → **Cherry Pick** [V2] | `git cherry-pick da6c002` | `[main 2358f62] 修正錯字` |
| 衝突了，先不處理 | — | `git cherry-pick --abort` | 回到 cherry-pick 之前，`git log --oneline -1` 還是 `ebff3a1 主線改 README` |
| 衝突解完，繼續 | — | `git add README.md`，再 `git cherry-pick --continue --no-edit` | `[main 9cb6126] 支線改 README` |

只要別條 branch 的某一筆、不要整條合併時用它，例如修錯字那筆。複製出來是新的 commit，代號不同，原本那筆還在原來的 branch 上 [G67]。要整條接進來用 [merge](git-merge.md)。

實測輸出（節錄）：

```text
$ git log --oneline ai-try
da6c002 修正錯字
df74452 試新版面
3e193f9 初始版本
$ git cherry-pick da6c002
[main 2358f62] 修正錯字
…
$ git cherry-pick e97935a
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
error: could not apply e97935a... 支線改 README
hint: After resolving the conflicts, mark them with
hint: "git add/rm <pathspec>", then run
hint: "git cherry-pick --continue".
…
$ git cherry-pick --abort
$ git log --oneline -1
ebff3a1 主線改 README
```

## 常見狀況

- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)（衝突記號的樣子；放棄與繼續用上表的 cherry-pick 指令）
- [合併分支（merge）](git-merge.md)
- [分支（branch）](git-branch.md)

## 來源

- [G67] git-cherry-pick — <https://git-scm.com/docs/git-cherry-pick>（官方）
- [V2] VS Code：Source Control History — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
