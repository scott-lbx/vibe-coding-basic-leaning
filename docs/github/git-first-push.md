---
slug: git-first-push
type: problem
title: "第一次 push 失敗（src refspec、unrelated histories）"
area: github
rhino: []
errors:
  - "error: src refspec main does not match any"
  - "error: failed to push some refs to"
  - "fatal: refusing to merge unrelated histories"
errors_when: "第一次 push"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G2, G26, G27, L1]
priority: P1
related: [github-first-upload, git-setup, git-publish, git-rejected, git-conflict]
---

# 第一次 push 失敗（src refspec、unrelated histories）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="第一次 push 的兩種失敗：本機沒有 main，或兩邊各有一份不相干的歷史">
<text x="210" y="17" text-anchor="middle">本機</text>
<text x="570" y="17" text-anchor="middle">GitHub</text>
<text class="sub" x="16" y="86">情況一</text>
<text class="sub" x="16" y="220">情況二</text>
<rect class="zone" x="90" y="26" width="240" height="110" rx="6"/>
<rect class="zone" x="450" y="26" width="240" height="110" rx="6"/>
<rect class="zone" x="90" y="160" width="240" height="110" rx="6"/>
<rect class="zone" x="450" y="160" width="240" height="110" rx="6"/>
<rect class="box local" x="130" y="56" width="120" height="40" rx="6" data-hl="2"/>
<text class="mono" x="190" y="82" text-anchor="middle" data-s="1-2">master</text>
<text class="mono ok" x="190" y="82" text-anchor="middle" data-s="3">main</text>
<text class="sub" x="190" y="120" text-anchor="middle">本機主線名稱</text>
<use class="remote" xlink:href="#i-cloud" x="478" y="48" width="56" height="56"/>
<path class="arrow" d="M256 76 H 444" marker-end="url(#a-arrow)" data-s="1-2"/>
<text class="mono" x="350" y="66" text-anchor="middle" data-s="1-2">push main</text>
<g data-s="=2">
<use class="bad" xlink:href="#i-no" x="334" y="84" width="32" height="32"/>
<text class="sub bad" x="390" y="130" text-anchor="middle">找不到 main</text>
</g>
<g data-s="3">
<path class="arrow ok flow" d="M256 76 H 444" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="350" y="66" text-anchor="middle">改名再 push</text>
<text class="mono ok" x="610" y="82" text-anchor="middle">main</text>
<use class="ok" xlink:href="#i-ok" x="596" y="94" width="28" height="28"/>
</g>
<g data-s="4">
<path class="line" d="M130 232 H 200"/>
<circle class="node local" cx="130" cy="232" r="9"/>
<circle class="node local" cx="200" cy="232" r="9"/>
<text class="sub" x="165" y="260" text-anchor="middle">git init 的歷史</text>
<use class="remote" xlink:href="#i-cloud" x="600" y="176" width="56" height="56"/>
<circle class="node remote" cx="530" cy="210" r="9"/>
<text class="sub" x="530" y="250" text-anchor="middle">Add a README</text>
</g>
<g data-s="=5">
<path class="arrow bad" d="M518 210 H 300" marker-end="url(#a-arrow-bad)"/>
<use class="bad" xlink:href="#i-no" x="374" y="216" width="32" height="32"/>
<text class="sub bad" x="390" y="200" text-anchor="middle">拒絕合併</text>
</g>
<g data-s="6">
<path class="arrow ok flow" d="M518 210 H 296" marker-end="url(#a-arrow-ok)"/>
<path class="line" d="M200 232 L 280 210"/>
<circle class="node ok" cx="280" cy="210" r="11"/>
<text class="sub ok" x="390" y="200" text-anchor="middle">合在一起再 push</text>
</g>
</svg>
<ol class="anim-steps">
<li>情況一：本機要把 <code>main</code> 推上 GitHub。</li>
<li>本機還沒 commit，或主線叫 <code>master</code>：找不到 <code>main</code>，push 失敗。</li>
<li>先 commit，再用 <code>git branch -M main</code> 改名，然後 push。</li>
<li>情況二：GitHub 建 repo 勾了 <b>Add a README</b>，本機又 <code>git init</code>。</li>
<li>兩邊是互不相干的兩份歷史，pull 時 Git 拒絕合併。</li>
<li>同一個專案就加 <code>--allow-unrelated-histories</code> 合併，再 push。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：push 找不到 main 時改名再 push；unrelated histories 時加參數 pull 再 push">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#1f1f1f"/>
<rect x="0.5" y="20" width="719" height="14" style="fill:#1f1f1f"/>
<rect x="8" y="6" width="170" height="28" rx="4" style="fill:#0c0c0c"/>
<use xlink:href="#i-terminal" x="16" y="12" width="16" height="16" style="color:#cccccc"/>
<text class="t" x="38" y="25">PowerShell</text>
<text class="t-dim" x="640" y="23">—</text><text class="t-dim" x="666" y="23">☐</text><text class="t-dim" x="692" y="23">✕</text>
<g data-s="1-3">
<text class="t-prompt" x="16" y="60">PS&gt;</text><text class="t" x="48" y="60">git push -u origin main</text>
<text class="t-err" x="16" y="80">error: src refspec main does not match any</text>
<text class="t-err" x="16" y="100">error: failed to push some refs to '...'</text>
<rect x="10" y="66" width="312" height="40" rx="3" style="fill:none;stroke-width:1.5" data-hl="1"/>
<g data-s="2">
<text class="t-prompt" x="16" y="120">PS&gt;</text><text class="t" x="48" y="120">git branch --show-current</text>
<text class="t" x="16" y="140">master</text>
<rect x="10" y="127" width="58" height="19" rx="3" style="fill:none;stroke-width:1.5" data-hl="2"/>
</g>
<g data-s="3">
<text class="t-prompt" x="16" y="160">PS&gt;</text><text class="t" x="48" y="160">git branch -M main</text>
<text class="t-prompt" x="16" y="180">PS&gt;</text><text class="t" x="48" y="180">git push -u origin main</text>
<rect x="16" y="192" width="260" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="16" y="208" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="60">PS&gt;</text><text class="t" x="48" y="60">git push -u origin main</text>
<text class="t-err" x="16" y="80"> ! [rejected]        main -&gt; main (fetch first)</text>
<text class="t-prompt" x="16" y="100">PS&gt;</text><text class="t" x="48" y="100">git pull origin main</text>
<text class="t-err" x="16" y="120">fatal: refusing to merge unrelated histories</text>
<rect x="10" y="106" width="322" height="20" rx="3" style="fill:none;stroke-width:1.5" data-hl="4"/>
<g data-s="5">
<text class="t-prompt" x="16" y="140">PS&gt;</text><text class="t" x="48" y="140">git pull origin main --allow-unrelated-histories --no-edit</text>
<rect x="16" y="152" width="240" height="8" rx="2" style="fill:#3a3a3a"/>
<text class="t-prompt" x="16" y="180">PS&gt;</text><text class="t" x="48" y="180">git push -u origin main</text>
<rect x="16" y="192" width="260" height="8" rx="2" style="fill:#3a3a3a"/>
<rect class="t-caret" x="16" y="210" width="7" height="13"/>
</g>
</g>
<g data-at="1:-110,-62 2:-374,-6 3:-240,38 4:-104,-24">
<path class="v-cursor" transform="translate(440,146)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git push -u origin main</code>，出現 <code>src refspec main …</code>。</li>
<li>打 <code>git branch --show-current</code>，印出 <code>master</code>。</li>
<li>打 <code>git branch -M main</code> 改名，再 push 一次。</li>
<li>另一種情況：push 被拒，pull 出現 <code>unrelated histories</code>。</li>
<li>加 <code>--allow-unrelated-histories</code> 再 pull，然後 push。</li>
</ol>
</div>
</figure>

