---
slug: proj-layout
type: concept
title: 專案資料夾樣板：README 給人、AGENTS.md 給 AI
area: proj
rhino: []
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [L3, L1, A3]
priority: P1
related: [proj-path, ai-rules, git-ignore, git-still-tracked]
---

# 專案資料夾樣板：README 給人、AGENTS.md 給 AI

**根目錄放 README.md 給人看、AGENTS.md 給 AI 看，其餘照用途分資料夾。**

<div class="shot-todo"><b>①</b>VS Code 的 Explorer｜樣板資料夾樹全部展開｜每個資料夾旁註一句用途</div>

## 說明

```text
my-project/
├─ README.md      # 給人看：這個專案是什麼、怎麼用
├─ AGENTS.md      # 給 AI 看：專案規則，AI 開工先讀
├─ .gitignore     # 哪些檔不進 Git
├─ docs/          # 想法、筆記、開發日誌
├─ src/           # 程式碼
├─ gh/            # Grasshopper 檔（.gh）
└─ outputs/       # 圖片、影片、渲染成果；寫進 .gitignore，不上傳
```

資料夾名稱要直白，人和 AI 看名字就知道裡面是什麼；原始資料和產出分開，大檔不進 Git [L3]。空資料夾不會上 GitHub，要保留就放一個說明檔，例如 `src/README.md` [L1]。

## 常見狀況

- [規則檔：AGENTS.md 寫什麼](../ai/ai-rules.md)
- [.gitignore：什麼進 Git、什麼不進](../git/git-ignore.md)
- [寫進 .gitignore 了，檔案還在變更清單](../git/git-still-tracked.md)
- [專案放雲端、中文或太深的路徑就出怪事](proj-path.md)

## 來源

- [L3] 1110 AI 工具與專案開工教學大綱（2-2 資料夾結構）— 本機草稿（課程）
- [L1] Git 章草稿（Git 2.46.2、Git Bash 實測；空資料夾不出現在 `git status`）— 本機草稿
- [A3] Claude Code Docs：Memory — <https://code.claude.com/docs/en/memory>（官方）
