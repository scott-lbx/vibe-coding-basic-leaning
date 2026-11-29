---
slug: win-encoding
type: problem
title: 中文變亂碼或檔案讀不了（cp950、UTF-16、Big5）
area: win
rhino: []
errors:
  - "UnicodeDecodeError: 'cp950' codec can't decode"
  - "'cp950' codec can't encode"
verified: untested
verified_env: ""
verified_date: ""
sources: [W2, W5, V8, L1]
priority: P2
related: [win-terminal, vsc-settings, git-setup, py-three]
---

# 中文變亂碼或檔案讀不了（cp950、UTF-16、Big5）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="寫檔用 Big5、讀檔用 UTF-8 就變亂碼；用同一種編碼讀，再存成 UTF-8">
<rect class="zone" x="16" y="40" width="200" height="210" rx="6"/>
<text x="116" y="30" text-anchor="middle">寫檔</text>
<rect class="zone" x="260" y="40" width="200" height="210" rx="6" data-hl="4"/>
<text x="360" y="30" text-anchor="middle">檔案</text>
<rect class="zone" x="504" y="40" width="200" height="210" rx="6" data-hl="2-3"/>
<text x="604" y="30" text-anchor="middle">讀檔</text>
<use class="local" xlink:href="#i-editor" x="88" y="60" width="56" height="56"/>
<text class="sub" x="116" y="140" text-anchor="middle">舊檔、舊程式</text>
<text class="mono local" x="116" y="176" text-anchor="middle">Big5（cp950）</text>
<use class="local" xlink:href="#i-file" x="332" y="60" width="56" height="56"/>
<text class="sub" x="360" y="140" text-anchor="middle">存成位元組</text>
<text class="mono local" x="360" y="176" text-anchor="middle" data-s="1-3">Big5</text>
<text class="mono ok" x="360" y="176" text-anchor="middle" data-s="4">UTF-8</text>
<text class="sub ok" x="360" y="216" text-anchor="middle" data-s="4">Save with Encoding</text>
<use class="local" xlink:href="#i-editor" x="576" y="60" width="56" height="56"/>
<text class="sub" x="604" y="140" text-anchor="middle">VS Code</text>
<g data-s="2">
<text class="mono bad" x="604" y="176" text-anchor="middle" data-s="=2">UTF-8</text>
<text class="mono ok" x="604" y="176" text-anchor="middle" data-s="=3">Big5</text>
<text class="mono ok" x="604" y="176" text-anchor="middle" data-s="4">UTF-8</text>
<text class="bad" x="604" y="216" text-anchor="middle" data-s="=2">中文變亂碼</text>
<text class="ok" x="604" y="216" text-anchor="middle" data-s="3">中文正常</text>
</g>
<path class="arrow local flow" d="M150 90 H 326" marker-end="url(#a-arrow-local)"/>
<path class="arrow local flow" d="M394 90 H 570" marker-end="url(#a-arrow-local)" data-s="2"/>
</svg>
<ol class="anim-steps">
<li>存文字要選一種編碼：把字變成位元組的規則。</li>
<li>舊檔用 Big5（cp950）寫，VS Code 用 UTF-8 讀：變亂碼。</li>
<li>改用 Big5 重新開啟（Reopen with Encoding），字就正常。</li>
<li>再存成 UTF-8（Save with Encoding），多數新工具都讀得懂。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 狀態列的編碼標籤：用 Big5 重新開啟，再存成 UTF-8">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect class="v-code" x="320" y="11" width="80" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect class="v-bar" x="46.5" y="30" width="673" height="30"/>
<rect x="46.5" y="30" width="140" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="54" y="37" width="16" height="16"/>
<rect class="v-code" x="76" y="41" width="80" height="8" rx="2"/>
<text class="v-dim" x="74" y="92" text-anchor="end">1</text><rect class="v-code2" x="86" y="84" width="120" height="9" rx="2"/>
<text class="v-dim" x="74" y="112" text-anchor="end">2</text><rect class="v-code" x="86" y="104" width="260" height="9" rx="2"/>
<text class="v-dim" x="74" y="132" text-anchor="end">3</text>
<text class="v-dim" x="74" y="152" text-anchor="end">4</text><rect class="v-code" x="86" y="144" width="200" height="9" rx="2"/>
<text class="v-dim" x="74" y="172" text-anchor="end">5</text>
<rect class="v-row" x="82" y="158" width="130" height="20" data-hl="1"/>
<text x="86" y="173" style="fill:#5a7a5a" data-s="1-2"># ����</text>
<text x="86" y="173" style="fill:#5a7a5a" data-s="3"># 中文註解</text>
<text class="v-dim" x="74" y="192" text-anchor="end">6</text><rect class="v-code" x="86" y="184" width="300" height="9" rx="2"/>
<text class="v-dim" x="74" y="212" text-anchor="end">7</text><rect class="v-code" x="106" y="204" width="220" height="9" rx="2"/>
<text class="v-dim" x="74" y="232" text-anchor="end">8</text><rect class="v-code2" x="106" y="224" width="90" height="9" rx="2"/>
<text class="v-dim" x="74" y="252" text-anchor="end">9</text>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<rect x="14" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<rect x="500" y="404" width="70" height="8" rx="2" style="fill:#5a8fc4"/>
<rect x="650" y="404" width="50" height="8" rx="2" style="fill:#5a8fc4"/>
<rect class="v-row" x="584" y="398" width="48" height="20" rx="2" style="fill:none" data-hl="1"/>
<rect class="v-row" x="584" y="398" width="48" height="20" rx="2" style="fill:none" data-hl="4"/>
<text class="v-status-t" x="608" y="412" text-anchor="middle" data-s="1-2">UTF-8</text>
<rect x="592" y="404" width="32" height="8" rx="2" style="fill:#7aa6d4" data-s="3-4"/>
<text class="v-status-t" x="608" y="412" text-anchor="middle" data-s="5">UTF-8</text>
<g data-s="=2">
<rect class="m-box" x="210" y="38" width="300" height="52" rx="4"/>
<rect class="m-sel" x="211" y="41" width="298" height="22"/>
<text class="m-t" x="222" y="56">Reopen with Encoding</text>
<text class="m-t" x="222" y="80">Save with Encoding</text>
</g>
<g data-s="=4">
<rect class="m-box" x="210" y="38" width="300" height="52" rx="4"/>
<rect class="m-sel" x="211" y="65" width="298" height="22"/>
<text class="m-t" x="222" y="56">Reopen with Encoding</text>
<text class="m-t" x="222" y="80">Save with Encoding</text>
</g>
<g data-s="=3">
<rect class="m-box" x="210" y="38" width="300" height="96" rx="4"/>
<rect class="v-code" x="222" y="48" width="120" height="8" rx="2"/>
<rect class="v-code" x="222" y="70" width="150" height="8" rx="2"/>
<rect class="m-sel" x="211" y="85" width="298" height="22"/>
<text class="m-t" x="222" y="100">Big5</text>
<rect class="v-code" x="222" y="114" width="100" height="8" rx="2"/>
</g>
<g data-s="=5">
<rect class="m-box" x="210" y="38" width="300" height="96" rx="4"/>
<rect class="m-sel" x="211" y="41" width="298" height="22"/>
<text class="m-t" x="222" y="56">UTF-8</text>
<rect class="v-code" x="222" y="70" width="150" height="8" rx="2"/>
<rect class="v-code" x="222" y="92" width="120" height="8" rx="2"/>
<rect class="v-code" x="222" y="114" width="100" height="8" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="600" cy="402" r="12"/></g>
<g data-s="=2"><circle class="v-click" cx="300" cy="52" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="300" cy="96" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="300" cy="76" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="300" cy="52" r="12"/></g>
<g data-at="1:300,350 3:0,44 4:0,24">
<path class="v-cursor" transform="translate(300,52)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>中文註解變怪字：點右下角狀態列的編碼標籤 <code>UTF-8</code>。</li>
<li>選 <b>Reopen with Encoding</b>。</li>
<li>選 <b>Big5</b>：中文註解恢復正常。</li>
<li>再點一次標籤，選 <b>Save with Encoding</b>。</li>
<li>選 <b>UTF-8</b> 存回去，標籤顯示 <code>UTF-8</code>。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 狀態列｜Big5 檔亂碼｜框編碼標籤</div>

