---
slug: win-exec-policy
type: problem
title: running scripts is disabled（venv、conda 啟用失敗）
area: win
rhino: []
errors:
  - "cannot be loaded because running scripts is disabled on this system"
  - "For more information, see about_Execution_Policies"
  - "CondaError: Run 'conda init' before 'conda activate'"
verified: official-doc
verified_env: ""
verified_date: ""
sources: [W1, W12, A8]
priority: P1
related: [win-terminal, win-not-found, py-three, py-conda]
---

# running scripts is disabled（venv、conda 啟用失敗）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="執行原則像門口的規則：Restricted 擋下腳本檔，改成 RemoteSigned 後自己電腦上的腳本可以跑">
<rect class="zone" x="16" y="40" width="180" height="210" rx="6"/>
<text x="106" y="30" text-anchor="middle">腳本檔</text>
<rect class="zone" x="220" y="40" width="270" height="210" rx="6" data-hl="2-3"/>
<text x="355" y="30" text-anchor="middle">執行原則</text>
<rect class="zone" x="514" y="40" width="190" height="210" rx="6"/>
<text x="609" y="30" text-anchor="middle">PowerShell</text>
<use class="bad" xlink:href="#i-lock" x="327" y="64" width="56" height="56" data-s="1-2"/>
<use class="ok" xlink:href="#i-lock" x="327" y="64" width="56" height="56" data-s="3"/>
<text class="mono bad" x="355" y="186" text-anchor="middle" data-s="1-2">Restricted</text>
<text class="mono ok" x="355" y="186" text-anchor="middle" data-s="3">RemoteSigned</text>
<text class="sub" x="355" y="208" text-anchor="middle" data-s="3">只改 CurrentUser</text>
<text class="sub bad" x="355" y="236" text-anchor="middle" data-s="=2">running scripts is disabled</text>
<text class="sub" x="355" y="236" text-anchor="middle" data-s="5">要有數位簽章才跑</text>
<path class="arrow ok flow" d="M392 98 H 572" marker-end="url(#a-arrow-ok)" data-s="4"/>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="642" y="60" width="32" height="32"/>
<text class="ok" x="609" y="186" text-anchor="middle">啟用成功</text>
</g>
<g data-s="5">
<use class="remote" xlink:href="#i-file" x="78" y="70" width="56" height="56"/>
<use class="remote" xlink:href="#i-globe" x="118" y="100" width="28" height="28"/>
<text class="sub" x="106" y="148" text-anchor="middle">網路下載的腳本</text>
</g>
<g data-at="1:-503,0 2:-331,0 3:-331,0">
<use class="local" xlink:href="#i-file" x="581" y="70" width="56" height="56"/>
<text class="mono local" x="609" y="148" text-anchor="middle">Activate.ps1</text>
</g>
</svg>
<ol class="anim-steps">
<li>啟用 venv 要跑一個腳本檔 <code>Activate.ps1</code>。</li>
<li>預設執行原則是 <code>Restricted</code>：腳本檔一律不跑，跳紅字。</li>
<li>只改自己帳號（<code>CurrentUser</code>）的原則，改成 <code>RemoteSigned</code>。</li>
<li>自己電腦上的腳本可以跑了，venv 啟用成功。</li>
<li>從網路下載的腳本，要有數位簽章才跑。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="PowerShell 啟用 venv 被擋，改執行原則、確認後重開終端機再啟用">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<rect class="v-code" x="38" y="13" width="90" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text>
<rect class="v-row" x="684" y="4" width="24" height="22" rx="3" data-hl="5"/>
<text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<g data-s="1-5">
<text class="t" x="16" y="56">PS C:\...&gt; .venv\Scripts\Activate.ps1</text>
<rect class="v-row" x="10" y="63" width="626" height="36" style="fill:none" data-hl="2"/>
<text class="t-err" x="16" y="76">... cannot be loaded because running scripts is disabled on this system. For more information,</text>
<text class="t-err" x="16" y="94">see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.</text>
</g>
<text class="t" x="16" y="124" data-s="3-5">PS C:\...&gt; Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser</text>
<g data-s="4-5">
<text class="t" x="16" y="148">PS C:\...&gt; Get-ExecutionPolicy -List</text>
<rect x="40" y="164" width="60" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="150" y="164" width="100" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="186" width="90" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="150" y="186" width="70" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="204" width="70" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="150" y="204" width="70" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="40" y="222" width="60" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="150" y="222" width="70" height="8" rx="2" style="fill:#3a3a3a"/>
<rect class="v-row" x="34" y="238" width="210" height="19" style="fill:none" data-hl="4"/>
<text class="t" x="40" y="252">CurrentUser</text>
<text class="t-ok" x="150" y="252">RemoteSigned</text>
<text class="t" x="40" y="274">LocalMachine</text>
<rect x="150" y="266" width="70" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="6">
<text class="t" x="16" y="56">PS C:\...&gt; .venv\Scripts\Activate.ps1</text>
<text class="t" x="16" y="76">PS C:\...&gt;</text>
<rect class="t-caret" x="92" y="65" width="7" height="14"/>
</g>
<g data-s="=3"><circle class="v-click" cx="580" cy="120" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="696" cy="16" r="12"/></g>
<g data-at="1:220,-50 2:350,-18 3:280,30 4:-40,160 5:396,-74">
<path class="v-cursor" transform="translate(300,90)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>.venv\Scripts\Activate.ps1</code>，出現一大段紅字。</li>
<li>重點是 <code>running scripts is disabled</code>：被執行原則擋下。</li>
<li>點終端機，貼上 <code>Set-ExecutionPolicy</code> 那一行。</li>
<li>打第二行確認：<b>CurrentUser</b> 變成 <code>RemoteSigned</code>。</li>
<li>按右上 <b>✕</b> 關掉終端機。</li>
<li>重開後再啟用一次 venv，不再出現紅字。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>PowerShell｜執行 Activate.ps1｜框紅字錯誤</div>