## 你會看到

本機資料夾第一次接上 GitHub 時，會看到其中一種：

```text
$ git push -u origin main
error: src refspec main does not match any
error: failed to push some refs to '...'
```

```text
$ git push -u origin main
 ! [rejected]        main -> main (fetch first)
$ git pull origin main
fatal: refusing to merge unrelated histories
```

## 原因

src refspec：本機還沒有任何 commit，或本機主線叫 `master`（Git for Windows 的預設 [L1]）不叫 `main`。unrelated histories：GitHub 建 repo 時勾了 **Add a README**（介面名未驗證），本機又自己 `git init`，兩邊是互不相干的兩份歷史 [G26]。

## 解法

1. 還沒 commit 過就先 commit 一次：VS Code 按 **Commit**，或終端機 `git add .`、`git commit -m "初始化專案"`。
2. 終端機打 `git branch --show-current`，印出 `master` 就照第一段指令改名成 `main` 再 push。
3. unrelated histories，而且確定 GitHub 上的是同一個專案：照第二段指令把兩份歷史合在一起再 push。
4. 合併時出現衝突，照 [文字檔衝突](../conflict/git-conflict.md) 處理完再 push。

```powershell
git branch --show-current
git branch -M main
git push -u origin main
```

```powershell
git pull origin main --allow-unrelated-histories --no-edit
git push -u origin main
```

## 預防

接既有資料夾時，照[第一次上傳到 GitHub](github-first-upload.md) 在 GitHub 上建空的 repo（不勾 **Add a README**），並先照 [Git 安裝與初次設定](../git/git-setup.md) 把主線預設改成 `main`。

## 來源

- [G2] Git：git-init — <https://git-scm.com/docs/git-init>（官方）
- [G26] Tower：fatal: refusing to merge unrelated histories — <https://www.git-tower.com/learn/git/faq/fatal-refusing-to-merge-unrelated-histories>（單一來源）
- [G27] src refspec does not match any — <https://jeffbailey.us/blog/2026/09/20/git-src-refspec-does-not-match-any>（單一來源）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
