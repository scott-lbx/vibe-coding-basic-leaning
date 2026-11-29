---
slug: git-conflict
type: problem
title: 檔案裡出現 <<<<<<< 和 =======
area: git
rhino: []
errors:
  - "CONFLICT (content): Merge conflict in"
  - "Automatic merge failed; fix conflicts and then commit the result."
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash，本機拋棄式 repo）"
verified_date: 2026-11-28
sources: [V3, L1]
priority: P1
related: [git-conflict-gh, git-rejected, git-branch]
---

# 檔案裡出現 <<<<<<< 和 =======

## 你會看到

<div class="shot-todo"><b>①</b>VS Code 衝突檔｜合併後｜框四個選項（Accept Current Change、Accept Incoming Change、Accept Both Changes、Compare Changes）</div>

<div class="shot-todo"><b>②</b>Merge Editor｜三欄｜標 Incoming、Current、Result</div>

在終端機會看到：

```text
$ git merge b1
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

（範例的檔名與內容在實測後改寫過，訊息格式相同。）

打開檔案長這樣：

```text
# 專案名稱
<<<<<<< HEAD
樓層數：8
=======
樓層數：4
>>>>>>> b1
```

## 原因

兩邊改了同一段文字，Git 不知道要留哪個，就把兩邊都寫進檔案讓你選。`<<<<<<< HEAD` 到 `=======` 是你目前這條 branch 的（Current），`=======` 到 `>>>>>>>` 是要合進來的（Incoming）[L1][V3]。

## 解法

1. 在 Source Control 的 **Merge Changes** 區點開衝突檔，衝突處上方會出現 **Accept Current Change**、**Accept Incoming Change**、**Accept Both Changes** [V3]。
2. 按一個留下要的版本；想兩邊混合就手改並刪光三行記號，也可以按 **Resolve in Merge Editor** 用三欄畫面處理。
3. 存檔，在檔名旁按 `+`（stage，放進這次要存的清單），再按 **Commit**；終端機的話照下面第一段。
4. 不想處理了：終端機打 `git merge --abort`，回到合併前的樣子。

```powershell
git add README.md
git commit -m "merge: 合併 b1，樓層數採 8"
```

```powershell
git merge --abort
```

## 預防

開始工作前先 **Sync Changes**，同一段程式不要在兩條 branch 上同時改。

## 來源

- [V3] VS Code：Resolve merge conflicts — <https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts>（官方）
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿
