---
title: 首頁
hide:
  - toc
---

# GH × Vibe Coding 自學手冊

給零程式基礎的設計與建築學生自學：照章節學會終端機、VS Code、Git、Python 環境、Grasshopper 的 Script 元件與 AI 工具。不教程式、不教演算法。
{: .lead }

<div class="howto" markdown>

<div markdown>

**從頭學**

照下面的課程目錄一章一章讀。每一課是一張觀念卡，有可以切換「簡易觀念／實際操作」的動畫圖解。

</div>

<div markdown>

**卡關時**

每章最後有「遇到狀況」。看到錯誤訊息，就到[錯誤訊息總表](errors.md)找原文。

</div>

<div markdown>

**隨時跳轉**

左側目錄列出全部章節與課；手機或視窗較窄時，點左上角 ☰ 打開。

</div>

</div>

!!! note "先看這三行"
    - 本手冊以 **Grasshopper 1**（GH1）為主。
    - **Windows 10 只能用 Rhino 8**；Rhino 9 只支援 Windows 11。
    - 截圖是亮色主題，你的畫面可能是深色，內容相同（切換方法見 [VS Code 設定](win/vsc-settings.md)）。

## 從哪裡開始

<div class="tiles" markdown>

<div class="tile door door-ai" markdown>

### 沒打過指令、第一次碰 Git

從[第 1 章　終端機與 VS Code](win/index.md) 開始，照順序讀到第 5 章。

</div>

<div class="tile door" markdown>

### 會 GH、第一次碰 Script 元件

先讀 [1.1 終端機有三種](win/win-terminal.md)，再跳到[第 6 章　GH Script 與 VS Code](gh/index.md)。

</div>

</div>

## 課程目錄

<!-- >>> 課程目錄（tools/gen.py 依 curriculum.yml 產生，勿手改） -->

<div class="course" markdown>

<div class="part" markdown>

### 第一部　基本工具 {#part-1}

打指令的終端機、寫東西的 VS Code、放檔案的專案資料夾，以及 Python 環境。之後每一章都會用到。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [1　終端機與 VS Code](win/index.md)

認得三種終端機，把 VS Code 裝好、設好。
{: .chapter-desc }

