---
slug: pages-actions-failed
type: problem
title: 部署失敗：Get Pages site failed 等
area: pages
rhino: []
errors:
  - "Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions"
  - 'Branch "x" is not allowed to deploy to github-pages due to environment protection rules.（未驗證）'
  - "Resource not accessible by integration（未驗證）"
verified: untested
verified_env: ""
verified_date: ""
sources: [G29, G16, S5]
priority: P1
related: [pages-what, pages-404, pages-stale]
---

# 部署失敗：Get Pages site failed 等

## 你會看到

<div class="shot-todo"><b>①</b>repo 的 Actions 分頁｜最近一次 run 是紅叉｜框失敗的那次 run</div>

<div class="shot-todo"><b>②</b>run 記錄頁｜展開失敗的步驟｜框錯誤那一行</div>

點進紅叉的 run（部署跑一次的紀錄）、展開失敗的步驟，會看到其中一則：

```text
Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions
```

也可能是下面兩則（確切字樣未驗證）：

```text
Branch "x" is not allowed to deploy to github-pages due to environment protection rules.
Resource not accessible by integration
```

## 原因

workflow（自動建置、部署網站的設定檔）要發布時，repo 的 Pages 設定或權限不讓它發布。例如 **Settings** > **Pages** 的 **Source** 沒設成 **GitHub Actions** [G29][S5]。

| 訊息關鍵字 | 原因 |
|---|---|
| `Get Pages site failed` | Pages 沒開，或 Source 不是 **GitHub Actions** [G29] |
| `not allowed to deploy to github-pages` | 從 main 以外的分支部署，被 `github-pages` 部署環境擋下（未驗證） |
| `Resource not accessible by integration` | workflow 少了發布用的權限（未驗證） |

## 解法

1. 在 **Actions** 分頁點紅叉的 run，展開失敗的步驟，對照上表找出是哪一則。
2. `Get Pages site failed`：到 **Settings** > **Pages**，把 **Source** 改成 **GitHub Actions**，再 push 一次讓 workflow 重跑 [G16]。
3. `not allowed to deploy`：把改動合併到 main，從 main push 部署（未驗證）。
4. `Resource not accessible by integration`：打開 `.github/workflows/` 裡的 workflow 檔，確認 `permissions` 底下有這兩行（未驗證）。

```yaml
permissions:
  pages: write
  id-token: write
```

## 預防

workflow 用建站工具產生的版本（例如 `zensical new`），不要照舊教學自己抄 [S5]。

## 來源

- [G29] actions/configure-pages issue #83 — <https://github.com/actions/configure-pages/issues/83>（單一來源）
- [G16] GitHub Docs：Configuring a publishing source for your GitHub Pages site — <https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site>（官方）
- [S5] Zensical：Publish your site — <https://zensical.org/docs/publish-your-site>（官方）
