---
slug: git-tag
type: concept
title: "版本標籤（tag）"
area: github
rhino: []
errors: ["fatal: tag 'v1.0' already exists"]
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-29
sources: [G46, G47, G60]
priority: P1
related: [github-push, github-remote, git-log, git-commit, git-publish, git-detached]
---

# 版本標籤（tag）

**tag 替一筆 commit 取好記的名字，例如交件版 v1.0；要另外 push。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="tag 是貼在 commit 上的名字：git tag 建立，一般 push 不會帶上，要 push tag 名稱或 --tags，tag -d 只刪本機">
<rect class="zone" x="16" y="40" width="330" height="196" rx="6" data-hl="1"/>
<text x="181" y="30" text-anchor="middle">本機</text>
<rect class="zone" x="374" y="40" width="330" height="196" rx="6" data-hl="4"/>
<text x="539" y="30" text-anchor="middle">遠端（GitHub）</text>
<path class="line" d="M60 150 H 280"/>
<circle class="node local" cx="60" cy="150" r="10"/>
<circle class="node local" cx="130" cy="150" r="10"/>
<circle class="node local" cx="200" cy="150" r="10"/>
<circle class="node local" cx="280" cy="150" r="12"/>
<text class="mono" x="60" y="178" text-anchor="middle">3e193f9</text>
<text class="mono" x="130" y="178" text-anchor="middle">90a4054</text>
<text class="mono" x="200" y="178" text-anchor="middle">c21c8d7</text>
<text class="mono" x="280" y="178" text-anchor="middle">49c7508</text>
<text class="sub" x="181" y="212" text-anchor="middle" data-s="=1">代號像 49c7508，不好記</text>
<g data-s="2-5">
<path class="line" d="M280 116 V 138"/>
<rect class="box" x="248" y="92" width="64" height="24" rx="4" data-hl="2"/>
<text class="mono local" x="280" y="109" text-anchor="middle">v1.0</text>
</g>
<g data-s="3">
<path class="line" d="M280 90 V 92"/>
<rect class="box" x="220" y="50" width="120" height="40" rx="4" data-hl="3"/>
<text class="mono local" x="280" y="66" text-anchor="middle">v1.1</text>
<text class="sub" x="280" y="83" text-anchor="middle">tester・期中交件</text>
</g>
<g data-s="6">
<path class="line" d="M280 90 V 138"/>
<use class="mute" xlink:href="#i-trash" x="160" y="58" width="32" height="32"/>
<text class="sub" x="176" y="110" text-anchor="middle">v1.0 刪掉了</text>
</g>
<path class="line" d="M418 150 H 488"/>
<path class="line" d="M488 150 H 638" data-s="4"/>
<circle class="node remote" cx="418" cy="150" r="10"/>
<circle class="node remote" cx="488" cy="150" r="10"/>
<text class="mono" x="418" y="178" text-anchor="middle">3e193f9</text>
<text class="mono" x="488" y="178" text-anchor="middle">90a4054</text>
<g data-s="4">
<circle class="node remote" cx="558" cy="150" r="10"/>
<circle class="node remote" cx="638" cy="150" r="12"/>
<text class="mono" x="558" y="178" text-anchor="middle">c21c8d7</text>
<text class="mono" x="638" y="178" text-anchor="middle">49c7508</text>
</g>
<text class="sub" x="539" y="212" text-anchor="middle" data-s="=4">commit 上來了，tag 沒有</text>
<g data-s="5">
<path class="line" d="M638 116 V 138"/>
<rect class="box" x="606" y="92" width="64" height="24" rx="4" data-hl="6"/>
<text class="mono remote" x="638" y="109" text-anchor="middle">v1.0</text>
<path class="line" d="M638 90 V 92"/>
<rect class="box" x="578" y="50" width="120" height="40" rx="4"/>
<text class="mono remote" x="638" y="66" text-anchor="middle">v1.1</text>
<text class="sub" x="638" y="83" text-anchor="middle">tester・期中交件</text>
</g>
<text class="sub" x="539" y="212" text-anchor="middle" data-s="6">遠端的 v1.0 還在</text>
<path class="arrow remote flow" d="M300 222 H 410" marker-end="url(#a-arrow-remote)" data-s="4-5"/>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=1">git log --oneline</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=1">每筆 commit 只有一串代號</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=2">git tag v1.0</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=2">輕量 tag：只是一個名字</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=3">git tag -a v1.1 -m "期中交件"</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=3">附註 tag：多記作者、日期、說明</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=4">git push</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=4">只送 commit，tag 不會跟著上去</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="=5">git push origin v1.0　／　git push origin --tags</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="=5">送一個 tag，或一次送全部</text>
<text class="mono" x="360" y="262" text-anchor="middle" data-s="6">git tag -d v1.0</text>
<text class="sub" x="360" y="286" text-anchor="middle" data-s="6">只刪本機；遠端的 v1.0 要另外處理</text>
</svg>
<ol class="anim-steps">
<li>歷史裡每筆 commit 只有一串代號，交件時很難說清楚是哪一版。</li>
<li><code>git tag v1.0</code>：在最新那筆貼上名字，這是輕量 tag。</li>
<li><code>git tag -a v1.1 -m "期中交件"</code>：附註 tag，多記作者、日期、說明。</li>
<li>一般 <code>git push</code> 只送 commit，遠端看不到 tag。</li>
<li><code>git push origin v1.0</code> 送一個；<code>--tags</code> 一次送全部。</li>
<li><code>git tag -d v1.0</code> 只刪本機的 tag，遠端那個還在。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：建立兩個 tag、log 看到 tag 名稱、push 不帶 tag、push origin v1.0、push --tags、tag -d">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<text x="38" y="22">PowerShell</text>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<g>
<text class="t-prompt" x="16" y="56">PS&gt;</text><text class="t" x="48" y="56">git tag v1.0</text>
<text class="t-prompt" x="16" y="74">PS&gt;</text><text class="t" x="48" y="74">git tag -a v1.1 -m "期中交件"</text>
<text class="t-prompt" x="16" y="92">PS&gt;</text><text class="t" x="48" y="92">git tag</text>
<text class="t" x="16" y="110">v1.0</text>
<text class="t" x="16" y="128">v1.1</text>
<rect x="10" y="42" width="290" height="92" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="1"/>
</g>
<g data-s="2">
<text class="t-prompt" x="16" y="146">PS&gt;</text><text class="t" x="48" y="146">git log --oneline --decorate -3</text>
<text class="t" x="16" y="164">49c7508 (HEAD -&gt; main, tag: v1.1, tag: v1.0) 合併屋頂</text>
<text class="t-dim" x="16" y="182">…</text>
<rect x="10" y="150" width="380" height="20" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="2"/>
</g>
<g data-s="3">
<text class="t-prompt" x="16" y="200">PS&gt;</text><text class="t" x="48" y="200">git push</text>
<text class="t" x="16" y="218">To https://github.com/&lt;帳號&gt;/&lt;repo&gt;.git</text>
<text class="t" x="40" y="236">90a4054..49c7508</text><text class="t" x="172" y="236">main -&gt; main</text>
<rect x="10" y="186" width="300" height="56" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="3"/>
</g>
<g data-s="4">
<text class="t-prompt" x="16" y="254">PS&gt;</text><text class="t" x="48" y="254">git push origin v1.0</text>
<text class="t" x="16" y="272">To https://github.com/&lt;帳號&gt;/&lt;repo&gt;.git</text>
<text class="t" x="24" y="290">* [new tag]</text><text class="t" x="160" y="290">v1.0 -&gt; v1.0</text>
<rect x="10" y="240" width="300" height="56" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="4"/>
</g>
<g data-s="5">
<text class="t-prompt" x="16" y="308">PS&gt;</text><text class="t" x="48" y="308">git push origin --tags</text>
<text class="t" x="16" y="326">To https://github.com/&lt;帳號&gt;/&lt;repo&gt;.git</text>
<text class="t" x="24" y="344">* [new tag]</text><text class="t" x="160" y="344">v1.1 -&gt; v1.1</text>
<rect x="10" y="294" width="300" height="56" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="5"/>
</g>
<g data-s="6">
<text class="t-prompt" x="16" y="362">PS&gt;</text><text class="t" x="48" y="362">git tag -d v1.0</text>
<text class="t" x="16" y="380">Deleted tag 'v1.0' (was 49c7508)</text>
<rect x="10" y="348" width="270" height="38" rx="3" style="fill:none;stroke:none" stroke-width="1.5" data-hl="6"/>
<text class="t-prompt" x="16" y="404">PS&gt;</text>
<rect class="t-caret" x="48" y="394" width="7" height="13"/>
</g>
<g data-s="3">
<rect class="m-box" x="470" y="200" width="230" height="130" rx="6"/>
<text class="m-t" x="486" y="224">遠端的 tag</text>
<line class="m-sep" x1="480" y1="234" x2="690" y2="234"/>
<text class="m-t" x="486" y="258" data-s="=3">（沒有）</text>
<rect class="v-row" x="480" y="244" width="70" height="22" rx="3" data-hl="6"/>
<text class="m-t" x="490" y="259" data-s="4">v1.0</text>
<text class="m-t" x="490" y="283" data-s="5">v1.1</text>
<text class="m-t" x="486" y="314" data-s="6">本機刪了，遠端的 v1.0 還在</text>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git tag v1.0</code> 和 <code>git tag -a v1.1 -m "期中交件"</code>；<code>git tag</code> 列出兩個。</li>
<li><code>git log --oneline --decorate</code>：代號旁出現 <code>tag: v1.1, tag: v1.0</code>。</li>
<li>一般 <code>git push</code> 只送 commit，遠端還沒有任何 tag。</li>
<li><code>git push origin v1.0</code>：出現 <code>[new tag]</code>，只送這一個。</li>
<li><code>git push origin --tags</code>：把遠端還沒有的 tag 一次送上去。</li>
<li><code>git tag -d v1.0</code> 只刪本機；遠端的 v1.0 還在。</li>
</ol>
</div>
</figure>

