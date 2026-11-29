---
slug: ai-usage
type: problem
title: 用量到上限
area: ai
rhino: []
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [A10, A12]
priority: P2
related: [ai-resume, ai-rules-ignored]
---

# 用量到上限

## 你會看到

<div class="shot-todo"><b>①</b>/usage 畫面｜輸入 <code>/usage</code> 後｜框用量條</div>

Claude Code 停下來，告訴你已經到用量上限，要等一段時間才能繼續。

## 原因

Claude 的付費方案有用量上限，到了就要等重置或加購額度；各方案上限不同 [A10][A12]。對話越長、讀的檔越多，用量消耗越快（未驗證）。

## 解法

1. 輸入 `/usage`，看方案上限已經用了多少 [A10]。
2. 不急就等重置後再繼續；急的話輸入 `/usage-credits`，會在瀏覽器打開加購額度的設定頁 [A10]。
3. 方案與上限以 [Claude 官方價格頁](https://claude.com/pricing) 為準 [A12]。
4. 換不相干的工作時先輸入 `/clear` 開新對話，不帶著舊對話跑 [A10]。

```text
/usage
/clear
```

## 預防

大工作開始前先 `/usage` 看一下還剩多少。

## 來源

- [A10] Claude Code Docs：Commands — <https://code.claude.com/docs/en/commands>（官方）
- [A12] Claude：Pricing — <https://claude.com/pricing>（官方）
