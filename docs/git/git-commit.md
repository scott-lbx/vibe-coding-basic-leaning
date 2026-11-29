---
slug: git-commit
type: concept
title: commit 與歷史（Source Control Graph）
area: git
rhino: []
errors: []
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [L1, V2]
priority: P1
related: [git-what, git-publish, git-undo, git-who]
---

# commit 與歷史（Source Control Graph）

**commit 是整個專案的一張快照，附一句說明、作者與時間；歷史就是一串 commit。**

<figure class="anim">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="commit 流程：改檔、放進準備區、拍快照、接到歷史">
<rect class="zone" x="16" y="40" width="210" height="190" rx="6"/>
<text x="121" y="30" text-anchor="middle">工作資料夾</text>
<text class="sub" x="121" y="252" text-anchor="middle">Changes：改過還沒存的檔</text>
<rect class="zone" x="250" y="40" width="190" height="190" rx="6" data-hl="2"/>
<text x="345" y="30" text-anchor="middle">準備區</text>
<text class="sub" x="345" y="252" text-anchor="middle">Staged：這次要存的檔</text>
<rect class="zone" x="464" y="40" width="240" height="190" rx="6" data-hl="4"/>
<text x="584" y="30" text-anchor="middle">歷史</text>
<text class="sub" x="584" y="252" text-anchor="middle">Graph：一串 commit</text>
<g class="local">
<use xlink:href="#i-file" x="40" y="80" width="56" height="56"/>
<text class="sub" x="68" y="152" text-anchor="middle">README.md</text>
</g>
<g class="local" data-s="1-3" data-at="1:-180,0">
<use xlink:href="#i-file" x="300" y="80" width="56" height="56" data-hl="2"/>
<text class="sub" x="328" y="152" text-anchor="middle">site.gh</text>
</g>
<text class="sub" x="121" y="200" text-anchor="middle" data-s="=1">兩個檔都改過</text>
<text class="sub ok" x="345" y="200" text-anchor="middle" data-s="=2">按 + 挑進來</text>
<g data-s="=3">
<path class="arrow ok flow" d="M380 110 C 430 110, 440 150, 600 160" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-camera" x="410" y="58" width="44" height="44"/>
<text class="sub ok" x="470" y="78">Commit：拍快照</text>
</g>
<path class="line" d="M486 170 H 690"/>
<circle class="node" cx="510" cy="170" r="10"/>
<circle class="node" cx="566" cy="170" r="10"/>
<circle class="node ok" cx="640" cy="170" r="12" data-s="3"/>
<text class="mono ok" x="640" y="205" text-anchor="middle" data-s="3">ce641ab</text>
<text class="sub" x="640" y="222" text-anchor="middle" data-s="3">更新專案說明</text>
<text class="sub" x="510" y="140" text-anchor="middle" data-s="4">舊</text>
<text class="sub" x="640" y="140" text-anchor="middle" data-s="4">新</text>
</svg>
<ol class="anim-steps">
<li>你改了兩個檔，它們出現在 <b>Changes</b> 清單。</li>
<li>按檔名旁的 <code>+</code>，把這次要存的檔放進準備區（<b>Staged Changes</b>）。</li>
<li>寫一句說明、按 <b>Commit</b>：Git 替準備區拍一張快照，得到代號 <code>ce641ab</code>。</li>
<li>每次 commit 都接在最後面，連成歷史；沒放進準備區的檔留在原地，下次再存。</li>
</ol>
</figure>

<div class="shot-todo"><b>①</b>VS Code Source Control Graph｜展開一個 commit｜框代號、訊息、作者、時間</div>

<div class="shot-todo"><b>②</b>VS Code Source Control 的 Changes 清單｜寫好訊息｜框 Commit 鈕</div>

## 說明

| 步驟 | 在 VS Code 點哪裡 | 終端機 |
|---|---|---|
| 1 挑要存的檔 | Source Control 的 **Changes** 清單，檔名旁按 `+`，檔案移到 **Staged Changes** | `git add 檔名` |
| 2 寫說明 | 清單上方的訊息框打一句話 | — |
| 3 存成一版 | 按 **Commit** | `git commit -m "說明"` |
| 4 看歷史 | Source Control 面板的 **Graph** 區，點一個 commit 展開看改了哪些檔 | `git log --oneline` |

```text
$ git commit -m "feat: 更新專案說明"
[main (root-commit) ce641ab] feat: 更新專案說明
 2 files changed, 3 insertions(+)

$ git log --oneline
ce641ab feat: 更新專案說明
```

（範例訊息在實測後改寫過，輸出格式相同。）

`ce641ab` 是這個 commit 的短代號，之後退回或比較都用它。訊息寫「做了什麼」，例如 `更新專案說明`，不要寫 `update`。commit 只存在你的電腦，push 之後 GitHub 才看得到。

## 常見狀況

- [Please tell me who you are／push 會公開 email](git-who.md)
- [commit 了 GitHub 看不到：Publish 與 Sync Changes](git-publish.md)
- [改壞了想回到之前（自己改的、AI 改的）](git-undo.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
- [V2] VS Code：Source Control History — <https://code.visualstudio.com/docs/sourcecontrol/history>（官方）