- **1.1**　[終端機有三種：PowerShell、cmd、Git Bash](win/win-terminal.md)
- **1.2**　[要裝的擴充套件：Python、C# Dev Kit](win/vsc-extensions.md)
- **1.3**　[使用者設定與工作區設定（.vscode/settings.json）](win/vsc-settings.md)

[遇到狀況 6 張](win/index.md#遇到狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [2　專案資料夾](proj/index.md)

一個專案一個資料夾：README 給人看，AGENTS.md 給 AI 看。
{: .chapter-desc }

- **2.1**　[專案資料夾樣板：README 給人、AGENTS.md 給 AI](proj/proj-layout.md)

[遇到狀況 1 張](proj/index.md#遇到狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [3　Python 環境](py/index.md)

分清楚電腦上的幾個 Python，用 uv 開新專案。
{: .chapter-desc }

- **3.1**　[三個 Python，與 venv、uv、conda 怎麼選](py/py-three.md)
- **3.2**　[用 uv 開新專案](py/py-uv.md)
- **3.3**　[conda 與 Miniforge：(base)、服務條款錯誤](py/py-conda.md)

[遇到狀況 2 張](py/index.md#遇到狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第二部　版本管理與發布 {#part-2}

用 Git 存每一版、放上 GitHub 備份與分享，再用 GitHub Pages 變成網站。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [4　Git 與 GitHub](git/index.md)

repo、commit、.gitignore、branch，以及和別人共用。
{: .chapter-desc }

- **4.1**　[Git、GitHub、VS Code 差在哪（repo 與 .git）](git/git-what.md)
- **4.2**　[裝好 Git 先設：版本、編輯器、身分（noreply）](git/git-setup.md)
- **4.3**　[commit 與歷史（Source Control Graph）](git/git-commit.md)
- **4.4**　[.gitignore：什麼進 Git、什麼不進](git/git-ignore.md)
- **4.5**　[branch：先在支線上試](git/git-branch.md)
- **4.6**　[和別人共用 repo：協作者與 Pull Request](git/github-share.md)

[遇到狀況 18 張](git/index.md#遇到狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [5　網站發布](pages/index.md)

GitHub Pages 的網址、公開範圍與發布來源。
{: .chapter-desc }

- **5.1**　[GitHub Pages：網址、一律公開、發布來源](pages/pages-what.md)

[遇到狀況 4 張](pages/index.md#遇到狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第三部　GH Script 與 AI 協作 {#part-3}

在 Grasshopper 用 Script 元件、接上 VS Code，並讓 AI 安全地幫你改。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [6　GH Script 與 VS Code](gh/index.md)

Rhino 8 與 9 的差別、Script 元件怎麼用、錯誤在哪看、怎麼接 VS Code。
{: .chapter-desc }

- **6.1**　[Rhino 8 與 9 的 Script 執行環境不一樣](gh/gh-runtime.md)
- **6.2**　[Script 元件：放上畫布、開編輯器、改輸入輸出](gh/gh-script.md)
- **6.3**　[元件變紅：錯誤在哪看、怎麼複製給 AI](gh/gh-script-errors.md)
- **6.4**　[VS Code 和 GH 怎麼接（總覽）](gh/gh-link.md)
- **6.5**　[Rhino 9 的 Script Package References（PEP 723）](gh/gh-pep723.md)
- **6.6**　[rhinocode：從終端機叫 Rhino 跑腳本](gh/gh-rhinocode.md)

[遇到狀況 5 張](gh/index.md#遇到狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [7　AI 工具](ai/index.md)

三種 AI 工具碰得到的範圍、權限模式，以及規則檔。
{: .chapter-desc }

- **7.1**　[網頁對話、IDE、CLI：AI 碰得到的不一樣](ai/ai-forms.md)
- **7.2**　[權限模式與 Plan 模式（Shift+Tab）](ai/ai-permissions.md)
- **7.3**　[規則檔：AGENTS.md 寫什麼](ai/ai-rules.md)

[遇到狀況 7 張](ai/index.md#遇到狀況)
{: .chapter-more }

</div>

</div>

</div>

</div>

<!-- <<< 課程目錄 -->

## 卡關了

**看到錯誤訊息**：到[錯誤訊息總表](errors.md)，找錯誤原文裡的一段字（電腦按 ++ctrl+f++；手機用瀏覽器選單的「在網頁中尋找」），點右欄的卡。

**沒有錯誤訊息，但是……**

<div class="tiles" markdown>

<div class="tile" markdown>

### 改了卻沒變

- [在 VS Code 改了，GH 結果沒變](gh/gh-unchanged.md)
- [push 了，網站沒更新](pages/pages-stale.md)
- [寫進 .gitignore 了，檔案還在](git/git-still-tracked.md)
- [裝了套件還是 No module named](py/py-no-module.md)

</div>

<div class="tile" markdown>

### 東西不見

- [網站顯示 404](pages/pages-404.md)
- [commit 了，GitHub 看不到](git/git-publish.md)
- [開錯資料夾，AI 找不到檔](win/vsc-open-folder.md)
- [改壞了想回到之前](git/git-undo.md)

</div>

<div class="tile" markdown>

### 不知道選哪個

- [三個 Python：venv、uv、conda](py/py-three.md)
- [PowerShell、cmd、Git Bash](win/win-terminal.md)
- [VS Code 和 GH 怎麼接](gh/gh-link.md)
- [Rhino 8 還是 Rhino 9](gh/gh-runtime.md)

</div>

</div>

## 卡片頁首的標示

| 標示 | 意思 |
|---|---|
| <span class="chip chip-concept">觀念卡</span> | 課程裡的一課：一張圖加幾句話，說明一件事是什麼 |
| <span class="chip chip-problem">狀況卡</span> | 看到某個畫面或錯誤時怎麼解 |
| <span class="chip chip-tested">已實測</span> | 在標示的環境實際跑過 |
| <span class="chip chip-doc">依官方文件，未實測</span> | 照官方文件寫成，還沒在本手冊環境跑過 |
| <span class="chip chip-untested">未實測</span> | 依論壇或推論寫成，可能有誤 |
| <span class="chip chip-p2">次要</span> | 較少碰到的狀況 |

灰色虛線框「截圖待補」是預定拍攝的畫面，第一版還沒有實機截圖。
