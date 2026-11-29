---
slug: github-share
type: concept
title: "repo 共用與 Pull Request"
area: branch
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G12, V1, G60, G62, L1]
priority: P2
related: [git-branch, git-merge, git-commit, github-pull, github-push, git-rejected, git-conflict, git-repo-not-found]
---

# repo 共用與 Pull Request

**協作者能直接 push；Pull Request（請對方合併的申請）讓改動先被看過再合進 main。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="邀請協作者後對方可直接 push；也可以把 branch 開成 Pull Request，看過改動再合進 main">
<rect class="zone" x="16" y="16" width="160" height="270" rx="6"/>
<text x="96" y="40" text-anchor="middle">你</text>
<use class="local" xlink:href="#i-user" x="64" y="100" width="64" height="64"/>
<rect class="zone" x="196" y="16" width="328" height="270" rx="6"/>
<text class="remote" x="360" y="40" text-anchor="middle">GitHub repo</text>
<rect class="zone" x="544" y="16" width="160" height="270" rx="6"/>
<text x="624" y="40" text-anchor="middle">協作者</text>
<use class="local" xlink:href="#i-user" x="592" y="100" width="64" height="64" data-hl="1"/>
<path class="thin" d="M130 70 H 586" style="stroke-dasharray:5 4"/>
<text class="sub" x="360" y="62" text-anchor="middle">邀請</text>
<text class="mono" x="624" y="195" text-anchor="middle" data-s="=1">Pending</text>
<text class="sub ok" x="624" y="195" text-anchor="middle" data-s="2">可直接 push</text>
<path class="line" d="M220 200 H 500"/>
<text class="sub" x="220" y="225">main</text>
<circle class="node" cx="240" cy="200" r="10"/>
<circle class="node" cx="300" cy="200" r="10"/>
<circle class="node local" cx="360" cy="200" r="10" data-s="2"/>
<path class="arrow local flow" d="M590 160 C 540 180, 420 200, 374 200" marker-end="url(#a-arrow-local)" data-s="=2"/>
<g data-s="3">
<path class="thin" d="M360 200 C 380 150, 390 130, 410 130 H 450"/>
<circle class="node local" cx="410" cy="130" r="9"/>
<circle class="node local" cx="450" cy="130" r="9"/>
<text class="sub" x="430" y="108" text-anchor="middle">Pull Request</text>
</g>
<g data-s="4">
<use class="mute" xlink:href="#i-search" x="296" y="100" width="40" height="40" data-hl="4"/>
<text class="sub" x="316" y="160" text-anchor="middle">Files changed</text>
</g>
<g data-s="5">
<path class="arrow ok" d="M458 136 C 472 155, 472 172, 470 186" marker-end="url(#a-arrow-ok)"/>
<circle class="node ok" cx="470" cy="200" r="12"/>
<text class="sub ok" x="470" y="232" text-anchor="middle">合進 main</text>
<text class="sub" x="360" y="268" text-anchor="middle">大家按 Sync Changes</text>
</g>
</svg>
<ol class="anim-steps">
<li>在 <b>Settings</b> &gt; <b>Collaborators</b> 邀請，對方接受才生效。</li>
<li>協作者能直接 push 到這個 repo。</li>
<li>想先被看過：把 branch push 上去，開一個 Pull Request。</li>
<li>在 <b>Files changed</b> 看一行一行的差異，可以在行旁留言。</li>
<li>按 <b>Merge pull request</b> 合進 main，大家按 <b>Sync Changes</b>。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁：Settings 的 Collaborators 邀請顯示 Pending；按 Compare &amp; pull request 開 PR，看 Files changed 後按 Merge pull request">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-input" x="120" y="6" width="480" height="18" rx="9"/>
<use class="v-icon" xlink:href="#i-globe" x="128" y="8" width="14" height="14"/>
<rect class="v-code" x="148" y="11" width="200" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="g-head" x="0.5" y="30" width="719" height="56"/>
<rect class="v-code" x="20" y="40" width="60" height="10" rx="2"/>
<rect class="v-code" x="88" y="40" width="90" height="10" rx="2"/>
<rect class="v-code" x="20" y="70" width="50" height="9" rx="2"/>
<rect class="v-code" x="90" y="70" width="60" height="9" rx="2"/>
<rect class="v-code" x="170" y="70" width="50" height="9" rx="2"/>
<text x="620" y="78">Settings</text>
<rect x="612" y="64" width="72" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1"/>
<g data-s="=1">
<rect class="g-box" x="20" y="100" width="680" height="220" rx="6"/>
<rect class="g-head" x="20" y="100" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="113" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="34" y="146" width="16" height="16"/><rect class="v-code" x="58" y="150" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="176" width="16" height="16"/><rect class="v-code" x="58" y="180" width="90" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="206" width="16" height="16"/><rect class="v-code" x="58" y="210" width="140" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="236" width="16" height="16"/><rect class="v-code" x="58" y="240" width="100" height="9" rx="2"/>
</g>
<g data-s="=2">
<rect class="v-code" x="36" y="112" width="120" height="9" rx="2"/>
<rect class="v-code" x="36" y="137" width="90" height="9" rx="2"/>
<rect class="v-code" x="36" y="162" width="110" height="9" rx="2"/>
<rect class="v-row" x="26" y="175" width="170" height="22" rx="4" data-hl="2"/>
<text x="36" y="190">Collaborators</text>
<rect class="v-code" x="36" y="212" width="100" height="9" rx="2"/>
<rect class="v-code" x="36" y="237" width="80" height="9" rx="2"/>
<rect class="v-code" x="220" y="108" width="180" height="12" rx="2"/>
<rect class="g-box" x="220" y="140" width="480" height="120" rx="6"/>
<rect class="v-code" x="236" y="158" width="140" height="9" rx="2"/>
<rect class="g-btn" x="580" y="150" width="106" height="26" rx="6"/>
<rect x="596" y="159" width="74" height="8" rx="2" style="fill:#ffffff;opacity:.6"/>
<line x1="220" y1="188" x2="700" y2="188" style="stroke:#d0d7de"/>
<use class="v-icon" xlink:href="#i-user" x="236" y="204" width="28" height="28"/>
<rect class="v-code" x="274" y="214" width="120" height="9" rx="2"/>
<rect x="600" y="206" width="70" height="22" rx="11" style="fill:none;stroke:#d0d7de"/>
<text class="g-muted" x="635" y="221" text-anchor="middle">Pending</text>
<rect x="596" y="203" width="78" height="28" rx="12" style="fill:none;stroke-width:2" data-hl="2"/>
</g>
<g data-s="=3">
<rect x="20" y="100" width="680" height="34" rx="6" style="fill:#fff8c5;stroke:#d4a72c;stroke-width:1"/>
<rect x="36" y="113" width="200" height="9" rx="2" style="fill:#d8cfa0"/>
<rect class="g-btn" x="520" y="104" width="172" height="26" rx="6" data-hl="3"/>
<text class="g-btn-t" x="606" y="121" text-anchor="middle">Compare &amp; pull request</text>
<rect class="g-box" x="20" y="146" width="680" height="200" rx="6"/>
<rect class="g-head" x="20" y="146" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="159" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="34" y="192" width="16" height="16"/><rect class="v-code" x="58" y="196" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="222" width="16" height="16"/><rect class="v-code" x="58" y="226" width="90" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="252" width="16" height="16"/><rect class="v-code" x="58" y="256" width="140" height="9" rx="2"/>
</g>
<g data-s="4">
<rect class="v-code" x="20" y="104" width="300" height="14" rx="3"/>
<rect class="v-code" x="20" y="150" width="80" height="9" rx="2"/>
<text x="130" y="160">Files changed</text>
<rect x="124" y="166" width="102" height="2.5" style="fill:#fd8c73"/>
<line x1="20" y1="168" x2="700" y2="168" style="stroke:#d0d7de"/>
<rect x="122" y="144" width="106" height="22" rx="4" style="fill:none;stroke-width:2" data-hl="4"/>
<rect class="g-box" x="20" y="180" width="680" height="126" rx="6"/>
<rect class="g-head" x="20" y="180" width="680" height="28" rx="6"/>
<use class="v-icon" xlink:href="#i-file" x="32" y="186" width="16" height="16"/><rect class="v-code" x="56" y="190" width="110" height="8" rx="2"/>
<rect x="21" y="214" width="678" height="22" style="fill:#ffebe9"/>
<text class="g-red" x="34" y="229">-</text><rect x="50" y="221" width="260" height="8" rx="2" style="fill:#e8b7b4"/>
<rect x="21" y="238" width="678" height="22" style="fill:#dafbe1"/>
<text class="g-green" x="34" y="253">+</text><rect x="50" y="245" width="300" height="8" rx="2" style="fill:#a8d8b4"/>
<rect x="50" y="270" width="200" height="8" rx="2" style="fill:#d8dbe0"/>
<rect x="50" y="288" width="160" height="8" rx="2" style="fill:#d8dbe0"/>
<rect class="g-box" x="20" y="320" width="680" height="64" rx="6"/>
<use xlink:href="#i-ok" x="210" y="336" width="28" height="28" style="color:#1a7f37"/>
<rect class="v-code" x="246" y="346" width="200" height="9" rx="2"/>
<rect class="g-btn" x="40" y="336" width="160" height="30" rx="6" data-hl="5"/>
<text class="g-btn-t" x="120" y="355" text-anchor="middle">Merge pull request</text>
</g>
<g data-s="=1"><circle class="v-click" cx="648" cy="74" r="13"/></g>
<g data-s="=2"><circle class="v-click" cx="80" cy="186" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="606" cy="117" r="13"/></g>
<g data-s="=4"><circle class="v-click" cx="175" cy="156" r="13"/></g>
<g data-s="=5"><circle class="v-click" cx="120" cy="350" r="13"/></g>
<g data-at="1:528,-276 2:-40,-164 3:486,-233 4:55,-194">
<path class="v-cursor" transform="translate(120,350)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 repo 頁上方點 <b>Settings</b>。</li>
<li>點左側 <b>Collaborators</b> 邀請；對方接受前顯示 Pending。</li>
<li>branch push 上去後，按黃色橫條的 <b>Compare &amp; pull request</b>。</li>
<li>寫好標題與說明送出，在新的 PR 頁點 <b>Files changed</b> 看差異。</li>
<li>沒問題就按 <b>Merge pull request</b>：改動進到 main。</li>
</ol>
</div>
</figure>