在 PowerShell 啟用 venv（虛擬環境，專案專用的套件箱）時，會出現一大段紅字：

```text
... cannot be loaded because running scripts is disabled on this system. For more information, see about_Execution_Policies at https:/go.microsoft.com/fwlink/?LinkID=135170.
```

用 conda 時則是：

```text
CondaError: Run 'conda init' before 'conda activate'
```

中文版 Windows 會顯示對應的中文訊息（原文待實測補）。

## 原因

Windows 電腦上 PowerShell 的預設執行原則（決定能不能跑腳本檔的規則）是 `Restricted`，任何腳本檔與設定檔都不執行。啟用 venv 的 `Activate.ps1`、conda 初始化寫進的 PowerShell 設定檔都是腳本檔，conda 的錯誤多半也是因此而來 [W12]。

## 解法

1. 在 PowerShell 終端機貼下面第一行，只改你自己這個帳號（`CurrentUser`）的設定；官方說要改全機（`LocalMachine`）才需要以系統管理員執行。
2. 再打第二行 `Get-ExecutionPolicy -List`，看到 `CurrentUser` 那一列變成 `RemoteSigned` 就改好了。
3. 關掉終端機重開，再啟用一次 venv（`.venv\Scripts\Activate.ps1`）或 `conda activate`。
4. 還是被擋：PowerShell 7（`pwsh`）和 Windows 內建的 PowerShell 設定分開存，要在你用的那一個裡再跑一次；若訊息說被 Group Policy（學校或公司統一管理的設定）蓋過，就請管理電腦的人處理。

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Get-ExecutionPolicy -List
```

`RemoteSigned` 的意思是：自己電腦上的腳本可以跑，從網路下載的腳本要有數位簽章才跑。不想改設定，也可以先改用 cmd 終端機啟用 venv（未驗證）。

## 預防

新電腦裝好 Python 或 conda 後，先跑一次上面兩行。

## 來源

- [W1] Microsoft Learn：Set-ExecutionPolicy — <https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy?view=powershell-7.6>（官方）
- [W12] conda issue #15762 — <https://github.com/conda/conda/issues/15762>（單一來源）
- [A8] Claude Code：Troubleshoot installation（錯誤原文範例）— <https://code.claude.com/docs/en/troubleshoot-install>（官方）
