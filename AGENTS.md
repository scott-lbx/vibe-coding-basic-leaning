# gh-vibe-handbook 維護規則

給人與 AI 代理共用。規劃全文在 `PLAN.md`（§2 卡片格式、§3 目錄、§5 截圖規範、§9 來源代號）。

## 基本

- 只用繁體中文（台灣用語）；指令、識別字、錯誤原文、英文介面名保留英文。
- 讀者：用 AI 寫東西的新手，以及熟 Grasshopper、沒用過 Script 元件的人。兩者都當零程式基礎。
- 不收：演算法、程式語法、腳本內容（RhinoCommon、SDK）、外掛開發、GH 基本操作、練習題。
- 定位：自學手冊。觀念卡是「課」，依 `curriculum.yml` 排成 3 部 7 章；狀況卡放在各章的「遇到狀況」。不加練習題、時間估計或進度追蹤。
- 建站：Zensical 0.1.4，設定檔 `zensical.toml`。改完卡片或 `curriculum.yml` 先跑 `tools/gen.py`（產生封面課程目錄、各章頁、錯誤總表與 nav，並檢查）。本機看結果用 `tools/preview.py`（不需建站）。
- 新增觀念卡：寫好卡後，把 slug 加進 `curriculum.yml` 對應章的 `lessons`（放在學習順序的位置），否則 `gen.py` 會報錯。狀況卡不用登記。

## 卡片

一張卡一個檔：`docs/<area>/<slug>.md`，area 是 win、git、pages、py、gh、ai、proj 之一。範本：`docs/win/win-terminal.md`（觀念卡）、`docs/git/git-rejected.md`（狀況卡）。

```yaml
---
slug: git-rejected          # 與檔名相同，上線後不改
type: problem               # concept | problem
title: "push 被拒：rejected（fetch first）"
area: git
rhino: []                   # 和 Rhino 有關才寫，例如 [8, 9]
errors: ["! [rejected] ..."] # 逐字錯誤原文；沒有就 []
verified: untested          # tested | official-doc | untested
verified_env: ""            # 只有 tested 才寫實際測試環境
verified_date: ""
sources: [L1, G20]          # PLAN §9 代號
priority: P1                # P1 | P2
related: [git-publish]      # 其他卡的 slug
---
```

**觀念卡**的段落順序：`# 標題` → 一句粗體結論（≤40 字）→ 截圖或自繪圖 → `## 說明`（≤3 句、≤90 字；表格、指令不計）→ `## 常見狀況`（連到狀況卡）→ `## 來源`。

**狀況卡**的段落順序：`# 標題` → `## 你會看到`（截圖＋錯誤原文程式碼區塊）→ `## 原因`（≤2 句）→ `## 解法`（≤4 步，一步一句；指令另放程式碼區塊）→ `## 預防`（一句，可省）→ `## 來源`。

## 寫法

- **截圖尚未拍**（M1 才拍）：用佔位框，內容照 PLAN §3「截圖內容」欄，①②③ 各一個：
  `<div class="shot-todo"><b>①</b>畫面｜狀態｜框哪裡</div>`。不要放假圖、不要用本機截圖。
- **自繪圖**用 Mermaid（```` ```mermaid ````），只限 PLAN 標「＋繪」的卡。
- **按鈕與選單**：用英文介面名，粗體，例如 **Sync Changes**。中文介面名 M1 實機抄錄後再補成「英文名（中文名）」，現在不要猜。Windows 本身的畫面（環境變數、設定）用中文。
- **術語**第一次出現時，括號附 ≤12 字白話，例如「PATH（系統找程式的路徑清單）」。
- **指令**放程式碼區塊並標終端機：```` ```powershell ````、```` ```text ````（錯誤原文）、```` ```bash ````（只在 Git Bash 才能跑時）。
- **分頁**（工具或語言不同時）：

  ```markdown
  === "C#"

      內容（縮排 4 格）

  === "Python"

      內容
  ```

  全站固定名稱：`C#`／`Python`、`Rhino 8`／`Rhino 9`、`PowerShell`／`Git Bash`。
- **連結**：用相對路徑連到 `.md`，例如 `[標題](../git/git-publish.md)`。只連到 PLAN §3 有的 slug。
- **來源段**：每行 `- [代號] 名稱 — <網址>（官方｜單一來源｜課程）`；L1–L4 是本機草稿，不放網址，寫「本機草稿」。
- **誠實標示**：
  - 錯誤原文只收來源或實測紀錄裡有的；沒把握的整句後面加「（未驗證）」。
  - `errors` 欄裡沒核對過逐字原文的字串，結尾加 `（未驗證）`，例如 `"Filename too long（未驗證）"`；錯誤總表會去掉這個字尾並標「未核對」。
  - 卡片確實需要提到殘留詞清單裡的名稱（例如 NuGet 套件名），在 frontmatter 加 `allow_terms: [名稱]`。
  - `verified`：只有實際跑過才寫 `tested`，並在 `verified_env` 寫環境；依官方文件寫成的用 `official-doc`；其他一律 `untested`。
  - 數字、版本號要有來源代號。

## 截圖（M1）

照 PLAN §5：1280×800 視窗、亮色主題、框線 `#E5484D` 3 px、遮蔽帳號與 `C:\Users\<名字>`、檔名 `<slug>__<序號>-<內容>__<環境>.webp`，放 `docs/assets/shots/<slug>/`。圖片加 `{ .shot }` class。

## 動畫圖解（每張卡一個，兩個視圖）

- 每張卡在第一個 `## ` 標題之前放一個 `<figure class="anim">`：觀念卡放在粗體結論後，狀況卡放在 `# 標題` 後。
- 兩個視圖：`data-label="簡易觀念"`（方框、圖示、箭頭的示意動畫），以及 `data-label="實際操作（介面名）"`（用 SVG 重繪 VS Code、終端機、GitHub 網頁、Grasshopper 等介面，游標移動、點擊）。範本：`docs/git/git-commit.md`。
- 語法見 `docs/javascripts/anim.js` 開頭註解；可用 class 見 `docs/stylesheets/extra.css`「動畫圖解」以下；圖示見 `overrides/partials/anim-sprite.html`。
- 事實只取卡片文字；卡片沒有的介面字用灰色條。gh 區只畫載入那幾行，不畫腳本內容。
- 強調目前這一步用 `data-hl`（觀念視圖是墨色粗框，實際操作視圖是低飽和琥珀框），不要另寫強調色；紅色只給錯誤。文字色只用 extra.css 的 class（都已調到 ≥4.5:1），不要 inline 寫灰字。
- 檢查（不需建站）：`python tools/lint_anim.py`（結構、步數、圖示、座標、圖以外文字不得改動）；目視：`.venv\Scripts\python tools\preview.py` 產生整站預覽 `preview/index.html`，全部動畫排在一頁的是 `preview/anim-gallery.html`。