## 說明

協作者（能直接改 repo 的人）在 repo 的 **Settings** > **Collaborators** 加，對方接受邀請才生效。個人帳號的 private repo，協作者一律可寫入、沒有唯讀 [G12]。

| 每天怎麼做 | 在 VS Code 按哪裡 | 終端機 |
|---|---|---|
| ① 開工先 pull，拿到對方的新 commit | **Sync Changes** 或狀態列的同步圖示，也可以 **More Actions**（**...**）→ **Pull** [V1]；見[下載更新](../github/github-pull.md) | `git pull` [G62] |
| ② 改 | 照平常改檔、存檔 | — |
| ③ commit | **Changes** 清單的檔名旁按 `+`，訊息框寫一句說明，按 **Commit**；見[存成一版](../git/git-commit.md) | `git add 檔名`，再 `git commit -m "說明"` |
| ④ push，讓對方拿得到 | **Sync Changes**（先 pull 再 push）[V1]；見[上傳 commit](../github/github-push.md) | `git push` [G60] |

Pull Request 簡稱 PR，照第二張表三步。

| PR 的步驟 | 在哪裡按 | 會看到 |
|---|---|---|
| ① 開 PR | 把 [branch](git-branch.md) push 上去後，repo 頁面上方黃色橫條的 **Compare & pull request**；寫好標題與說明送出 | 一個新的 PR 頁 |
| ② 看改動 | PR 頁的 **Files changed** 分頁 | 一行一行的差異，可以在行旁留言 |
| ③ 合併（觀念見[合併分支](git-merge.md)） | 沒問題就按 **Merge pull request** | 改動進到 main；大家回本機按 **Sync Changes**（或 `git pull`） |

## 常見狀況

- [push 被拒（rejected、fetch first）](../github/git-rejected.md)
- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)
- [找不到遠端 repo（Repository not found）](../github/git-repo-not-found.md)
- [GitHub 上看不到 commit（Publish、Sync Changes）](../github/git-publish.md)

## 來源

- [G12] GitHub Docs：Permission levels for a personal account repository — <https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository>（官方）
- [V1] VS Code：Working with repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [G60] git-push — <https://git-scm.com/docs/git-push>（官方）
- [G62] git-pull — <https://git-scm.com/docs/git-pull>（官方）
- [L1] Git 章草稿（Pull Request 網頁步驟，依官方文件整理，未實測）— 本機草稿
