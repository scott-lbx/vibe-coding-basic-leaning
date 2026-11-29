---
slug: win-not-found
type: problem
title: 打指令說找不到：git、python、pip、claude、uv
area: win
rhino: []
errors:
  - "'claude' is not recognized as an internal or external command"
  - "claude : The term 'claude' is not recognized as the name of a cmdlet"
  - "Native installation exists but C:\\Users\\you\\.local\\bin is not in your PATH."
  - "'irm' is not recognized"
  - "The token '&&' is not a valid statement separator"
  - "Claude Code on Windows requires git-bash（未驗證）"
  - "Claude Code on Windows requires either Git for Windows (for bash) or PowerShell"
  - "'git' 不是內部或外部命令（未驗證）"
  - "git: command not found（未驗證）"
  - "Python was not found"
  - "which is not on PATH"
verified: untested
verified_env: ""
verified_date: ""
sources: [A8, A28, W3, W4, W7, W10, L1]
priority: P1
related: [win-terminal, win-exec-policy, git-setup, py-three, py-uv, ai-shell]
---

# 打指令說找不到：git、python、pip、claude、uv

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="終端機靠 PATH 清單找程式：資料夾不在清單裡就找不到，加進去並重開終端機後找得到">
<rect class="zone" x="16" y="40" width="190" height="220" rx="6"/>
<text x="111" y="30" text-anchor="middle">終端機</text>
<rect class="zone" x="236" y="40" width="230" height="220" rx="6" data-hl="1"/>
<text x="351" y="30" text-anchor="middle">PATH 清單</text>
<rect class="zone" x="496" y="40" width="208" height="220" rx="6"/>
<text x="600" y="30" text-anchor="middle">程式裝在這</text>
<use class="local" xlink:href="#i-terminal" x="83" y="56" width="56" height="56"/>
<text class="mono" x="111" y="136" text-anchor="middle" data-s="1-4">claude</text>
<text class="mono" x="111" y="136" text-anchor="middle" data-s="5">claude --version</text>
<text class="mono bad" x="111" y="172" text-anchor="middle" data-s="2-3">not recognized</text>
<use class="bad" xlink:href="#i-no" x="150" y="56" width="32" height="32" data-s="2-3"/>
<g data-s="3-4">
<use class="local" xlink:href="#i-undo" x="36" y="190" width="36" height="36"/>
<text class="sub" x="78" y="214">關掉重開</text>
</g>
<g data-s="5">
<use class="ok" xlink:href="#i-ok" x="150" y="56" width="32" height="32"/>
<text class="ok" x="111" y="172" text-anchor="middle">印出版本號</text>
</g>
<path class="arrow local flow" d="M184 84 H 246" marker-end="url(#a-arrow-local)" data-s="1"/>
<rect class="box" x="252" y="60" width="198" height="30" rx="4"/>
<rect class="fill-mute" x="266" y="72" width="120" height="6" rx="3"/>
<rect class="box" x="252" y="100" width="198" height="30" rx="4"/>
<rect class="fill-mute" x="266" y="112" width="150" height="6" rx="3"/>
<rect class="box" x="252" y="140" width="198" height="30" rx="4"/>
<rect class="fill-mute" x="266" y="152" width="100" height="6" rx="3"/>
<text class="sub ok" x="351" y="236" text-anchor="middle" data-s="4">加進 PATH</text>
<use class="local" xlink:href="#i-folder" x="568" y="60" width="64" height="64"/>
<text class="sub" x="600" y="146" text-anchor="middle">%USERPROFILE%</text>
<text class="sub bad" x="600" y="236" text-anchor="middle" data-s="2-3">不在清單裡</text>
<g data-at="1:252,0 2:252,0 3:252,0">
<rect class="box local" x="252" y="180" width="198" height="30" rx="4" data-hl="4"/>
<text class="mono local" x="351" y="200" text-anchor="middle">.local\bin</text>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>claude</code>，終端機到 <b>PATH</b>（找程式的路徑清單）裡找。</li>
<li>程式的資料夾不在清單裡，就說 <code>not recognized</code>。</li>
<li>剛裝完時終端機還在用舊的 PATH：先關掉重開。</li>
<li>還是不行，把 <code>.local\bin</code> 加進 PATH，再重開終端機。</li>
<li>打 <code>claude --version</code>，印出版本號就好了。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機、Windows 設定）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="PowerShell 說找不到 claude；重開終端機、在環境變數的 Path 新增 .local\bin 後印出版本">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<rect x="8" y="4" width="150" height="26" rx="4" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-terminal" x="16" y="9" width="16" height="16"/>
<rect class="v-code" x="38" y="13" width="90" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text>
<rect class="v-row" x="684" y="4" width="24" height="22" rx="3" data-hl="2"/>
<text class="v-dim" x="692" y="20">✕</text>
<rect class="t-bg" x="0.5" y="30" width="719" height="389.5"/>
<text class="t" x="16" y="56" data-s="1-2">PS C:\...&gt; claude</text>
<text class="t" x="16" y="56" data-s="3">PS C:\...&gt; claude --version</text>
<rect class="v-row" x="10" y="63" width="450" height="18" style="fill:none" data-hl="1"/>
<text class="t-err" x="16" y="76" data-s="1-6">claude : The term 'claude' is not recognized as the name of a cmdlet</text>
<rect x="16" y="68" width="140" height="8" rx="2" style="fill:#3a3a3a" data-s="7"/>
<text class="t" x="16" y="100" data-s="7">PS C:\...&gt;</text>
<rect class="t-caret" x="92" y="89" width="7" height="14" data-s="7"/>
<g data-s="4-6">
<rect class="m-box" x="120" y="110" width="440" height="290" rx="4"/>
<rect class="v-bar" x="120.5" y="110.5" width="439" height="28"/>
<text x="134" y="129">環境變數</text>
<text class="v-dim" x="540" y="129">✕</text>
<rect class="v-code" x="136" y="148" width="120" height="8" rx="2"/>
<rect class="v-input" x="136" y="162" width="408" height="96"/>
<rect class="v-code" x="146" y="170" width="60" height="8" rx="2"/>
<rect class="v-code" x="260" y="170" width="180" height="8" rx="2"/>
<rect class="v-row" x="137" y="186" width="406" height="22" data-hl="5-6"/>
<text x="146" y="201">Path</text>
<rect class="v-code" x="260" y="193" width="220" height="8" rx="2"/>
<rect class="v-code" x="146" y="215" width="70" height="8" rx="2"/>
<rect class="v-code" x="260" y="215" width="160" height="8" rx="2"/>
<rect class="v-code" x="146" y="237" width="50" height="8" rx="2"/>
<rect class="v-code" x="260" y="237" width="200" height="8" rx="2"/>
<rect class="g-btn2" x="304" y="276" width="72" height="24" rx="3"/>
<rect class="v-code" x="320" y="284" width="40" height="8" rx="2"/>
<rect class="g-btn2" x="384" y="276" width="72" height="24" rx="3"/>
<text x="420" y="292" text-anchor="middle">編輯</text>
<rect class="g-btn2" x="464" y="276" width="72" height="24" rx="3"/>
<rect class="v-code" x="480" y="284" width="40" height="8" rx="2"/>
<rect class="v-code" x="136" y="318" width="120" height="8" rx="2"/>
<rect class="v-input" x="136" y="332" width="408" height="56"/>
<rect class="v-code" x="146" y="342" width="80" height="8" rx="2"/>
<rect class="v-code" x="260" y="342" width="200" height="8" rx="2"/>
<rect class="v-code" x="146" y="364" width="60" height="8" rx="2"/>
<rect class="v-code" x="260" y="364" width="150" height="8" rx="2"/>
</g>
<g data-s="=6">
<rect class="m-box" x="190" y="150" width="420" height="240" rx="4"/>
<rect class="v-bar" x="190.5" y="150.5" width="419" height="28"/>
<rect class="v-code" x="204" y="160" width="100" height="8" rx="2"/>
<rect class="v-input" x="206" y="190" width="290" height="184"/>
<rect class="v-code" x="214" y="200" width="200" height="8" rx="2"/>
<rect class="v-code" x="214" y="222" width="160" height="8" rx="2"/>
<rect class="v-code" x="214" y="244" width="230" height="8" rx="2"/>
<rect class="m-sel" x="207" y="258" width="288" height="22"/>
<text x="214" y="273" style="font-family:Consolas,monospace">%USERPROFILE%\.local\bin</text>
<line class="v-caret" x1="378" y1="262" x2="378" y2="277"/>
<rect class="g-btn2" x="506" y="190" width="90" height="24" rx="3"/>
<text x="551" y="206" text-anchor="middle">新增</text>
<rect class="g-btn2" x="506" y="222" width="90" height="24" rx="3"/>
<rect class="v-code" x="526" y="230" width="50" height="8" rx="2"/>
<rect class="g-btn2" x="506" y="254" width="90" height="24" rx="3"/>
<rect class="v-code" x="526" y="262" width="50" height="8" rx="2"/>
<rect class="g-btn2" x="506" y="286" width="90" height="24" rx="3"/>
<rect class="v-code" x="526" y="294" width="50" height="8" rx="2"/>
</g>
<g data-s="=2"><circle class="v-click" cx="696" cy="16" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="420" cy="288" r="14"/></g>
<g data-s="=6"><circle class="v-click" cx="551" cy="202" r="14"/></g>
<g data-at="1:50,-130 2:276,-184 3:50,-130 4:-120,-76 5:0,88 6:131,2">
<path class="v-cursor" transform="translate(420,200)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>claude</code>，回紅字 <code>…is not recognized…</code>。</li>
<li>先按右上 <b>✕</b> 關掉終端機，再重開。</li>
<li>重開後打 <code>claude --version</code>，還是找不到。</li>
<li>開始選單搜「環境變數」，開「編輯您帳戶的環境變數」。</li>
<li>選 <b>Path</b>，按 <b>編輯</b>。</li>
<li>按 <b>新增</b>，填 <code>%USERPROFILE%\.local\bin</code>。</li>
<li>再關掉終端機重開，<code>claude --version</code> 印出版本號。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>PowerShell｜剛裝完沒重開｜框中文錯誤行</div>

