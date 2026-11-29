# gh-vibe-handbook 維護規則

給人與 AI 代理共用。規劃全文在 `PLAN.md`（§2 卡片格式、§3 目錄、§9 來源代號；開頭的 2026-11-29 決定優先）。

## 基本

- 只用繁體中文（台灣用語）；指令、識別字、錯誤原文、英文介面名保留英文。
- 讀者：用 AI 寫東西的新手，以及熟 Grasshopper、沒用過 Script 元件的人。兩者都當零程式基礎。
- 不收：演算法、程式語法、腳本內容（RhinoCommon、SDK）、外掛開發、GH 基本操作、練習題。
- 定位：自學手冊。觀念卡是「課」，依 `curriculum.yml` 排成 4 部 10 章；狀況卡放在各章的「常見狀況」。不加練習題、時間估計或進度追蹤。
- 建站：不用 Zensical 或其他建站框架（2026-11-29 決定）。改完卡片或 `curriculum.yml` 先跑 `tools/gen.py`（產生封面課程目錄、各章頁、錯誤總表，並檢查），再跑 `tools/build.py`（Markdown 轉成 `site/`，產生左側目錄，最後檢查全站連結）。本機看結果直接開 `site/index.html`。網站名稱與網址在 `curriculum.yml` 的 `site`；外框樣式在 `theme/`（`base.css`、`site.js`）。
- 左側目錄只放短標題：`build.py` 去掉標題結尾的全形括號補充（`gen.py` 的 `short_title`）；卡片頁的 H1 與 `title` 不變。
- 新增觀念卡：寫好卡後，把 slug 加進 `curriculum.yml` 對應章的 `lessons`（放在學習順序的位置），否則 `gen.py` 會報錯。狀況卡不用登記。

## 卡片

一張卡一個檔：`docs/<area>/<slug>.md`，area 是 win、proj、py、git、github、branch、pages、gh、ai、conflict 之一（章與資料夾一對一，順序見 `curriculum.yml`）。範本：`docs/win/win-terminal.md`（觀念卡）、`docs/github/git-rejected.md`（狀況卡）。

```yaml
---
slug: git-rejected          # 與檔名相同，上線後不改
type: problem               # concept | problem
title: "push 被拒（rejected、fetch first）"
area: git
rhino: []                   # 和 Rhino 有關才寫 [8]；本手冊只講 Rhino 8
errors: ["! [rejected] ..."] # 逐字錯誤原文；沒有就 []
errors_when: "之後的 push"  # 選用，≤12 字；同一句原文對到兩張卡時，總表用它區分
verified: untested          # tested | official-doc | untested
verified_env: ""            # 只有 tested 才寫實際測試環境
verified_date: ""
sources: [L1, G20]          # PLAN §9 代號
priority: P1                # P1 | P2；「次要」標籤只顯示在 P2 的狀況卡
related: [git-publish]      # 其他卡的 slug
---
```

`verified_env` 會原樣顯示在卡片標籤上，只寫讀者看得懂的環境，例如「Git for Windows 2.46.2（Git Bash）」；測試手法與紀錄檔路徑不寫在這裡。

**標題**（frontmatter `title` 與 `# H1` 相同）：名詞片語，不寫整句、不用「xxx：xxx」；錯誤原文或關鍵字放全形括號，例如「push 被拒（rejected、fetch first）」「三種終端機（PowerShell、cmd、Git Bash）」。同一件事全站同一個詞：終端機、VS Code、GH、Script 元件、repo、commit、push、Python 環境。

| 項目 | 一律寫 | 不寫 |
|---|---|---|
| branch | 內文寫 branch；標題與第一次的白話解釋可用「分支」，例如「branch（分支）」；main 可稱「主線」 | 支線 |
| Command Palette | **Command Palette**；每張卡第一次寫成「**Command Palette**（`Ctrl+Shift+P`，打指令名稱的輸入列）」 | 命令面板、指令面板 |
| 衝突記號 | 衝突記號（`<<<<<<<`、`=======`、`>>>>>>>`） | 衝突標記 |
| upstream | 只指 fork 時原作者的 repo；`git push -u` 寫「追蹤的遠端 branch」；錯誤原文照抄 | 兩種意思都叫 upstream |
| fork | 白話是「你帳號下的複本」 | 分叉（「分岔」留給 divergent） |
| 課的引用 | 用標題連結；連結文字用對方的標題，可省略括號 | 「見 4.8」這種課號（課號由工具產生，會變） |

