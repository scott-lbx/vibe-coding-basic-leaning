---
slug: git-secret
type: problem
title: 密鑰進了 commit 或對話：GH013
area: git
rhino: []
errors:
  - "GH013（未驗證）"
  - "Push cannot contain secrets（未驗證）"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G14, L1]
priority: P1
related: [git-ignore, git-still-tracked, git-undo, ai-rules-ignored]
---

# 密鑰進了 commit 或對話：GH013

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="push protection：commit 裡有 key 時整次 push 被擋，把 key 移到 .env 後重做 commit 再 push">
<rect class="zone" x="16" y="40" width="230" height="200" rx="6"/>
<text x="131" y="30" text-anchor="middle">本機</text>
<rect class="zone" x="270" y="40" width="180" height="200" rx="6" data-hl="2"/>
<text x="360" y="30" text-anchor="middle">推送前掃描</text>
<rect class="zone" x="474" y="40" width="230" height="200" rx="6"/>
<text x="589" y="30" text-anchor="middle">GitHub</text>
<g class="local">
<use xlink:href="#i-file" x="50" y="66" width="56" height="56"/>
<text class="sub" x="78" y="140" text-anchor="middle">README.md</text>
</g>
<g class="bad" data-at="1:-74,-78 2:-74,-78 3:-74,-78">
<use xlink:href="#i-key" x="172" y="176" width="28" height="28"/>
</g>
<use xlink:href="#i-search" x="332" y="66" width="56" height="56"/>
<text class="sub" x="360" y="140" text-anchor="middle">push protection</text>
<use class="remote" xlink:href="#i-cloud" x="557" y="66" width="64" height="64"/>
<g data-s="=1">
<path class="arrow" d="M112 94 H 322" marker-end="url(#a-arrow)"/>
<text class="mono" x="215" y="84" text-anchor="middle">push</text>
</g>
<g data-s="2-3">
<path class="arrow bad" d="M112 94 H 322" marker-end="url(#a-arrow-bad)"/>
<text class="bad" x="360" y="166" text-anchor="middle">整次擋下</text>
</g>
<g data-s="=3">
<text class="sub" x="589" y="160" text-anchor="middle">key 還沒上來</text>
<use class="mute" xlink:href="#i-globe" x="296" y="180" width="32" height="32"/>
<text class="sub bad" x="336" y="201">放行網址不要點</text>
</g>
<g class="local" data-s="4">
<use xlink:href="#i-file" x="140" y="160" width="48" height="48"/>
<text class="sub" x="164" y="226" text-anchor="middle">.env</text>
<text class="sub" x="22" y="190" style="font-size:11px">寫進 .gitignore</text>
</g>
<g data-s="5">
<path class="arrow ok flow" d="M112 104 C 220 175, 470 175, 556 112" marker-end="url(#a-arrow-ok)"/>
<use class="ok" xlink:href="#i-ok" x="604" y="120" width="30" height="30"/>
<text class="sub ok" x="589" y="176" text-anchor="middle">不含 key</text>
</g>
</svg>
<ol class="anim-steps">
<li>commit 裡的 README.md 夾了一把 key，你按下 push。</li>
<li>GitHub 推送前自動掃密鑰，找到像 key 的字串，整次 push 擋下。</li>
<li>被擋代表 key 還沒上 GitHub；訊息附的放行網址不要點。</li>
<li>把 key 從檔案刪掉，改放 <code>.env</code>，並把 <code>.env</code> 寫進 <code>.gitignore</code>。</li>
<li>重做最新那個 commit，裡面不再有 key，再 push。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 操作：Sync Changes 失敗，按 Open Git Log 看到密鑰所在的 commit 與行號，放行網址不要點">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="310" y="11" width="100" height="9" rx="2"/>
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
<rect class="v-btn" x="58" y="100" width="190" height="28" rx="2" data-hl="1"/>
<text class="v-btn-t" x="153" y="118" text-anchor="middle">Sync Changes</text>
<rect class="v-bar" x="260" y="30" width="459.5" height="30"/>
<rect x="260" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="268" y="37" width="16" height="16"/>
<text x="290" y="50">README.md</text>
<text class="v-dim" x="286" y="88" text-anchor="end">1</text><rect class="v-code2" x="298" y="80" width="120" height="9" rx="2"/>
<text class="v-dim" x="286" y="108" text-anchor="end">2</text>
<text class="v-dim" x="286" y="128" text-anchor="end">3</text><rect class="v-code" x="298" y="120" width="240" height="9" rx="2"/>
<rect class="v-row" x="262" y="135" width="454" height="22" data-hl="4"/>
<text class="v-dim" x="286" y="150" text-anchor="end">4</text>
<use xlink:href="#i-key" x="296" y="137" width="18" height="18" style="color:#b4474a"/>
<rect class="v-code" x="318" y="142" width="200" height="9" rx="2"/>
<text class="v-dim" x="286" y="172" text-anchor="end">5</text><rect class="v-code" x="298" y="164" width="180" height="9" rx="2"/>
<rect class="v-frame" x="260" y="200" width="459.5" height="196"/>
<rect class="v-bar" x="260" y="200" width="459.5" height="24"/>
<rect class="v-code" x="272" y="208" width="60" height="8" rx="2"/>
<g data-s="3" style="font-family:Consolas,monospace">
<rect class="v-row" x="266" y="230" width="340" height="20" data-hl="3"/>
<text x="272" y="244" style="font-family:Consolas,monospace">remote: … GH013 … Push cannot contain secrets</text>
<text x="272" y="262" style="font-family:Consolas,monospace">remote:   —— GitHub Personal Access Token ——————</text>
<text x="272" y="280" style="font-family:Consolas,monospace">remote:    locations:</text>
<rect class="v-row" x="266" y="285" width="260" height="38" data-hl="4"/>
<text x="272" y="298" style="font-family:Consolas,monospace">remote:      - commit: 8728dbe67</text>
<text x="272" y="316" style="font-family:Consolas,monospace">remote:        path: README.md:4</text>
<rect class="v-row" x="328" y="338" width="242" height="21" data-hl="5"/>
<text x="272" y="352" style="font-family:Consolas,monospace">remote:</text>
<rect class="v-code" x="334" y="344" width="230" height="9" rx="2"/>
<text class="g-red" x="580" y="353">不要點</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=2">
<rect class="m-box" x="300" y="96" width="330" height="128" rx="6"/>
<use xlink:href="#i-warn" x="318" y="112" width="32" height="32" style="color:#9a6b34"/>
<rect class="v-code" x="362" y="118" width="230" height="9" rx="2"/>
<rect class="v-code" x="362" y="136" width="170" height="9" rx="2"/>
<rect class="g-btn2" x="340" y="182" width="120" height="26" rx="2"/>
<rect class="v-code" x="370" y="191" width="60" height="8" rx="2"/>
<rect class="v-btn" x="470" y="182" width="140" height="26" rx="2" data-hl="2"/>
<text class="v-btn-t" x="540" y="199" text-anchor="middle">Open Git Log</text>
</g>
<g data-s="=1"><circle class="v-click" cx="153" cy="114" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="540" cy="195" r="13"/></g>
<g data-at="1:-267,-192 2:120,-111 3:-80,-62">
<path class="v-cursor" transform="translate(420,306)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 VS Code 按 <b>Sync Changes</b>。</li>
<li>跳出失敗對話框，按 <b>Open Git Log</b> 看完整訊息。</li>
<li>訊息有 <code>GH013</code>、<code>Push cannot contain secrets</code>（未驗證）。</li>
<li><code>locations</code> 列出 key 在哪個 commit、<code>README.md:4</code>。</li>
<li>後面附的放行網址不要點；照解法把 key 移出，再重做 commit。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜GH013（拋棄式 repo、假 key）｜框路徑行號，unblock 網址標「不要點」</div>

