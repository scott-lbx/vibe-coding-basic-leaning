# GH × Vibe Coding 自學手冊

給零程式基礎的設計、建築學生的自學手冊。教你把寫程式之前要會的工具弄好：終端機、VS Code、Git 與 GitHub、Python 環境、Grasshopper 的 Script 元件，以及 AI 工具。不教程式語法，也不教演算法。

**線上閱讀：<https://scott-lbx.github.io/vibe-coding-basic-leaning/>**

## 適合誰

- 用 AI 寫東西的新手，第一次打開終端機。
- 熟 Grasshopper，但沒用過 Script 元件的人。

兩種讀者都當作沒有程式基礎。環境是 Windows、Rhino 8 與 Grasshopper 1。

## 怎麼讀

| 你的情況 | 從哪裡開始 |
|---|---|
| 想從頭學 | 封面的課程目錄，由第 1 章依序讀 |
| 只想把作業放上 GitHub | 封面「學習起點」的第二條路線，6 步 |
| 熟 GH，想用 Script 元件接 VS Code | 封面「學習起點」的第三條路線 |
| 手上有錯誤訊息 | 錯誤訊息總表，用瀏覽器的頁內搜尋找原文的一段字 |
| 忘了某個 Git 指令 | Git 指令總表，每個指令連到教它的那一課 |

每一課是一張卡，上方有動畫圖解，可以切換兩個視圖：

- **簡易觀念**：用方框與箭頭說明這件事在做什麼。
- **實際操作**：重畫 VS Code、終端機、GitHub 網頁或 Grasshopper 的畫面，示範點哪裡。

各章最後的「常見狀況」收錄卡關時的解法，一張卡解一個畫面或一則錯誤。

## 內容

| 部 | 章 |
|---|---|
| 第一部　基本工具 | 1 終端機與 VS Code、2 專案資料夾、3 Python 環境 |
| 第二部　版本管理與發布 | 4 Git 基礎、5 GitHub 同步、6 分支與協作、7 網站發布 |
| 第三部　GH Script 元件與 AI 協作 | 8 GH Script 元件、9 AI 工具 |
| 第四部　進階 | 10 Git 衝突處理 |

共 87 張卡，另有錯誤訊息總表與 Git 指令總表。

## 卡片上的標籤

每張卡的標題下方會標明內容驗證到什麼程度，照著做之前先看一眼。

| 標籤 | 意思 |
|---|---|
| 已實測 | 在標示的環境實際跑過 |
| 依官方文件，未實測 | 依官方文件寫成，還沒在本手冊的環境跑過 |
| 未實測 | 依論壇或推論寫成，可能有誤 |

內文裡句子後面的「（未驗證）」，表示那一句還沒有核對過。目前只有 Git 相關的卡大多實測過，其他章節多數還沒有，按鈕名稱與選單位置請以你畫面上看到的為準。

## 回報問題

發現步驟做不出來、錯誤訊息對不上，或哪裡讀不懂，請到 [Issues](https://github.com/scott-lbx/vibe-coding-basic-leaning/issues) 回報，並附上你看到的畫面或錯誤原文。

## 給維護者

寫卡規則在 [AGENTS.md](AGENTS.md)，規劃在 [PLAN.md](PLAN.md)，課程順序在 [curriculum.yml](curriculum.yml)。

| 路徑 | 內容 |
|---|---|
| `docs/` | 網站內容：封面、兩張總表、10 區卡片（`docs/<區>/<slug>.md`） |
| `theme/` | 網站外框：版面樣式（`base.css`）、小功能（`site.js`）、動畫圖示（`anim-sprite.html`） |
| `tools/` | `gen.py`（產生與檢查）、`lint_anim.py`（動畫檢查）、`build.py`（建站） |
| `test-logs/` | 實測紀錄 |

第一次先建環境（repo 根目錄，PowerShell）：

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

改完卡片或 `curriculum.yml` 後：

```powershell
.venv\Scripts\python tools\gen.py
.venv\Scripts\python tools\lint_anim.py
.venv\Scripts\python tools\build.py
```

- `gen.py` 產生封面的課程目錄、各章頁與錯誤訊息總表，並檢查卡片。
- `build.py` 把 `docs/` 轉成網站 `site\`（左側目錄、上一課／下一課），最後檢查全站連結；雙擊 `site\index.html` 就能看，和線上網站相同。
- 部署用 `.github/workflows/docs.yml`；repo 的 Settings → Pages → Source 要設成 GitHub Actions。