## 說明

| 什麼時候用 | 終端機 | 會看到什麼 |
|---|---|---|
| 交作業、發表前，把這一版記下來（輕量 tag：只是名字，給自己臨時標記）[G47] | `git tag v1.0` | 沒有輸出；`git log --oneline --decorate` 的代號旁出現 `tag: v1.0` |
| 正式版本，要留下誰、何時、為什麼（附註 tag）[G47] | `git tag -a v1.1 -m "期中交件"` | `git show v1.1` 最上面多出 `Tagger:` 和「期中交件」[G47] |
| 列出所有 tag | `git tag` | 一行一個：`v1.0`、`v1.1` |
| 看某個 tag 那一版改了什麼 | `git show v1.1` | tag 的說明，加上它指的那筆 commit [G46] |
| 送一個 tag 上 GitHub（origin 見[遠端 repo](github-remote.md)） | `git push origin v1.0` | `* [new tag]`、`v1.0 -> v1.0` |
| 送全部 tag | `git push origin --tags` | 遠端還沒有的 tag 全部送上去 [G60] |
| 刪掉本機的 tag | `git tag -d v1.0` | `Deleted tag 'v1.0' (was 49c7508)` |
| 同一個名字再建一次 | `git tag v1.0` | `fatal: tag 'v1.0' already exists`：換個名字 |
| 在 VS Code 操作 | — | 官方文件沒寫 tag 的按鈕，在 VS Code 的終端機打指令 |
| 回去看 tag 那一版 | `git switch --detach v1.1` | `HEAD detached at v1.1`，見 [左下只剩代號的 detached 狀態](../branch/git-detached.md) |