<div class="shot-todo"><b>②</b>終端機｜cp950 traceback｜框 codec 名稱</div>

常見三種：VS Code 打開舊檔，中文註解變成怪字；Python 跑到一半報錯，訊息裡有 `cp950`；PowerShell 用 `>` 存出來的檔，Git 說它是二進位檔。

```text
UnicodeDecodeError: 'cp950' codec can't decode
```

## 原因

存文字時要選一種編碼（把字變成位元組的規則）：繁中 Windows 的舊檔與舊程式慣用 Big5（cp950），VS Code 與多數新工具用 UTF-8，Windows PowerShell 5.1 的 `>` 則寫成 UTF-16。寫檔和讀檔的一方用的編碼不同，中文就變亂碼或讀不了。

## 解法

1. 先看 VS Code 右下角狀態列的編碼標籤（例如 `UTF-8`、`UTF-16 LE`），知道這個檔現在被當成哪一種。
2. 舊檔中文亂碼：點那個標籤 → **Reopen with Encoding** 選 Big5，字變正常後再點一次 → **Save with Encoding** 選 UTF-8 存回去。
3. Python 報 `'cp950' codec`：在開始選單搜尋「環境變數」，開「編輯您帳戶的環境變數」新增 `PYTHONUTF8`，值填 `1`，重開終端機；或請 AI 在讀寫檔那一行加上 `encoding="utf-8"`。
4. PowerShell 用 `>` 存出的檔（例如 `pip freeze > requirements.txt`）被 Git 當成二進位檔：點狀態列的編碼標籤 → **Save with Encoding** 選 UTF-8；以後在 cmd 跑同一行，或改用 uv 管套件清單（未驗證）。

設好 `PYTHONUTF8` 後，在新開的終端機確認，印出 `1` 就生效了：

```powershell
python -c "import sys; print(sys.flags.utf8_mode)"
```

- 單一來源說 Python 3.15 起預設就用 UTF-8，3.14 以前才會這樣（未驗證）。
- Rhino 內建的 Python 3.9／3.13 是否受影響（未驗證）。
- Git 把中文檔名顯示成 `\345\261` 這類數字，是另一件事，見 [裝好 Git 先設](../git/git-setup.md)。

## 預防

新檔一律存成 UTF-8；常開舊的 Big5 檔，就在 VS Code 設定裡打開 `files.autoGuessEncoding`。

## 來源

- [W2] Microsoft Learn：about_Character_Encoding（PowerShell 5.1）— <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1>（官方）
- [W5] Python cp950 與 UTF-8 — <https://vervecode.dev/workflow/python-cp950-utf8>（單一來源）
- [V8] VS Code：Basic editing — <https://code.visualstudio.com/docs/editing/codebasics>（官方）
- [L1] Git 章草稿實測紀錄（PowerShell 5.1 `>` 可能寫成 UTF-16）— 本機草稿
