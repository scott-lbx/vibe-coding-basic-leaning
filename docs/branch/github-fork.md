---
slug: github-fork
type: concept
title: "別人 repo 的複本（fork）"
area: branch
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G59, G55, V1, V29]
priority: P1
related: [github-clone, github-remote, github-share, git-branch, git-conflict]
---

# 別人 repo 的複本（fork）
**fork 在你的 GitHub 帳號下複製一份別人的 repo；改完用 Pull Request（請對方合併的申請）送回去。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="fork 觀念：原作者的 repo 複製成你的 fork，clone 到電腦，加 upstream，同步新 commit，再用 Pull Request 送回">
<rect class="zone" x="16" y="44" width="190" height="150" rx="6" data-hl="1"/>
<text x="111" y="34" text-anchor="middle">原作者的 repo</text>
<rect class="zone" x="265" y="44" width="190" height="150" rx="6" data-hl="2"/>
<text x="360" y="34" text-anchor="middle">你的 fork</text>
<rect class="zone" x="514" y="44" width="190" height="150" rx="6" data-hl="3"/>
<text x="609" y="34" text-anchor="middle">你的電腦</text>
<use class="remote" xlink:href="#i-cloud" x="24" y="60" width="52" height="52"/>
<path class="line" d="M86 86 H 196"/>
<circle class="node remote" cx="96" cy="86" r="8"/>
<circle class="node remote" cx="126" cy="86" r="8"/>
<circle class="node remote" cx="156" cy="86" r="8"/>
<circle class="node ok" cx="186" cy="86" r="8" data-s="5"/>
<text class="sub" x="111" y="140" text-anchor="middle">&lt;原作者&gt;/site</text>
<text class="sub bad" x="111" y="182" text-anchor="middle" data-s="=1">你不能直接 push</text>
<text class="mono local" x="111" y="170" text-anchor="middle" data-s="4">upstream</text>
<g data-s="2">
<use class="remote" xlink:href="#i-cloud" x="273" y="60" width="52" height="52"/>
<path class="line" d="M335 86 H 445"/>
<circle class="node remote" cx="345" cy="86" r="8"/>
<circle class="node remote" cx="375" cy="86" r="8"/>
<circle class="node remote" cx="405" cy="86" r="8"/>
<circle class="node ok" cx="435" cy="86" r="8" data-s="5"/>
<text class="sub" x="360" y="140" text-anchor="middle">&lt;你&gt;/site</text>
</g>
<text class="mono local" x="360" y="170" text-anchor="middle" data-s="3">origin</text>
<g data-s="3">
<use class="local" xlink:href="#i-laptop" x="522" y="60" width="52" height="52"/>
<path class="line" d="M584 86 H 694"/>
<circle class="node local" cx="594" cy="86" r="8"/>
<circle class="node local" cx="624" cy="86" r="8"/>
<circle class="node local" cx="654" cy="86" r="8"/>
<circle class="node ok" cx="684" cy="86" r="8" data-s="5"/>
<text class="sub" x="609" y="140" text-anchor="middle">site 資料夾</text>
</g>
<path class="arrow remote flow" d="M208 86 H 259" marker-end="url(#a-arrow-remote)" data-s="=2"/>
<path class="arrow local flow" d="M457 86 H 508" marker-end="url(#a-arrow-local)" data-s="=3"/>
<path class="arrow local flow" d="M609 198 C 560 232, 160 232, 111 198" marker-end="url(#a-arrow-local)" data-s="=4"/>
<g data-s="=5">
<path class="arrow ok flow" d="M208 86 H 259" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M111 198 C 160 232, 560 232, 609 198" marker-end="url(#a-arrow-ok)"/>
</g>
<g data-s="6">
<path class="arrow ok flow" d="M512 112 H 461" marker-end="url(#a-arrow-ok)"/>
<path class="arrow ok flow" d="M263 112 H 212" marker-end="url(#a-arrow-ok)"/>
<text class="sub ok" x="486" y="132" text-anchor="middle">push</text>
<text class="sub ok" x="237" y="132" text-anchor="middle">PR</text>
</g>
<text class="sub" x="360" y="250" text-anchor="middle" data-s="=1">別人的 repo 你沒有寫入權限</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="=1">不能 push 就先 fork</text>
<text class="mono" x="360" y="250" text-anchor="middle" data-s="=2">GitHub 網頁：Fork → Create fork</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="=2">在你的帳號下複製一份</text>
<text class="mono" x="360" y="250" text-anchor="middle" data-s="=3">git clone https://github.com/&lt;你&gt;/site.git</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="=3">clone 你的 fork：origin 指向你那份</text>
<text class="mono" x="360" y="250" text-anchor="middle" data-s="=4">git remote add upstream &lt;原作者網址&gt;</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="=4">再記一個 upstream，指向原作者的 repo</text>
<text class="mono ok" x="360" y="250" text-anchor="middle" data-s="=5">Sync fork → Update branch</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="=5">或 git fetch upstream＋git merge upstream/main</text>
<text class="mono ok" x="360" y="250" text-anchor="middle" data-s="6">git push -u origin fix-typo → Pull Request</text>
<text class="sub" x="360" y="278" text-anchor="middle" data-s="6">改動 push 到你的 fork，再開 Pull Request 送回去</text>
</svg>
<ol class="anim-steps">
<li>別人的 repo 你沒有寫入權限，不能直接 push。</li>
<li>按 <b>Fork</b>：GitHub 在你的帳號下複製一份。</li>
<li>clone 你的 fork 到電腦：origin 指向你那份。</li>
<li><code>git remote add upstream</code>：再記下原作者的 repo。</li>
<li>原作者有新 commit：<b>Sync fork</b>，或 fetch＋merge upstream。</li>
<li>改動放在 branch、push 到你的 fork，再開 Pull Request 送回去。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（GitHub 網頁）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="GitHub 網頁：按 Fork、Create fork，在 fork 頁按 Code 複製 HTTPS 網址，Sync fork 的 Update branch，再到原作者 repo 按 Compare &amp; pull request 與 Create Pull Request">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-input" x="120" y="6" width="480" height="18" rx="9"/>
<use class="v-icon" xlink:href="#i-globe" x="128" y="8" width="14" height="14"/>
<rect class="v-code" x="148" y="11" width="200" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="g-head" x="0.5" y="30" width="719" height="56"/>
<rect class="v-code" x="20" y="44" width="60" height="10" rx="2"/>
<rect class="v-code" x="88" y="44" width="90" height="10" rx="2"/>
<rect class="v-code" x="20" y="70" width="50" height="9" rx="2"/>
<rect class="v-code" x="90" y="70" width="60" height="9" rx="2"/>
<rect class="v-code" x="170" y="70" width="50" height="9" rx="2"/>
<g data-s="=1">
<rect class="g-btn2" x="470" y="38" width="76" height="24" rx="6"/>
<rect class="v-code" x="484" y="46" width="48" height="8" rx="2"/>
<rect class="g-btn2" x="556" y="38" width="70" height="24" rx="6" data-hl="1"/>
<text x="591" y="55" text-anchor="middle">Fork</text>
<rect class="g-btn2" x="636" y="38" width="70" height="24" rx="6"/>
<rect class="v-code" x="650" y="46" width="42" height="8" rx="2"/>
</g>
<g data-s="=1">
<rect class="g-box" x="20" y="100" width="680" height="220" rx="6"/>
<rect class="g-head" x="20" y="100" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="113" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="34" y="146" width="16" height="16"/><rect class="v-code" x="58" y="150" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="176" width="16" height="16"/><rect class="v-code" x="58" y="180" width="90" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="206" width="16" height="16"/><rect class="v-code" x="58" y="210" width="140" height="9" rx="2"/>
</g>
<g data-s="=2">
<rect class="v-code" x="40" y="104" width="220" height="12" rx="2"/>
<text x="40" y="150">Owner</text>
<rect class="g-btn2" x="40" y="158" width="150" height="26" rx="6"/>
<use class="v-icon" xlink:href="#i-user" x="48" y="162" width="18" height="18"/>
<rect class="v-code" x="72" y="167" width="90" height="8" rx="2"/>
<text x="200" y="176">/</text>
<text x="220" y="150">Repository name</text>
<rect class="v-input" x="220" y="158" width="200" height="26" rx="6"/>
<text x="230" y="176" style="fill:#1f1f1f">site</text>
<text x="40" y="214">Description</text>
<rect class="v-input" x="40" y="222" width="500" height="26" rx="6"/>
<rect class="g-btn2" x="40" y="268" width="14" height="14" rx="3"/>
<text x="62" y="280">Copy the DEFAULT branch only</text>
<rect class="g-btn" x="40" y="306" width="110" height="30" rx="6" data-hl="2"/>
<text class="g-btn-t" x="95" y="326" text-anchor="middle">Create fork</text>
</g>
<g data-s="3-4">
<rect class="g-box" x="20" y="140" width="680" height="220" rx="6"/>
<rect class="g-head" x="20" y="140" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="153" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="34" y="186" width="16" height="16"/><rect class="v-code" x="58" y="190" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="216" width="16" height="16"/><rect class="v-code" x="58" y="220" width="90" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="246" width="16" height="16"/><rect class="v-code" x="58" y="250" width="140" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="276" width="16" height="16"/><rect class="v-code" x="58" y="280" width="110" height="9" rx="2"/>
<rect class="g-btn" x="600" y="104" width="90" height="28" rx="6"/>
<text class="g-btn-t" x="645" y="123" text-anchor="middle">Code</text>
<rect class="g-btn2" x="20" y="104" width="100" height="28" rx="6" data-hl="4"/>
<text x="70" y="123" text-anchor="middle">Sync fork</text>
</g>
<g data-s="=3">
<rect class="m-box" x="380" y="138" width="310" height="96" rx="6"/>
<text x="396" y="162" style="font-weight:700">HTTPS</text>
<rect x="394" y="168" width="46" height="2.5" style="fill:#fd8c73"/>
<rect class="v-input" x="396" y="182" width="280" height="26" rx="6" data-hl="3"/>
<text x="404" y="200" style="fill:#1f1f1f">https://github.com/&lt;你&gt;/site.git</text>
<rect class="v-code" x="396" y="218" width="160" height="8" rx="2"/>
</g>
<g data-s="=4">
<rect class="m-box" x="20" y="138" width="300" height="120" rx="6"/>
<rect class="v-code" x="36" y="156" width="230" height="9" rx="2"/>
<rect class="v-code" x="36" y="174" width="180" height="9" rx="2"/>
<rect class="g-btn" x="36" y="206" width="130" height="28" rx="6" data-hl="4"/>
<text class="g-btn-t" x="101" y="225" text-anchor="middle">Update branch</text>
</g>
<g data-s="=5">
<rect x="20" y="100" width="680" height="34" rx="6" style="fill:#fff8c5;stroke:#d4a72c;stroke-width:1"/>
<rect x="36" y="113" width="200" height="9" rx="2" style="fill:#d8cfa0"/>
<rect class="g-btn" x="520" y="104" width="172" height="26" rx="6" data-hl="5"/>
<text class="g-btn-t" x="606" y="121" text-anchor="middle">Compare &amp; pull request</text>
<rect class="g-box" x="20" y="146" width="680" height="200" rx="6"/>
<rect class="g-head" x="20" y="146" width="680" height="34" rx="6"/>
<rect class="v-code" x="36" y="159" width="160" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="34" y="192" width="16" height="16"/><rect class="v-code" x="58" y="196" width="120" height="9" rx="2"/>
<use class="v-icon" xlink:href="#i-file" x="34" y="222" width="16" height="16"/><rect class="v-code" x="58" y="226" width="90" height="9" rx="2"/>
</g>
<g data-s="6">
<rect class="v-code" x="20" y="104" width="260" height="14" rx="3"/>
<rect x="14" y="134" width="650" height="40" rx="6" style="fill:none;stroke-width:2" data-hl="6"/>
<rect class="g-btn2" x="20" y="140" width="200" height="28" rx="6"/>
<text x="120" y="159" text-anchor="middle">&lt;原作者&gt;/site</text>
<rect class="g-btn2" x="228" y="140" width="90" height="28" rx="6"/>
<text x="273" y="159" text-anchor="middle">main</text>
<text x="337" y="159" text-anchor="middle">←</text>
<rect class="g-btn2" x="356" y="140" width="190" height="28" rx="6"/>
<text x="451" y="159" text-anchor="middle">&lt;你&gt;/site</text>
<rect class="g-btn2" x="554" y="140" width="104" height="28" rx="6"/>
<text x="606" y="159" text-anchor="middle">fix-typo</text>
<rect class="v-input" x="20" y="190" width="680" height="30" rx="6"/>
<rect class="v-code" x="32" y="201" width="200" height="9" rx="2"/>
<rect class="v-input" x="20" y="230" width="680" height="100" rx="6"/>
<rect class="v-code" x="32" y="244" width="300" height="8" rx="2"/>
<rect class="v-code" x="32" y="262" width="240" height="8" rx="2"/>
<rect class="g-btn" x="530" y="344" width="170" height="30" rx="6" data-hl="6"/>
<text class="g-btn-t" x="615" y="364" text-anchor="middle">Create Pull Request</text>
</g>
<g data-s="=1"><circle class="v-click" cx="591" cy="50" r="13"/></g>
<g data-s="=2"><circle class="v-click" cx="95" cy="321" r="13"/></g>
<g data-s="=3"><circle class="v-click" cx="645" cy="118" r="13"/></g>
<g data-s="=4"><circle class="v-click" cx="101" cy="220" r="13"/></g>
<g data-s="=5"><circle class="v-click" cx="606" cy="117" r="13"/></g>
<g data-s="6"><circle class="v-click" cx="615" cy="359" r="13"/></g>
<g data-at="1:-24,-309 2:-520,-38 3:30,-241 4:-514,-139 5:-9,-242">
<path class="v-cursor" transform="translate(615,359)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在原作者的 repo 頁，按右上角的 <b>Fork</b>。</li>
<li><b>Owner</b> 選自己的帳號，按 <b>Create fork</b>。</li>
<li>到你的 fork 頁按 <b>Code</b>，在 <b>HTTPS</b> 複製網址拿去 clone。</li>
<li>原作者有新 commit：按 <b>Sync fork</b> → <b>Update branch</b>。</li>
<li>改動 push 上來後，到原作者的 repo 按 <b>Compare &amp; pull request</b>。</li>
<li>確認從你 fork 的 branch 送往原作者的 main，按 <b>Create Pull Request</b>。</li>
</ol>
</div>
</figure>

## 說明

fork（你帳號下的複本）讓你改沒有寫入權限的 repo [V29]；原作者的 repo 習慣叫 upstream [V1]。改完用 Pull Request 送回去。

| 步驟 | 在哪裡按 | 終端機 | 會看到什麼 |
|---|---|---|---|
| ① 複製一份 | 原作者 repo 頁右上角 **Fork** → **Owner** 選自己 → **Create fork**；勾 **Copy the DEFAULT branch only** 只複製主線，不勾就全部 branch 都複製 [G59] | — | 你的帳號下多一個同名 repo |
| ② 拿到電腦 | 你的 fork 頁 **Code** → **HTTPS** 複製網址，照 [複製 repo](../github/github-clone.md) 做 | `git clone https://github.com/<你>/<repo>.git` | origin 指向你的 fork |
| ③ 記下原作者 | VS Code **Source Control** 面板 **More Actions**（**...**）→ **Remotes** → **Add Remote**，名字打 `upstream` [V1] | `git remote add upstream https://github.com/<原作者>/<repo>.git` [G55] | `git remote -v` 多兩行 upstream，見 [遠端 repo](../github/github-remote.md) |
| ④ 跟上原作者 | 你的 fork 頁檔案清單上方 **Sync fork** → **Update branch**；有衝突時 GitHub 會請你開 Pull Request 解決 [G59] | `git fetch upstream`、`git merge upstream/main`，再 `git push origin main` | 原作者的新 commit 進到你那份；有衝突見 [文字檔衝突](../conflict/git-conflict.md) |
| ⑤ 送回去 | 改動放在 [branch](git-branch.md)，push 到你的 fork，再到原作者 repo 按 **Compare & pull request** → **Create Pull Request** [G59] | `git push -u origin <branch 名>` | 原作者那邊多一個 Pull Request，見 [repo 共用與 Pull Request](github-share.md) |

③④ 的指令用本機資料夾模擬 fork 跑過（網址是本機路徑，節錄）：

```text
$ git remote -v
origin	…/my-fork.git (fetch)
origin	…/my-fork.git (push)
upstream	../../upstream.git (fetch)
upstream	../../upstream.git (push)
$ git fetch upstream
From ../../upstream
 * [new branch]      main       -> upstream/main
$ git merge upstream/main
Updating a1f52f0..b3dd9bf
Fast-forward
…
$ git push origin main
To …/my-fork.git
   a1f52f0..b3dd9bf  main -> main
```

## 常見狀況

- [repo 共用與 Pull Request](github-share.md)
- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)
- [push 被拒（rejected、fetch first）](../github/git-rejected.md)

## 來源

- [G59] GitHub Docs：Fork a repo — <https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo>；Syncing a fork — <https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork>；Creating a pull request from a fork — <https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork>（官方）
- [G55] git-remote — <https://git-scm.com/docs/git-remote>（官方）
- [V1] VS Code：Repositories and remotes — <https://code.visualstudio.com/docs/sourcecontrol/repos-remotes>（官方）
- [V29] VS Code：Working with GitHub — <https://code.visualstudio.com/docs/sourcecontrol/github>（官方）