<div class="shot-todo"><b>②</b>環境變數 Path｜編輯中｜框新增列</div>

<div class="shot-todo"><b>③</b>應用程式執行別名｜python.exe 開著｜框開關</div>

在終端機會看到其中一種（以 claude 為例；git、python、pip、uv 也是同一句，只是名稱換掉）：

```text
claude : The term 'claude' is not recognized as the name of a cmdlet
'claude' is not recognized as an internal or external command
'git' 不是內部或外部命令
git: command not found
```

第一行是 PowerShell，第二、三行是 cmd，第四行是 Git Bash；第三、四行的確切字樣未核對（未驗證）。中文版 Windows 會顯示對應的中文訊息（原文待實測補）。

## 原因

終端機（打字下指令的視窗）是靠 PATH（系統找程式的路徑清單）找程式的；程式沒裝、裝的資料夾不在 PATH 裡，或終端機在安裝前就開著、還在用舊的 PATH，就會說找不到。另一種情況是指令貼錯了終端機種類。

## 解法

1. 把終端機關掉重開；在 VS Code 裡的終端機，要把整個 VS Code 關掉再開（未驗證）。
2. 再打一次 `名稱 --version`（例如 `git --version`），有印出版本號就好了。
3. 還是找不到，打 `where.exe 名稱` 看系統找到哪一個；PowerShell 裡的 `where` 是另一個指令，什麼都不會列出，一定要打 `where.exe`。
4. 依你要用的工具，看下面分頁。