一般 `git push` 不帶 tag，要另外推 [G60]。

!!! warning "已 push 的 tag 不要改"
    `git push origin --delete v1.0` 刪掉 GitHub 上的 tag，已拿到的人不會跟著改 [G47]；打錯就另打新名字，如 v1.0.1。

實測輸出（節錄；實測的遠端是本機資料夾，這裡換成 GitHub 網址的寫法）：

```text
$ git push
To https://github.com/<帳號>/<repo>.git
   90a4054..49c7508  main -> main
$ git ls-remote --tags origin
（沒有輸出：遠端還沒有任何 tag）

$ git push origin v1.0
To https://github.com/<帳號>/<repo>.git
 * [new tag]         v1.0 -> v1.0

$ git tag -d v1.0
Deleted tag 'v1.0' (was 49c7508)
$ git ls-remote --tags origin（遠端的 v1.0 還在）
49c7508d48abebdacec25fc4dc9273d2a8edf3ad	refs/tags/v1.0
…
```

## 常見狀況

- [commit 歷史查詢（log、show）](../git/git-log.md)
- [GitHub 上看不到 commit（Publish、Sync Changes）](git-publish.md)
- [左下只剩代號的 detached 狀態](../branch/git-detached.md)

## 來源

- [G46] git-show — <https://git-scm.com/docs/git-show>（官方）
- [G47] git-tag — <https://git-scm.com/docs/git-tag>（官方）
- [G60] git-push（--tags）— <https://git-scm.com/docs/git-push>（官方）
