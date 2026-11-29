# gh-vibe-handbook

給 vibe coder 新手與 Grasshopper 使用者自學的工具與環境手冊（GitHub Pages 網站）：4 部 10 章的課程，加上各章的狀況解答。規劃見 `PLAN.md`，寫卡規則見 `AGENTS.md`，課程順序見 `curriculum.yml`。

## 目前狀態（第一版，2026-11-29）

- 87 張卡都已寫好初稿，但**除了部分 Git 卡，其他都還沒實測**（頁首會標示）。
- 不放實機截圖：介面畫面由每張卡動畫的「實際操作」視圖重繪呈現。只講 Rhino 8。
- 每張卡都有動畫圖解（簡易觀念／實際操作兩個視圖）。
- 實測紀錄放 `test-logs/`；標「已實測」的 Git 卡都能在那裡或本機 Git 草稿找到原文。

## 資料夾

| 路徑 | 內容 |
|---|---|
| `docs/` | 網站內容：封面 `index.md`、錯誤總表、Git 指令總表、10 區卡片（`docs/<區>/<slug>.md`） |
| `curriculum.yml` | 課程結構：分部、章、課的順序 |
| `overrides/` | 主題覆寫：卡片標籤、相關卡、動畫圖示 |
| `tools/` | `gen.py`（產生與檢查）、`lint_anim.py`（動畫檢查）、`preview.py`（本機預覽） |
| `test-logs/` | 實測紀錄 |
| `CLAUDE.md`、`AGENTS.md` | 給 AI 代理的寫卡規則 |

## 本機預覽

第一次先建環境（repo 根目錄，PowerShell）：

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

改完卡片或 `curriculum.yml` 後：

```powershell
.venv\Scripts\python tools\gen.py
.venv\Scripts\python tools\lint_anim.py
.venv\Scripts\python tools\preview.py
```

雙擊 `preview\index.html` 就能看封面、各章、卡片與左側目錄（不必建站；外框是近似版，正式樣子以建站為準）。`preview\anim-gallery.html` 把全部動畫排在一頁。

`tools\gen.py` 依 `curriculum.yml` 產生封面的課程目錄、各章頁（`docs\<區>\index.md`）、`docs\errors.md` 與 `zensical.toml` 裡的 nav，並檢查 frontmatter、連結、簡體字、已移除主題的殘留詞，以及每張觀念卡都排進課程。

## 部署

`.github/workflows/docs.yml`（由 `zensical new` 產生後加上檢查步驟）。repo 的 Settings → Pages → Source 要設成 GitHub Actions。
