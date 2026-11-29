---
slug: py-build-failed
type: problem
title: Microsoft Visual C++ 14.0 or greater is required／Failed building wheel
area: py
rhino: [9]
errors:
  - "error: Microsoft Visual C++ 14.0 or greater is required（未驗證）"
  - "Failed building wheel（未驗證）"
  - "Preparing metadata (pyproject.toml) did not run successfully."
verified: untested
verified_env: ""
verified_date: ""
sources: [RH29]
priority: P1
related: [py-three, py-uv, gh-r-pkg, gh-runtime]
---

# Microsoft Visual C++ 14.0 or greater is required／Failed building wheel

## 你會看到

<div class="shot-todo"><b>①</b>終端機或 ScriptEditor｜pip 安裝套件失敗｜框錯誤行</div>

裝套件時跑了一大段，最後出現其中一行（原文未驗證）：

```text
error: Microsoft Visual C++ 14.0 or greater is required
Failed building wheel
```

Rhino 9 WIP 的 ScriptEditor 回報過另一種寫法 [RH29]：

```text
Preparing metadata (pyproject.toml) did not run successfully.
```

## 原因

你要的套件版本沒有替這個 Python 版本預先編好的安裝檔（wheel），pip 只好從原始碼編譯，電腦卻沒有編譯工具（未驗證）。RH29 的例子是 Rhino 9（Python 3.13）裝另一個套件時，被要求 `numpy<2` 而去編譯 numpy 1.26.4；該討論串沒有結論 [RH29]。

## 解法

1. 往上捲，找出正在編譯的是哪個套件、哪一版，以及是誰要求這個版本。
2. 舊版本是你自己指定的，就拿掉版本限制或改成新版，讓 pip 抓得到現成的安裝檔（未驗證）。
3. 是別的套件要求舊版：VS Code 的專案可改用較舊的 Python 版本；Rhino 的 Python 版本改不了，只能等套件更新或換套件（未驗證）。
4. 還是不行，把整段錯誤原文、Python 版本、Rhino 版本一起貼給 AI 或發問。

## 預防

挑套件版本前，先確認它支援你要用的 Python 版本（Rhino 9 是 3.13，見 [Rhino 8 與 9 的 Script 執行環境](../gh/gh-runtime.md)）。

## 來源

- [RH29] McNeel 論壇：ScriptEditor Rhino WIP 9 — <https://discourse.mcneel.com/t/scripteditor-rhino-wip-9/214039>（單一來源）
