---
slug: git-rebase
type: concept
title: "重接分支（rebase）"
area: branch
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G70, G62, V1]
priority: P1
related: [git-branch, git-merge, git-divergent, conflict-rebase, git-rejected]
---

# 重接分支（rebase）

**rebase 把你的 commit 拆下來，重新接到最新的 main 後面，歷史變一直線。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="rebase：feature 的兩筆 commit 拆下來，接到 main 最新的 commit 後面，歷史變一直線；對照 merge 多一個合併 commit">
<path class="line" d="M90 90 H 200" data-s="2"/>
<path class="line" d="M200 90 H 400" data-s="4"/>
<circle class="node" cx="90" cy="90" r="10"/>
<text class="sub" x="90" y="65" text-anchor="middle">初始版本</text>
<text class="mono local" x="90" y="122" text-anchor="middle" data-s="=1">main</text>
<g data-s="2">
<circle class="node local" cx="200" cy="90" r="10" data-hl="2"/>
<text class="sub" x="200" y="65" text-anchor="middle">更新說明</text>
<text class="mono local" x="200" y="122" text-anchor="middle">main</text>
</g>
<g data-s="1-2">
<path class="line" d="M90 90 C 120 90, 140 200, 190 200 H 300"/>
<circle class="node" cx="200" cy="200" r="10"/>
<circle class="node" cx="300" cy="200" r="10"/>
</g>
<g data-s="=3">
<path class="thin" d="M90 90 C 120 90, 140 200, 190 200 H 300"/>
<circle class="thin" cx="200" cy="200" r="10"/>
<circle class="thin" cx="300" cy="200" r="10"/>
<path class="arrow ok flow" d="M206 188 C 230 150, 280 130, 296 104" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M306 188 C 330 150, 380 130, 396 104" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="372" y="160">拆下來，往前接</text>
</g>
<g data-s="1-3">
<text class="sub" x="200" y="232" text-anchor="middle">加入窗戶</text>
<text class="mono" x="200" y="254" text-anchor="middle">47caff9</text>
<text class="sub" x="300" y="232" text-anchor="middle">加入門</text>
<text class="mono" x="300" y="254" text-anchor="middle">641dade</text>
<text class="mono" x="322" y="205">feature</text>
</g>
<g data-s="4">
<circle class="node ok" cx="300" cy="90" r="11" data-hl="4"/>
<circle class="node ok" cx="400" cy="90" r="11" data-hl="4"/>
<text class="sub" x="300" y="65" text-anchor="middle">加入窗戶</text>
<text class="sub" x="400" y="65" text-anchor="middle">加入門</text>
<text class="mono ok" x="300" y="122" text-anchor="middle">4fc4b4f</text>
<text class="mono ok" x="400" y="122" text-anchor="middle">8c148ec</text>
<text class="mono" x="400" y="146" text-anchor="middle">feature</text>
<text class="sub ok" x="250" y="200" text-anchor="middle">一直線，沒有分岔</text>
</g>
<rect class="zone" x="480" y="16" width="224" height="268" rx="6"/>
<text x="592" y="40" text-anchor="middle">結果</text>
<g data-s="=1">
<text x="592" y="150" text-anchor="middle">feature 從初始版本分出</text>
<text class="sub" x="592" y="175" text-anchor="middle">上面有兩筆 commit</text>
</g>
<g data-s="=2">
<text x="592" y="150" text-anchor="middle">main 又多了一筆</text>
<text class="sub" x="592" y="175" text-anchor="middle">feature 落後了</text>
</g>
<g data-s="=3">
<text class="mono" x="592" y="150" text-anchor="middle">git rebase main</text>
<text class="sub" x="592" y="175" text-anchor="middle">在 feature 上打</text>
</g>
<g data-s="=4">
<use class="ok" xlink:href="#i-ok" x="564" y="70" width="56" height="56"/>
<text class="ok" x="592" y="150" text-anchor="middle">歷史一直線</text>
<text class="sub" x="592" y="175" text-anchor="middle">內容不變，代號換新</text>
</g>
<g data-s="5">
<text class="mono" x="592" y="72" text-anchor="middle">git merge main</text>
<path class="thin" d="M510 150 C 530 150, 540 110, 570 110 C 620 110, 640 150, 670 150"/>
<path class="thin" d="M510 150 C 530 150, 535 190, 560 190 H 610 C 640 190, 650 150, 670 150"/>
<circle class="node" cx="510" cy="150" r="7"/>
<circle class="node local" cx="570" cy="110" r="7"/>
<circle class="node" cx="560" cy="190" r="7"/>
<circle class="node" cx="610" cy="190" r="7"/>
<circle class="node" cx="670" cy="150" r="9" data-hl="5"/>
<text class="sub" x="592" y="236" text-anchor="middle">多一個合併 commit</text>
<text class="sub" x="592" y="258" text-anchor="middle">代號不變，歷史有分岔</text>
</g>
</svg>
<ol class="anim-steps">
<li>feature 從 main 的「初始版本」分出，上面有兩筆 commit。</li>
<li>之後 main 又多一筆「更新說明」，feature 落後了。</li>
<li>在 feature 上打 <code>git rebase main</code>：兩筆 commit 先拆下來。</li>
<li>重新接到最新的 main 後面：內容不變，代號換新，歷史一直線。</li>
<li>對照 <code>git merge main</code>：代號不變，但多一個合併 commit。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：看分岔的歷史，切到 feature 打 git rebase main，歷史變一直線；已 push 的 feature 再 push 被拒">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="56">PS&gt;</text><text class="t" x="48" y="56">git log --oneline --graph --all</text>
<text class="t" x="20" y="76">* 641dade 加入門</text>
<text class="t" x="20" y="96">* 47caff9 加入窗戶</text>
<text class="t" x="20" y="116">| * dc0df0c 更新說明</text>
<text class="t" x="20" y="136">|/</text>
<text class="t" x="20" y="156">* 3e193f9 初始版本</text>
<rect x="12" y="62" width="200" height="102" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="20" y="182">PS&gt;</text><text class="t" x="48" y="182">git switch feature</text>
<text class="t-prompt" x="20" y="202">PS&gt;</text><text class="t" x="48" y="202">git rebase main</text>
<text class="t-ok" x="20" y="222">Successfully rebased and updated refs/heads/feature.</text>
</g>
<rect x="12" y="188" width="400" height="42" rx="3" style="fill:none;stroke-width:2" data-hl="2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="248">PS&gt;</text><text class="t" x="48" y="248">git log --oneline --graph</text>
<text class="t-ok" x="20" y="268">* 8c148ec 加入門</text>
<text class="t-ok" x="20" y="288">* 4fc4b4f 加入窗戶</text>
<text class="t" x="20" y="308">* dc0df0c 更新說明</text>
<text class="t" x="20" y="328">* 3e193f9 初始版本</text>
</g>
<rect x="12" y="254" width="200" height="82" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="354">PS&gt;</text><text class="t" x="48" y="354">git push</text>
<text class="t-err" x="20" y="374" style="white-space:pre"> ! [rejected]        feature -&gt; feature (non-fast-forward)</text>
</g>
<rect x="12" y="360" width="440" height="22" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-at="1:0,-226 2:0,-158 3:0,-52">
<text class="t-prompt" x="20" y="400">PS&gt;</text><rect class="t-caret" x="50" y="390" width="7" height="13"/>
</g>
<g data-at="1:-240,-246 2:-50,-154 3:-250,-66">
<path class="v-cursor" transform="translate(470,366)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git log --oneline --graph --all</code>：feature 和 main 分岔了。</li>
<li>切到 feature，打 <code>git rebase main</code>，看到 <code>Successfully rebased</code>。</li>
<li>再看歷史：一直線，feature 的兩筆 commit 代號換新了。</li>
<li>feature 之前 push 過：直接 <code>git push</code> 會被拒。</li>
</ol>
</div>
</figure>

