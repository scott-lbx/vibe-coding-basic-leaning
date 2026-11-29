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

各章最後的「常見狀況」；錯誤原文查[錯誤訊息總表](errors.md)，指令查[Git 指令總表](git-commands.md)。

</div>

<div markdown>

**左側目錄**

分部 → 章 → 課；點章名展開或收合。視窗較窄時在左上角 ☰。

</div>

</div>

!!! note "適用範圍"
    - **Rhino 8** 與 **Grasshopper 1**（GH1）。
    - 介面圖是亮色主題；深色主題內容相同（切換方法見 [VS Code 設定](win/vsc-settings.md)）。

## 觀念重點

想有系統地弄懂某個觀念，從對應的章讀起；代表課是那組觀念的核心。

<div class="tiles concepts" markdown>

<div class="tile door" markdown>

### Git 與 GitHub

Git 在電腦上存版本，GitHub 放 repo；branch 讓你先在旁邊試，兩邊改到同一段才要處理衝突。
{: .concept-desc }

- **章**　[第 4 章　Git 基礎](git/index.md)、[第 5 章　GitHub 同步](github/index.md)、[第 6 章　分支與協作](branch/index.md)、[第 10 章　Git 衝突處理](conflict/index.md)
- **代表課**　[Git、GitHub 與 VS Code 的分工](git/git-what.md)、[存成一版](git/git-commit.md)、[第一次上傳到 GitHub](github/github-first-upload.md)、[分支](branch/git-branch.md)、[衝突的成因](conflict/conflict-why.md)

</div>

<div class="tile door" markdown>

### VS Code 與 Rhino／GH

終端機與 VS Code 先設好；程式碼放 repo、用 VS Code 寫，Script 元件只留載入那幾行。
{: .concept-desc }

- **章**　[第 1 章　終端機與 VS Code](win/index.md)、[第 8 章　GH Script 元件](gh/index.md)
- **代表課**　[三種終端機](win/win-terminal.md)、[VS Code 擴充套件](win/vsc-extensions.md)、[Script 元件基本操作](gh/gh-script.md)、[VS Code 與 GH 的連接](gh/gh-link.md)

</div>

<div class="tile door" markdown>

### 虛擬環境

電腦裡通常有三個 Python，各有自己的套件；用 uv 或 conda 替每個專案建自己的環境。
{: .concept-desc }

- **章**　[第 3 章　Python 環境](py/index.md)
- **代表課**　[三種 Python 與環境工具](py/py-three.md)、[uv 新專案](py/py-uv.md)、[conda 與 Miniforge](py/py-conda.md)

</div>

<div class="tile door" markdown>

### 專案資料夾

根目錄放 README.md 給人看、AGENTS.md 給 AI 看，其餘照用途分資料夾。
{: .concept-desc }

- **章**　[第 2 章　專案資料夾](proj/index.md)
- **代表課**　[專案資料夾樣板](proj/proj-layout.md)

</div>

<div class="tile door" markdown>

### AI 工具

網頁對話只看得到你貼的內容；IDE 與 CLI 裡的 AI 能自己讀檔、改檔、跑指令。
{: .concept-desc }

- **章**　[第 9 章　AI 工具](ai/index.md)
- **代表課**　[三種 AI 工具形式](ai/ai-forms.md)、[AI 權限模式與 Plan 模式](ai/ai-permissions.md)、[AI 規則檔](ai/ai-rules.md)

</div>

<div class="tile door" markdown>

### 網站發布

GitHub Pages 把 repo 變成網站；免費帳號只能從 public repo 發布，網站任何人都看得到。
{: .concept-desc }

- **章**　[第 7 章　網站發布](pages/index.md)
- **代表課**　[GitHub Pages 基本設定](pages/pages-what.md)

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

開始之前的準備、三種終端機、VS Code 擴充套件與設定。
{: .chapter-desc }

- **1.1**　[開始之前的準備](win/win-start.md)
- **1.2**　[三種終端機](win/win-terminal.md)
- **1.3**　[VS Code 擴充套件](win/vsc-extensions.md)
- **1.4**　[VS Code 使用者設定與工作區設定](win/vsc-settings.md)

