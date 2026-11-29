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
