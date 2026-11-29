---
slug: git-ignore
type: concept
title: .gitignore：什麼進 Git、什麼不進
area: git
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [G3, G21, W10, A7, L1]
priority: P1
related: [git-still-tracked, git-secret, git-too-large, proj-layout]
---

# .gitignore：什麼進 Git、什麼不進

**`.gitignore` 是「不要追蹤」的清單：重跑就能產生的、只有你這台電腦用得到的、密鑰，都寫進去。**

<div class="shot-todo"><b>①</b>VS Code Explorer＋Source Control｜已忽略 .venv｜框 .gitignore 內容與變更清單</div>

## 說明

| 進 Git | 不進 Git（寫進 `.gitignore`） |
|---|---|
| 程式碼 `.cs`、`.py`，以及 `.gh` | 環境資料夾 `.venv/`、`__pycache__/` |
| 文件、規則檔 `AGENTS.md` | 建置輸出 `bin/`、`obj/` |
| lock 檔，例如 `uv.lock` [W10] | 產出 `outputs/`、Rhino／GH 備份檔 |
| — | 個人設定 `.claude/settings.local.json` [A7]、密鑰 `.env` |
| — | 大檔 `.3dm`（放雲端硬碟，README 寫連結）[L1] |

```gitignore
# 建置輸出
bin/
obj/

# Python
.venv/
__pycache__/

# Rhino / Grasshopper 備份與暫存
*.3dmbak
*.rhl
*.gh.bak
*.ghx.bak

# AI 工具的個人設定
.claude/settings.local.json

# 產出
outputs/

# 大檔：放雲端硬碟，README 寫連結
*.3dm

# 密鑰
.env
```

在 VS Code 新增 repo 根目錄的 `.gitignore`，一行一條規則，存檔後被擋的檔就不再列在變更清單。別用 PowerShell 的 `echo` 寫入，可能存成 UTF-16 而失效 [L1]。查某檔被哪行擋住：`git check-ignore -v 檔名`。

## 常見狀況

- [寫進 .gitignore 了，檔案還在變更清單](git-still-tracked.md)
- [密鑰進了 commit 或對話：GH013](git-secret.md)
- [push 被擋：檔案太大（.3dm、影片放哪）](git-too-large.md)
- [專案資料夾樣板：README 給人、AGENTS.md 給 AI](../proj/proj-layout.md)

## 來源

- [G3] Git：gitignore — <https://git-scm.com/docs/gitignore>（官方）
- [G21] GitHub：gitignore 範本集 — <https://github.com/github/gitignore>（官方）
- [W10] uv：Working on projects — <https://docs.astral.sh/uv/guides/projects>（官方）
- [A7] Claude Code：Permissions — <https://code.claude.com/docs/en/permissions>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