## 說明

rebase（重接：把 commit 換到新起點）會換掉 commit 代號 [G70]。

| 什麼時候用 | 在 VS Code 點哪裡 | 終端機 | 會看到什麼 |
|---|---|---|---|
| branch 開久了，想接上 main 的新進度 | —（只給終端機） | `git switch feature` 再 `git rebase main` | `Successfully rebased and updated refs/heads/feature.` |
| pull 時把自己的 commit 接到別人後面，不做合併 commit | **Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）打 **Git: Pull (Rebase)** [V1] | `git pull --rebase` [G62] | `Successfully rebased and updated refs/heads/main.` |
| rebase 到一半遇到衝突 | 見 [rebase 衝突的處理](../conflict/conflict-rebase.md) | 解完 `git add 檔名`、`git rebase --continue`；不做了 `git rebase --abort` [G70] | `CONFLICT (content): Merge conflict in README.md` |

| | merge | rebase |
|---|---|---|
| 歷史 | 多一個合併 commit，看得到分岔 | 一直線 |
| 你的 commit 代號 | 不變 | 換新（`47caff9` → `4fc4b4f`） |
| 適合 | 已 push、別人也在用的 branch | 還沒 push、只有你在用的 branch [V1] |

```text
$ git log --oneline --graph --all
* 641dade 加入門
* 47caff9 加入窗戶
| * dc0df0c 更新說明
|/
* 3e193f9 初始版本
$ git rebase main
Successfully rebased and updated refs/heads/feature.
$ git log --oneline --graph
* 8c148ec 加入門
* 4fc4b4f 加入窗戶
* dc0df0c 更新說明
* 3e193f9 初始版本
```

```text
$ git merge --no-edit main
Merge made by the 'ort' strategy.
…
$ git log --oneline --graph
*   67cdb04 Merge branch 'main' into feature-m
|\
| * dc0df0c 更新說明
* | 641dade 加入門
* | 47caff9 加入窗戶
|/
* 3e193f9 初始版本
```

!!! warning "已 push、別人也在用的 branch 不要 rebase"
    rebase 後再 push 會被拒（`! [rejected]`，實測）；強制 push 會蓋掉 GitHub 上的舊 commit，別人得手動修歷史 [G70]。改用 `git merge main`，見[合併分支（merge）](git-merge.md)。

## 常見狀況

- [分岔的 branch（divergent branches）](../github/git-divergent.md)（`pull.rebase` 的設定）
- [push 被拒（rejected、fetch first）](../github/git-rejected.md)
- [rebase 衝突的處理（continue、skip、abort）](../conflict/conflict-rebase.md)
- [合併分支（merge）](git-merge.md)
- [分支（branch）](git-branch.md)

## 來源

- [G70] git-rebase — <https://git-scm.com/docs/git-rebase>（官方）
- [G62] git-pull（`--rebase` 選項）— <https://git-scm.com/docs/git-pull>（官方）
- [V1] VS Code：Working with repositories and remotes（Pull with rebase 一節）— <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