```powershell
git --version
where.exe git
```

=== "git"

    - 沒裝：照 [裝好 Git 先設](../git/git-setup.md) 裝 Git for Windows，裝完關掉終端機重開，再打 `git --version`。
    - Git Bash 裡看到 `git: command not found`，處理方式相同。

=== "python"

    - 打 `python` 跳出 Microsoft Store，或出現 `Python was not found`：這句來自 Windows 的佔位捷徑「應用程式執行別名」，不是 Python 本身。
    - 先打 `python --version`；印得出版本，就是已經裝好。
    - `where.exe python` 列出 `WindowsApps` 那一行不一定是假的：用 Python install manager 安裝時，真的 Python 也放在那裡。
    - 還沒裝：照 [三個 Python 怎麼選](../py/py-three.md) 裝 Python install manager；裝了舊版又被別名搶先，在開始選單搜尋「應用程式執行別名」，把 python.exe 關掉，或調整 PATH 順序。

    ```powershell
    python --version
    where.exe python
    ```

=== "pip"

    - `pip` 找不到，通常是 pip 所在的 Scripts 資料夾不在 PATH，或你以為的 Python 不是實際跑的那個。
    - 一律改打 `python -m pip`（或 `py -m pip`），保證裝進「這個 python」。
    - 裝完出現警告，結尾是 `which is not on PATH`：套件已經裝好，只是它附帶的指令所在資料夾不在 PATH；照警告列出的資料夾加進 PATH，或請 AI 改用 `python -m` 開頭的寫法執行（未驗證）。

    ```powershell
    python -m pip install 套件名稱
    python -m pip --version
    ```

