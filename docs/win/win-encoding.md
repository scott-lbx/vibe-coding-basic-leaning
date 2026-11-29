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
