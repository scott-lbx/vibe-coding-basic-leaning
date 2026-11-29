---
slug: git-branch
type: concept
title: "分支（branch）"
area: branch
rhino: []
errors:
  - "error: the branch 'ai-try' is not fully merged"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-28
sources: [L1]
priority: P2
related: [git-commit, git-merge, git-undo, git-publish, git-conflict, git-detached]
---

# 分支（branch）
**branch（分支，平行的實驗線）讓你先在上面試，main 完全不受影響。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="branch：從 main 分出 ai-try，在 ai-try 上 commit，main 不受影響，最後切回 main 合併">
<text class="mono local" x="16" y="115">main</text>
<path class="line" d="M60 110 H 240"/>
<path class="line" d="M240 110 H 560" data-s="5"/>
<path class="line" d="M240 110 C 270 110, 280 200, 320 200" data-s="2"/>
<path class="line" d="M320 200 H 490" data-s="3"/>
<path class="line" d="M490 200 C 530 200, 530 110, 560 110" data-s="5"/>
<circle class="node local" cx="80" cy="110" r="10" data-hl="4"/>
<circle class="node local" cx="160" cy="110" r="10" data-hl="4"/>
<circle class="node local" cx="240" cy="110" r="10" data-hl="4"/>
<text class="sub local" x="160" y="150" text-anchor="middle" data-s="3">main 不受影響</text>
<text class="mono" x="410" y="236" text-anchor="middle" data-s="2">ai-try</text>
<g data-s="3">
<circle class="node" cx="330" cy="200" r="10"/>
<circle class="node" cx="410" cy="200" r="10"/>
<circle class="node" cx="490" cy="200" r="10"/>
<text class="sub" x="410" y="262" text-anchor="middle">ai-try 上的 commit</text>
</g>
<g data-s="5">
<circle class="node ok" cx="560" cy="110" r="12"/>
<text class="sub ok" x="582" y="115">合回 main</text>
</g>
<g data-at="1:-320,0 2:-216,86 3:-70,86 4:-320,0">
<use class="local" xlink:href="#i-user" x="546" y="62" width="28" height="28"/>
<text class="sub" x="560" y="56" text-anchor="middle">你在這</text>
</g>
</svg>
<ol class="anim-steps">
<li>main 是主線，一串 commit。</li>
<li><code>git switch -c ai-try</code>：開一條新 branch 並切過去，不會複製資料夾。</li>
<li>在 ai-try 上 commit（例如叫 AI 大改），main 完全不受影響。</li>
<li>試好了：<code>git switch main</code> 切回主線。</li>
<li><code>git merge ai-try</code> 合回 main；不要就用 <code>-D</code> 整條丟掉。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：點左下角狀態列切換或建立 branch，終端機開 ai-try，切回 main 後合併">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="580" y="11" width="40" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="213.5" height="366"/>
<rect class="v-code" x="60" y="42" width="100" height="8" rx="2"/>
<rect class="v-input" x="58" y="62" width="190" height="30" rx="2"/>
<rect class="v-code" x="66" y="73" width="110" height="8" rx="2"/>
<rect class="v-code" x="66" y="112" width="80" height="8" rx="2"/>
<rect class="v-code" x="66" y="134" width="130" height="8" rx="2"/>
<rect class="v-bar" x="260" y="30" width="459.5" height="30"/>
<rect x="260" y="30" width="120" height="30" style="fill:#ffffff"/>
<rect class="v-code" x="272" y="41" width="80" height="8" rx="2"/>
<rect class="v-code2" x="296" y="80" width="120" height="9" rx="2"/>
<rect class="v-code" x="296" y="100" width="240" height="9" rx="2"/>
<rect class="v-code" x="296" y="120" width="200" height="9" rx="2"/>
<rect class="v-code" x="296" y="140" width="280" height="9" rx="2"/>
<rect class="v-code" x="296" y="160" width="150" height="9" rx="2"/>
<rect class="t-bg" x="260" y="270" width="459.5" height="126"/>
<g data-s="3">
<text class="t-prompt" x="272" y="292">PS&gt;</text><text class="t" x="300" y="292">git switch -c ai-try</text>
<rect x="272" y="302" width="180" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="5">
<text class="t-prompt" x="272" y="330">PS&gt;</text><text class="t" x="300" y="330">git merge ai-try</text>
<rect x="272" y="340" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
<rect class="t-caret" x="272" y="356" width="7" height="13"/>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="6" y="399" width="76" height="18" rx="3" style="fill:none;stroke-width:1.5" data-hl="1-3"/>
<text class="v-status-t" x="14" y="412" data-s="1-2">⎇ main</text>
<text class="v-status-t" x="14" y="412" data-s="=3">⎇ ai-try</text>
<text class="v-status-t" x="14" y="412" data-s="4">⎇ main</text>
<g data-s="=2">
<rect class="m-box" x="200" y="36" width="320" height="108" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2"/>
<rect class="v-code" x="216" y="52" width="120" height="8" rx="2"/>
<rect class="v-code" x="216" y="80" width="150" height="8" rx="2"/>
<rect class="v-code" x="216" y="102" width="170" height="8" rx="2"/>
<text class="m-t" x="216" y="132">main</text>
</g>
<g data-s="=4">
<rect class="m-box" x="200" y="36" width="320" height="130" rx="6"/>
<rect class="v-input" x="208" y="44" width="304" height="24" rx="2"/>
<rect class="v-code" x="216" y="52" width="120" height="8" rx="2"/>
<rect class="v-code" x="216" y="80" width="150" height="8" rx="2"/>
<rect class="v-code" x="216" y="102" width="170" height="8" rx="2"/>
<rect class="m-sel" x="204" y="116" width="312" height="22" rx="3"/>
<text class="m-t" x="216" y="132">main</text>
<text class="m-t" x="216" y="154">ai-try</text>
</g>
<g data-s="=2"><circle class="v-click" cx="46" cy="402" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="127" r="12"/></g>
<g data-at="1:-434,74 2:-434,74 3:0,-36 4:-180,-201">
<path class="v-cursor" transform="translate(480,328)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>左下角狀態列顯示目前在 <code>main</code>。</li>
<li>點它，上方跳出清單，可以切換或建立 branch。</li>
<li>或在終端機打 <code>git switch -c ai-try</code>：狀態列變成 <code>ai-try</code>。</li>
<li>試好了，點狀態列，在清單選 <code>main</code> 切回主線。</li>
<li>終端機打 <code>git merge ai-try</code> 合併；不要就用 <code>-D</code> 刪掉。</li>
</ol>
</div>
</figure>

