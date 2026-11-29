---
title: 首頁
hide:
  - navigation
  - toc
---

# GH × Vibe Coding 速查手冊

工具與環境的速查卡：遇到狀況，找到一張卡、照著做。不教程式、不教演算法。

!!! note "先看這三行"
    - 本手冊以 **Grasshopper 1**（GH1）為主。
    - **Windows 10 只能用 Rhino 8**；Rhino 9 只支援 Windows 11。
    - 截圖是亮色主題，你的畫面可能是深色，內容相同（切換方法見 [VS Code 設定](win/vsc-settings.md)）。

## 看到錯誤訊息

到 **[錯誤訊息總表](errors.md)**，按 ++ctrl+f++ 貼上錯誤原文裡的一段字，點右欄的卡。

## 沒有錯誤訊息，但是……

<div class="tiles" markdown>

<div class="tile" markdown>

### 改了卻沒變

- [在 VS Code 改了，GH 結果沒變](gh/gh-unchanged.md)
- [push 了，網站部署失敗](pages/pages-actions-failed.md)
- [寫進 .gitignore 了，檔案還在](git/git-still-tracked.md)
- [AI 不照規則做](ai/ai-rules-ignored.md)
- [裝了套件還是 No module named](py/py-no-module.md)
- [GH 的 Python 找不到 numpy](gh/gh-r-pkg.md)

</div>

<div class="tile" markdown>

### 東西不見

- [網站顯示 404](pages/pages-404.md)
- [commit 了，GitHub 看不到](git/git-publish.md)
- [開錯資料夾，AI 找不到檔](win/vsc-open-folder.md)
- [改壞了想回到之前](git/git-undo.md)
- [資料夾該怎麼放](proj/proj-layout.md)
- [#load、# env: 找不到檔](gh/gh-path.md)

</div>

<div class="tile" markdown>

### 不知道選哪個

- [三個 Python：venv、uv、conda](py/py-three.md)
- [GitHub Pages 的發布來源](pages/pages-what.md)
- [AI 的權限模式](ai/ai-permissions.md)
- [PowerShell、cmd、Git Bash](win/win-terminal.md)
- [VS Code 和 GH 怎麼接](gh/gh-link.md)
- [Rhino 8 還是 Rhino 9](gh/gh-runtime.md)

</div>

</div>

## 從哪裡開始

只是起點清單，不必照順序讀完。

<div class="tiles" markdown>

<div class="tile door" markdown>

### 我會 GH、第一次碰 Script

1. [Rhino 8 與 9 的 Script 環境](gh/gh-runtime.md)
2. [Script 元件：放上畫布、開編輯器](gh/gh-script.md)
3. [元件變紅：錯誤在哪看](gh/gh-script-errors.md)
4. [VS Code 和 GH 怎麼接](gh/gh-link.md)
5. [路徑寫法](gh/gh-path.md)
6. [改了沒變](gh/gh-unchanged.md)
7. [找不到套件](gh/gh-r-pkg.md)

</div>

<div class="tile door door-ai" markdown>

### 我用 AI 寫東西、第一次碰 Git／環境

1. [終端機有三種](win/win-terminal.md)
2. [打指令說找不到](win/win-not-found.md)
3. [Git、GitHub、VS Code 差在哪](git/git-what.md)
4. [裝好 Git 先設定](git/git-setup.md)
5. [commit 了 GitHub 看不到](git/git-publish.md)
6. [改壞了想回到之前](git/git-undo.md)
7. [三個 Python 怎麼選](py/py-three.md)
8. [AI 的權限模式](ai/ai-permissions.md)

</div>

</div>

## 卡片頁首的標示

| 標示 | 意思 |
|---|---|
| <span class="chip chip-concept">觀念卡</span> | 一張圖加幾句話，說明一件事是什麼 |
| <span class="chip chip-problem">狀況卡</span> | 看到某個畫面或錯誤時怎麼解 |
| <span class="chip chip-tested">已實測</span> | 在標示的環境實際跑過 |
| <span class="chip chip-doc">依官方文件，未實測</span> | 照官方文件寫成，還沒在本手冊環境跑過 |
| <span class="chip chip-untested">未實測</span> | 依論壇或推論寫成，可能有誤 |
| <span class="chip chip-p2">次要</span> | 較少碰到的狀況 |

紅色虛線框「截圖待補」是預定拍攝的畫面，第一版還沒有實機截圖。
