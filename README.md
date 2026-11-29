# gh-vibe-handbook

給 vibe coder 新手與 Grasshopper 使用者的工具與環境速查手冊（GitHub Pages 網站）。規劃見 `PLAN.md`，寫卡規則見 `AGENTS.md`。

## 目前狀態（第一版，2026-11-29）

- 66 張卡都已寫好初稿，但**除了部分 Git 卡，其他都還沒實測**（頁首會標示）。
- 截圖還沒拍，頁面上的紅色虛線框「截圖待補」是預定要拍的畫面（PLAN §3、§5）。
- 尚未 `git init`、尚未部署。
- 實測紀錄放 `test-logs/`；標「已實測」的 Git 卡都能在那裡或本機 Git 草稿找到原文。

## 本機預覽

第一次先建環境（repo 根目錄，PowerShell）：

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

改完卡片後：

```powershell
.venv\Scripts\python tools\gen.py
.venv\Scripts\zensical serve
```

瀏覽器開終端機印出的網址（通常是 <http://localhost:8000/gh-vibe-handbook/>）。

不想開伺服器時，建離線版，直接雙擊 `site_offline\index.html`：

```powershell
.venv\Scripts\python tools\build_offline.py
```

（Mermaid 圖要連網才會畫出來。）

`tools\gen.py` 會產生 `docs\errors.md`、各區 `index.md` 與 `zensical.toml` 裡的 nav，並檢查 frontmatter、連結、簡體字與已移除主題的殘留詞。

## 部署

`.github/workflows/docs.yml`（由 `zensical new` 產生後加上檢查步驟）。repo 的 Settings → Pages → Source 要設成 GitHub Actions。