## 說明

開 branch 不會複製資料夾，叫 AI 大改前先開。試好就切回 main 合併，不要就切回 main 刪掉這條 branch。VS Code 左下角狀態列顯示目前在哪一條，點它可切換或建立。

| 想做什麼 | 終端機指令 |
|---|---|
| 開新 branch 並切過去 | `git switch -c ai-try` |
| 切回 main | `git switch main` |
| 把 branch 合回 main（先切到 main），見[合併分支](git-merge.md) | `git merge ai-try` |
| 刪掉已合併的 branch | `git branch -d ai-try` |
| 整條不要，連沒合併的改動一起丟 | `git branch -D ai-try` |

小寫 `-d` 刪沒合併的 branch 會被擋（實測）：

```text
error: the branch 'ai-try' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D ai-try'
```

## 常見狀況

- [GitHub 上看不到 commit（Publish、Sync Changes）](../github/git-publish.md)（新 branch 要先 **Publish Branch**）
- [文字檔衝突（<<<<<<< 與 =======）](../conflict/git-conflict.md)
- [.gh 檔衝突（Cannot merge binary files）](../conflict/git-conflict-gh.md)
- [左下只剩代號的 detached 狀態](git-detached.md)
- [回到之前的版本](../git/git-undo.md)

## 來源

- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