=== "claude"

    | 你看到 | 原因 | 怎麼辦 |
    |---|---|---|
    | `'claude' is not recognized` | 安裝成功，但 `%USERPROFILE%\.local\bin` 不在 PATH | 先重開終端機；還不行，把這個資料夾加進使用者 PATH（下方指令） |
    | 安裝時 Setup notes 寫 `...\.local\bin is not in your PATH.` | 安裝程式只提醒，不會替你改 PATH | 同上 |
    | `'irm' is not recognized` | PowerShell 的安裝指令貼到 cmd 了 | 開 PowerShell（提示字元開頭有 `PS`）再貼 |
    | `The token '&&' is not a valid statement separator` | cmd 的安裝指令貼到 PowerShell 了 | 改貼 PowerShell 那一行（下方指令） |
    | `Claude Code on Windows requires git-bash` | 舊版 Claude Code 一定要 Git Bash | 重跑安裝指令更新到新版；新版沒有 Git Bash 時會改用 PowerShell |

    PowerShell 的安裝（也是更新）指令：

    ```powershell
    irm https://claude.ai/install.ps1 | iex
    ```

    把 `.local\bin` 加進使用者 PATH（PowerShell，跑完重開終端機）：

    ```powershell
    $currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
    [Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
    ```

    不想打指令，也可以在開始選單搜尋「環境變數」，開「編輯您帳戶的環境變數」，選 Path → **編輯** → **新增** `%USERPROFILE%\.local\bin`。

    新版若顯示 `requires either Git for Windows (for bash) or PowerShell`，代表兩種都找不到。Git 裝在特殊位置時，才需要在 Claude Code 的 settings.json 設 `CLAUDE_CODE_GIT_BASH_PATH`，指到那份 Git 的 `bin\bash.exe`；位置用 `where.exe git` 查。

=== "uv"

    - 用 winget 裝完 uv，要關掉終端機重開，再打 `uv --version`。
    - 還是找不到，打 `where.exe uv` 看有沒有列出路徑；用法見 [用 uv 開新專案](../py/py-uv.md)。

    ```powershell
    winget install --id=astral-sh.uv -e
    uv --version
    ```

## 預防

裝完任何工具，先關掉終端機重開（VS Code 要整個關掉重開，未驗證），再打 `名稱 --version` 確認。

## 來源

- [A8] Claude Code：Troubleshoot installation — <https://code.claude.com/docs/en/troubleshoot-install>（官方）
- [A28] Claude Code issue #53068（引用 changelog v2.1.120）— <https://github.com/anthropics/claude-code/issues/53068>（單一來源）
- [W3] Stack Overflow：where python 在 PowerShell 沒有輸出 — <https://stackoverflow.com/questions/67693360/command-where-python-does-not-return-anything-in-powershell>（單一來源）
- [W4] python is not recognized：every fix — <https://dev.to/kausarraza/python-is-not-recognized-as-an-internal-or-external-command-every-fix-3ii7>（單一來源）
- [W7] Python was not found（Microsoft Store）— <https://nilaykabariya.blog/fixes/python-was-not-found-microsoft-store-windows>（單一來源）
- [W10] uv：Working on projects — <https://docs.astral.sh/uv/guides/projects>（官方）
- [L1] Git 章草稿（Git 2.46.2，Git Bash）— 本機草稿