**觀念卡**的段落順序：`# 標題` → 一句粗體結論（≤40 字）→ 動畫圖解 → `## 說明`（≤3 句、≤90 字；表格、指令不計）→ `## 常見狀況`（連到狀況卡）→ `## 來源`。

**狀況卡**的段落順序：`# 標題` → 動畫圖解 → `## 你會看到`（錯誤原文程式碼區塊；畫面由動畫的「實際操作」呈現）→ `## 原因`（≤2 句）→ `## 解法`（≤4 步，一步一句；指令另放程式碼區塊）→ `## 預防`（一句，可省）→ `## 來源`。

## 寫法

- **畫面**：用動畫的「實際操作」視圖重繪介面，不放實機截圖、不放佔位框（2026-11-29 決定，取代 PLAN 的 M1 截圖）。
- **按鈕與選單**：用英文介面名，粗體，例如 **Sync Changes**。不猜中文介面名。Windows 本身的畫面（環境變數、設定）用中文。
- **術語**第一次出現時，括號附 ≤12 字白話，例如「PATH（系統找程式的路徑清單）」。
- **指令**放程式碼區塊並標終端機：```` ```powershell ````、```` ```text ````（錯誤原文）、```` ```bash ````（只在 Git Bash 才能跑時）。實測輸出照紀錄保留開頭的 `$`；動畫的終端機一律畫 PowerShell（`PS>`）。
- **作者備註**（例如「範例在實測後改寫過」）不放內文，寫在來源段該行後面。
- **分頁**（工具或語言不同時）：

  ```markdown
  === "C#"

      內容（縮排 4 格）

  === "Python"

      內容
  ```

  全站固定名稱：`C#`／`Python`、`PowerShell`／`Git Bash`。只講 Rhino 8，不寫 Rhino 9（例外：來源段照抄的頁面標題可含「Rhino 9」，只要內文仍引用它佐證 Rhino 8 的事，例如 RH1、RH14、RH17）。
- **連結**：用相對路徑連到 `.md`，例如 `[標題](../git/git-publish.md)`。只連到 PLAN §3 有的 slug。
- **來源段**：每行 `- [代號] 名稱 — <網址>（官方｜單一來源｜課程）`；L1–L4 是本機草稿，不放網址，寫「本機草稿」。
- **誠實標示**：
  - 錯誤原文只收來源或實測紀錄裡有的；沒把握的整句後面加「（未驗證）」。
  - `errors` 欄裡沒核對過逐字原文的字串，結尾加 `（未驗證）`，例如 `"Filename too long（未驗證）"`；錯誤總表會去掉這個字尾並標「未核對」。
  - 卡片確實需要提到殘留詞清單裡的名稱（例如 NuGet 套件名），在 frontmatter 加 `allow_terms: [名稱]`。
  - `verified`：只有實際跑過才寫 `tested`，並在 `verified_env` 寫環境；依官方文件寫成的用 `official-doc`；其他一律 `untested`。
  - 數字、版本號要有來源代號。

## 動畫圖解（每張卡一個，兩個視圖）

- 每張卡在第一個 `## ` 標題之前放一個 `<figure class="anim">`：觀念卡放在粗體結論後，狀況卡放在 `# 標題` 後。
- 兩個視圖：`data-label="簡易觀念"`（方框、圖示、箭頭的示意動畫），以及 `data-label="實際操作（介面名）"`（用 SVG 重繪 VS Code、終端機、GitHub 網頁、Grasshopper 等介面，游標移動、點擊）。範本：`docs/git/git-commit.md`。
- 語法見 `docs/javascripts/anim.js` 開頭註解；可用 class 見 `docs/stylesheets/extra.css`「動畫圖解」以下；圖示見 `theme/anim-sprite.html`。
- 事實只取卡片文字；卡片沒有的介面字用灰色條。gh 區只畫載入那幾行，不畫腳本內容。
- 強調目前這一步用 `data-hl`（觀念視圖是墨色粗框，實際操作視圖是低飽和琥珀框），不要另寫強調色；紅色只給錯誤。文字色只用 extra.css 的 class（都已調到 ≥4.5:1），不要 inline 寫灰字。
- 檢查（不需建站）：`python tools/lint_anim.py`（結構、步數、圖示、座標、圖以外文字不得改動；這次任務本來就要改文字時加 `--allow-text`）；目視：`.venv\Scripts\python tools\build.py` 產生整站 `site/index.html`，全部動畫排在一頁的是 `site/anim-gallery/index.html`。