<div class="shot-todo"><b>②</b>VS Code｜push 失敗｜框 Open Git Log</div>

在 VS Code 按 **Sync Changes** 會跳出失敗對話框，按 **Open Git Log** 才看得到完整訊息。訊息裡有 `GH013`、`Push cannot contain secrets` 字樣（未驗證），接著列出密鑰在哪個 commit、哪個檔第幾行 [G14]：

```text
remote:   —— GitHub Personal Access Token ——————————————————————
remote:    locations:
remote:      - commit: 8728dbe67
remote:        path: README.md:4
```

後面還會附一個放行用的網址，**不要點**。

## 原因

GitHub 的 push protection（推送前自動掃密鑰）在你的 commit 裡找到像 API key 的字串，就把整次 push 擋下，個人帳號預設開啟、只管公開 repo [G14]。被擋代表 key 還沒上 GitHub；一旦 push 成功就當作已經外洩 [L1]，貼進 AI 對話的 key 也照這樣處理。

## 解法

1. 不要點訊息裡的放行網址：那是「我確定要推上去」的按鈕，點了選理由，密鑰就能照樣推上 GitHub [G14]。
2. 把 key 從檔案裡刪掉，改放 `.env`，並把 `.env` 寫進 [.gitignore](git-ignore.md)。
3. 訊息只列一個 commit，而且是最新的那個：照下面的指令重做它再 push（key 本來就放在 `.env` 裡才需要第一行）[G14][L1]。
4. 列了好幾個 commit：不要自己改歷史，找人或請 AI 照 [G14] 的步驟協助；key 若已外洩，先到該服務作廢、重發一把。

```powershell
git rm --cached .env
git commit --amend --all --no-edit
git push
```

## 預防

密鑰只放 `.env`，建 repo 第一件事就把 `.env` 寫進 `.gitignore`，私人 repo 不在這道保護範圍內 [G14]。

## 來源

- [G14] GitHub Docs：About push protection — <https://docs.github.com/en/code-security/concepts/secret-security/push-protection>；Working with push protection from the command line — <https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-on-the-command-line>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
