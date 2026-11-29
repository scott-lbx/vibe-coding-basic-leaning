---
title: 首頁
hide:
  - toc
---

# GH × Vibe Coding 自學手冊

零程式基礎的設計與建築學生的自學手冊：終端機、VS Code、Git、Python 環境、GH 的 Script 元件與 AI 工具。不教程式、不教演算法。
{: .lead }

<div class="howto" markdown>

<div markdown>

**依序學習**

課程目錄由第 1 章讀起。每一課是一張觀念卡，附「簡易觀念／實際操作」動畫。

</div>

<div markdown>

**狀況查找**

各章最後的「常見狀況」；錯誤原文查[錯誤訊息總表](errors.md)。

</div>

<div markdown>

**左側目錄**

全部章節與課；視窗較窄時在左上角 ☰。

</div>

</div>

!!! note "適用範圍"
    - **Rhino 8** 與 **Grasshopper 1**（GH1）。
    - 介面圖是亮色主題；深色主題內容相同（切換方法見 [VS Code 設定](win/vsc-settings.md)）。

## 學習起點

<div class="tiles" markdown>

<div class="tile door door-ai" markdown>

### 指令與 Git 新手

[第 1 章　終端機與 VS Code](win/index.md) 起，依序到第 5 章。

</div>

<div class="tile door" markdown>

### GH 熟手、Script 元件新手

[1.1 三種終端機](win/win-terminal.md)，再到[第 6 章　GH Script 元件](gh/index.md)。

</div>

</div>

## 課程目錄

<!-- >>> 課程目錄（tools/gen.py 依 curriculum.yml 產生，勿手改） -->

<div class="course" markdown>

<div class="part" markdown>

### 第一部　基本工具 {#part-1}

終端機、VS Code、專案資料夾與 Python 環境。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [1　終端機與 VS Code](win/index.md)

三種終端機、VS Code 擴充套件與設定。
{: .chapter-desc }

- **1.1**　[三種終端機（PowerShell、cmd、Git Bash）](win/win-terminal.md)
- **1.2**　[VS Code 擴充套件（Python、C# Dev Kit）](win/vsc-extensions.md)
- **1.3**　[VS Code 使用者設定與工作區設定](win/vsc-settings.md)

[常見狀況 6 張](win/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [2　專案資料夾](proj/index.md)

專案資料夾樣板：README 給人、AGENTS.md 給 AI。
{: .chapter-desc }

- **2.1**　[專案資料夾樣板（README、AGENTS.md）](proj/proj-layout.md)

[常見狀況 1 張](proj/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [3　Python 環境](py/index.md)

三種 Python、uv 新專案、conda。
{: .chapter-desc }

- **3.1**　[三種 Python 與環境工具（venv、uv、conda）](py/py-three.md)
- **3.2**　[uv 新專案](py/py-uv.md)
- **3.3**　[conda 與 Miniforge](py/py-conda.md)

[常見狀況 2 張](py/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第二部　版本管理與發布 {#part-2}

Git 版本管理、GitHub 備份與共用、GitHub Pages 網站。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [4　Git 與 GitHub](git/index.md)

repo、commit、.gitignore、branch 與共用。
{: .chapter-desc }

- **4.1**　[Git、GitHub 與 VS Code 的分工](git/git-what.md)
- **4.2**　[Git 初次設定（版本、編輯器、noreply 身分）](git/git-setup.md)
- **4.3**　[commit 與歷史（Source Control Graph）](git/git-commit.md)
- **4.4**　[.gitignore 排除清單](git/git-ignore.md)
- **4.5**　[branch 支線](git/git-branch.md)
- **4.6**　[repo 共用與 Pull Request](git/github-share.md)

[常見狀況 18 張](git/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [5　網站發布](pages/index.md)

GitHub Pages 的網址、公開範圍與發布來源。
{: .chapter-desc }

- **5.1**　[GitHub Pages 基本設定（網址、公開、發布來源）](pages/pages-what.md)

[常見狀況 4 張](pages/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第三部　GH Script 元件與 AI 協作 {#part-3}

GH 的 Script 元件、VS Code 連接與 AI 工具。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [6　GH Script 元件](gh/index.md)

Rhino 8 的執行環境、Script 元件操作、錯誤訊息與 VS Code 連接。
{: .chapter-desc }

- **6.1**　[Rhino 8 的 Script 執行環境](gh/gh-runtime.md)
- **6.2**　[Script 元件基本操作](gh/gh-script.md)
- **6.3**　[Script 元件的錯誤訊息](gh/gh-script-errors.md)
- **6.4**　[VS Code 與 GH 的連接](gh/gh-link.md)
- **6.5**　[rhinocode 終端機執行](gh/gh-rhinocode.md)

[常見狀況 5 張](gh/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [7　AI 工具](ai/index.md)

三種 AI 工具形式、權限模式與規則檔。
{: .chapter-desc }

- **7.1**　[三種 AI 工具形式（網頁對話、IDE、CLI）](ai/ai-forms.md)
- **7.2**　[AI 權限模式與 Plan 模式](ai/ai-permissions.md)
- **7.3**　[AI 規則檔（AGENTS.md）](ai/ai-rules.md)

[常見狀況 7 張](ai/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

</div>

<!-- <<< 課程目錄 -->

## 狀況查找

**有錯誤訊息**：[錯誤訊息總表](errors.md)裡找原文的一段字（電腦按 ++ctrl+f++；手機用瀏覽器選單的「在網頁中尋找」）。

**沒有錯誤訊息**：

<div class="tiles" markdown>

<div class="tile" markdown>

### 修改未反映

- [VS Code 修改沒反映到 GH](gh/gh-unchanged.md)
- [網站沒更新](pages/pages-stale.md)
- [.gitignore 沒生效的檔案](git/git-still-tracked.md)
- [找不到套件](py/py-no-module.md)

</div>

<div class="tile" markdown>

### 內容不見

- [網站 404](pages/pages-404.md)
- [GitHub 上看不到 commit](git/git-publish.md)
- [開錯資料夾](win/vsc-open-folder.md)
- [回到之前的版本](git/git-undo.md)

</div>

<div class="tile" markdown>

### 工具選擇

- [三種 Python 與環境工具](py/py-three.md)
- [三種終端機](win/win-terminal.md)
- [VS Code 與 GH 的連接](gh/gh-link.md)
- [AI 權限模式](ai/ai-permissions.md)

</div>

</div>

## 卡片標籤

| 標籤 | 意思 |
|---|---|
| <span class="chip chip-concept">觀念卡</span> | 課程的一課：一張圖與幾句說明 |
| <span class="chip chip-problem">狀況卡</span> | 特定畫面或錯誤的解法 |
| <span class="chip chip-tested">已實測</span> | 標示環境下實際跑過 |
| <span class="chip chip-doc">依官方文件，未實測</span> | 依官方文件寫成，未在本手冊環境跑過 |
| <span class="chip chip-untested">未實測</span> | 依論壇或推論寫成，可能有誤 |
| <span class="chip chip-p2">次要</span> | 較少見的狀況 |