[常見狀況 6 張](win/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [2　專案資料夾](proj/index.md)

專案資料夾樣板：README 給人、AGENTS.md 給 AI。
{: .chapter-desc }

- **2.1**　[專案資料夾樣板](proj/proj-layout.md)

[常見狀況 1 張](proj/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [3　Python 環境](py/index.md)

三種 Python、uv 新專案、conda。
{: .chapter-desc }

- **3.1**　[三種 Python 與環境工具](py/py-three.md)
- **3.2**　[uv 新專案](py/py-uv.md)
- **3.3**　[conda 與 Miniforge](py/py-conda.md)

[常見狀況 2 張](py/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第二部　版本管理與發布 {#part-2}

本機的 Git、GitHub 同步、分支與協作，以及 GitHub Pages 網站。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [4　Git 基礎](git/index.md)

repo、commit、檔案狀態、歷史與復原。
{: .chapter-desc }

- **4.1**　[Git、GitHub 與 VS Code 的分工](git/git-what.md)
- **4.2**　[Git 安裝與初次設定](git/git-setup.md)
- **4.3**　[建立 repo](git/git-init.md)
- **4.4**　[存成一版](git/git-commit.md)
- **4.5**　[檔案狀態與差異](git/git-status.md)
- **4.6**　[commit 歷史查詢](git/git-log.md)
- **4.7**　[.gitignore 排除清單](git/git-ignore.md)
- **4.8**　[復原的三種方式](git/git-restore.md)

[常見狀況 6 張](git/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [5　GitHub 同步](github/index.md)

remote、第一次上傳、push、pull、clone 與 tag。
{: .chapter-desc }

- **5.1**　[遠端 repo](github/github-remote.md)
- **5.2**　[第一次上傳到 GitHub](github/github-first-upload.md)
- **5.3**　[上傳 commit](github/github-push.md)
- **5.4**　[下載更新](github/github-pull.md)
- **5.5**　[複製 repo](github/github-clone.md)
- **5.6**　[版本標籤](github/git-tag.md)

[常見狀況 9 張](github/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [6　分支與協作](branch/index.md)

branch、merge、stash、Pull Request、fork，以及 rebase、worktree、cherry-pick。
{: .chapter-desc }

- **6.1**　[分支](branch/git-branch.md)
- **6.2**　[合併分支](branch/git-merge.md)
- **6.3**　[暫存修改](branch/git-stash.md)
- **6.4**　[repo 共用與 Pull Request](branch/github-share.md)
- **6.5**　[別人 repo 的複本](branch/github-fork.md)
- **6.6**　[重接分支](branch/git-rebase.md)
- **6.7**　[多個工作資料夾](branch/git-worktree.md)
- **6.8**　[挑選單一 commit](branch/git-cherry-pick.md)

[常見狀況 1 張](branch/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [7　網站發布](pages/index.md)

GitHub Pages 的網址、公開範圍與發布來源。
{: .chapter-desc }

- **7.1**　[GitHub Pages 基本設定](pages/pages-what.md)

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

#### [8　GH Script 元件](gh/index.md)

Rhino 8 的執行環境、Script 元件操作、錯誤訊息與 VS Code 連接。
{: .chapter-desc }

- **8.1**　[Rhino 8 的 Script 執行環境](gh/gh-runtime.md)
- **8.2**　[Script 元件基本操作](gh/gh-script.md)
- **8.3**　[Script 元件的錯誤訊息](gh/gh-script-errors.md)
- **8.4**　[VS Code 與 GH 的連接](gh/gh-link.md)
- **8.5**　[rhinocode 終端機執行](gh/gh-rhinocode.md)

[常見狀況 5 張](gh/index.md#常見狀況)
{: .chapter-more }

</div>

<div class="chapter" markdown>

#### [9　AI 工具](ai/index.md)

三種 AI 工具形式、權限模式與規則檔。
{: .chapter-desc }

- **9.1**　[三種 AI 工具形式](ai/ai-forms.md)
- **9.2**　[AI 權限模式與 Plan 模式](ai/ai-permissions.md)
- **9.3**　[AI 規則檔](ai/ai-rules.md)

[常見狀況 7 張](ai/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

<div class="part" markdown>

### 第四部　進階 {#part-4}

讀完前三部之後再看的主題。
{: .part-desc }

<div class="chapters" markdown>

<div class="chapter" markdown>

#### [10　Git 衝突處理](conflict/index.md)

衝突的成因、merge 與 rebase 的衝突、stash 的衝突、二進位檔與預防。
{: .chapter-desc }

- **10.1**　[衝突的成因](conflict/conflict-why.md)
- **10.2**　[merge 衝突的處理](conflict/conflict-merge.md)
- **10.3**　[rebase 衝突的處理](conflict/conflict-rebase.md)
- **10.4**　[stash 的衝突](conflict/conflict-stash.md)
- **10.5**　[衝突的預防](conflict/conflict-prevent.md)

[常見狀況 2 張](conflict/index.md#常見狀況)
{: .chapter-more }

</div>

</div>

</div>

</div>

<!-- <<< 課程目錄 -->

## 狀況查找

**有錯誤訊息**：[錯誤訊息總表](errors.md)裡找原文的一段字（電腦按 ++ctrl+f++；手機用瀏覽器選單的「在網頁中尋找」）。

**查指令**：[Git 指令總表](git-commands.md)，每個指令連到教它的那一課。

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
- [GitHub 上看不到 commit](github/git-publish.md)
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
| <span class="chip chip-p2">次要</span> | 較少見的狀況；只標在狀況卡 |
