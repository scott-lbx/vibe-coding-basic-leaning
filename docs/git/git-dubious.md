---
slug: git-dubious
type: problem
title: detected dubious ownership
area: git
rhino: []
errors:
  - "fatal: detected dubious ownership in repository at"
  - "To add an exception for this directory, call:"
  - "fatal: unsafe repository"
verified: untested
verified_env: ""
verified_date: ""
sources: [G25]
priority: P2
related: [proj-path, vsc-open-folder]
---

# detected dubious ownership

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="repo 資料夾的擁有者和登入帳號不同，Git 拒絕執行；重新 clone 到自己帳號的本機資料夾後正常">
<rect class="zone" x="16" y="16" width="330" height="134" rx="6"/>
<text x="30" y="40">repo 資料夾</text>
<use class="mute" xlink:href="#i-folder" x="36" y="56" width="72" height="72"/>
<use class="remote" xlink:href="#i-user" x="150" y="62" width="48" height="48" data-hl="1"/>
<text class="sub" x="150" y="132">擁有者：別的帳號</text>
<rect class="zone" x="374" y="16" width="330" height="134" rx="6"/>
<text x="388" y="40">你現在登入</text>
<use class="local" xlink:href="#i-user" x="400" y="56" width="64" height="64" data-hl="2"/>
<text class="sub local" x="480" y="96">你的帳號</text>
<text class="big bad" x="360" y="92" text-anchor="middle" data-s="2">≠</text>
<g data-s="3">
<rect class="zone" x="16" y="164" width="330" height="122" rx="6"/>
<use class="bad" xlink:href="#i-no" x="36" y="194" width="56" height="56"/>
<text class="bad" x="110" y="216">Git 拒絕執行</text>
<text class="sub" x="110" y="240">為了安全</text>
</g>
<g data-s="4">
<rect class="zone" x="374" y="164" width="330" height="122" rx="6"/>
<text class="sub local" x="388" y="186">重新 clone 到</text>
<use class="local" xlink:href="#i-folder" x="390" y="200" width="52" height="52"/>
<text class="mono" x="452" y="232">C:\gh-projects\</text>
<text class="sub ok" x="452" y="256">擁有者就是你</text>
<use class="ok" xlink:href="#i-ok" x="650" y="206" width="36" height="36"/>
</g>
</svg>
<ol class="anim-steps">
<li>Windows 記錄每個資料夾是哪個帳號建的：擁有者。</li>
<li>這個 repo 的擁有者，和你現在登入的帳號不同。</li>
<li>Git 為了安全，拒絕在別人的資料夾裡執行。</li>
<li>重新 clone 到自己帳號的本機資料夾，例如 <code>C:\gh-projects\</code>。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機：git status 出現 detected dubious ownership，照訊息建議加 safe.directory 後恢復正常">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-terminal" x="12" y="6" width="18" height="18"/>
<rect class="v-code" x="36" y="11" width="110" height="9" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="1" y="31" width="718" height="388"/>
<text class="t-prompt" x="20" y="70">PS&gt;</text><text class="t" x="48" y="70">git status</text>
<text class="t-err" x="20" y="90">fatal: detected dubious ownership in repository at '&lt;repo 路徑&gt;'</text>
<text class="t" x="20" y="110">To add an exception for this directory, call:</text>
<text class="t" x="76" y="150">git config --global --add safe.directory &lt;repo 路徑&gt;</text>
<rect x="12" y="76" width="454" height="20" rx="3" style="fill:none;stroke-width:2" data-hl="1-2"/>
<g data-s="3">
<text class="t-prompt" x="20" y="170">PS&gt;</text><text class="t" x="48" y="170">git config --global --add safe.directory &lt;repo 路徑&gt;</text>
</g>
<rect x="12" y="136" width="404" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="3"/>
<g data-s="4">
<text class="t-prompt" x="20" y="190">PS&gt;</text><text class="t" x="48" y="190">git status</text>
<rect x="20" y="201" width="200" height="9" rx="2" style="fill:#3a3a3a"/>
</g>
<rect x="12" y="176" width="240" height="40" rx="3" style="fill:none;stroke-width:2" data-hl="4"/>
<g data-at="1:0,-60 2:0,-60 3:0,-40">
<text class="t-prompt" x="20" y="230">PS&gt;</text><rect class="t-caret" x="50" y="220" width="7" height="13"/>
</g>
<g data-at="1:344,-100 2:289,-88 3:264,-20">
<path class="v-cursor" transform="translate(126,186)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>git status</code>：出現 <code>detected dubious ownership</code>。</li>
<li>看訊息裡的路徑，先確認這真的是你自己的 repo。</li>
<li>複製訊息建議的那一行來打，路徑用訊息裡的。</li>
<li>再打 <code>git status</code>，不再出現 dubious 就好了。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>終端機｜框錯誤與建議指令</div>

```text
fatal: detected dubious ownership in repository at '<repo 路徑>'
To add an exception for this directory, call:

        git config --global --add safe.directory <repo 路徑>
```

另一種寫法是 `fatal: unsafe repository ('<repo 路徑>' is owned by someone else)` [G25]。

## 原因

這個 repo 資料夾的擁有者（Windows 記錄是哪個帳號建的）和你現在登入的帳號不同，Git 為了安全，拒絕在別人的資料夾裡執行 [G25]。常見於外接硬碟、別的帳號建的資料夾、從別處整包複製過來的 repo（未驗證）。

## 解法

1. 先確認這真的是你自己的 repo、裡面的東西是你要的；來路不明就不要繼續。
2. 最乾淨的做法：把 repo 重新 clone 到你自己帳號底下的本機資料夾，例如 `C:\gh-projects\`，之後都在那裡工作 [G25]。
3. 一定要在原位置用：複製錯誤訊息裡建議的那一行來打，把 `<repo 路徑>` 換成訊息裡的路徑。
4. 再打一次 `git status`，不再出現 dubious 就好了。

```powershell
git config --global --add safe.directory <repo 路徑>
```

## 預防

repo 一律放在自己帳號建立的本機資料夾，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

## 來源

- [G25] Atlassian Support：Git command returns fatal error about dubious ownership — <https://support.atlassian.com/bitbucket-cloud/kb/git-command-returns-fatal-error-detected-dubious-ownership/>（單一來源）
