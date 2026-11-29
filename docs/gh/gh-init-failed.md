---
slug: gh-init-failed
type: problem
title: Python 3 failed initialization／environment is corrupted
area: gh
rhino: [8, 9]
errors:
  - "is not yet ready or failed initialization（未驗證）"
  - "Environment \"default\" is corrupted"
  - "Error Initializing Python 3"
  - "Value cannot be null. (Parameter 'source')"
verified: untested
verified_env: ""
verified_date: ""
sources: [RH5, RH14, RH15, RH16]
priority: P1
related: [gh-runtime, win-zh-username, proj-path, py-conda]
---

# Python 3 failed initialization／environment is corrupted

## 你會看到

<div class="shot-todo"><b>①</b>ScriptEditor｜Python 3 初始化失敗｜框訊息</div>

<div class="shot-todo"><b>②</b>ScriptEditor 的 Tools > Advanced 選單｜展開｜框 Reset Python 3 (CPython) Runtime</div>

開 ScriptEditor 或 Python 3 Script 元件時，出現下面其中一種（第一行前面還有版本號；原文待實測補，未驗證）：

```text
Language Python 3.9.10 ... is not yet ready or failed initialization
Environment "default" is corrupted
Error Initializing Python 3
Value cannot be null. (Parameter 'source')
```

## 原因

第一次用 Python 3 時，Rhino 要上網用 pip 架好執行環境，防火牆或公司、學校網路的 SSL 檢查會擋下來 [RH15]。使用者資料夾名稱有特殊字元或被 OneDrive 重新導向 [RH14]，或 Anaconda 留下的 `PYTHONPATH`、`pip.ini` [RH16]，也會讓它起不來。

## 解法

1. 在 Rhino 指令列打 `_RhinoCodeLogs` 與 `_SystemInfo`，把出現 Error 的那幾行複製下來，問人或問 AI 時一起貼上。
2. 在 ScriptEditor 點 **Tools** > **Advanced** > **Reset Python 3 (CPython) Runtime**，再重開 ScriptEditor [RH5]。
3. 還是不行：完全關閉所有 Rhino 視窗，在檔案總管把 `%USERPROFILE%\.rhinocode` 資料夾刪掉，再開 ScriptEditor 讓它重建 [RH14]。
4. 仍失敗：到 Windows 的「環境變數」看有沒有 `PYTHONPATH`，以及 `C:\ProgramData\pip\pip.ini` 是否存在，這兩個多半是 Anaconda 留下的 [RH16]。

```text
_RhinoCodeLogs
_SystemInfo
```

刪掉 `.rhinocode` 會一併清掉 Rhino 裡裝過的套件，之後重算時會重新下載。

## 預防

Windows 帳號用英文名稱、使用者資料夾不要被 OneDrive 重新導向（見 [使用者名稱是中文](../win/win-zh-username.md)、[專案路徑](../proj/proj-path.md)）。

## 來源

- [RH5] Rhino Developer：Python Virtual Environments — <https://developer.rhino3d.com/guides/scripting/advanced-pyvenvs>（官方）
- [RH14] McNeel 論壇：Python3 / C# failing in Rhino 9 Beta even after deleting .rhinocode — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源，未下結論）
- [RH15] McNeel 論壇：Script Editor Python 3.9.10 initialization fails — <https://discourse.mcneel.com/t/script-editor-python-3-9-10-initialization-fails/203491>（單一來源）
- [RH16] McNeel 論壇：Rhino fails to install Python runtime — <https://discourse.mcneel.com/t/rhino-fails-to-install-python-runtime/191900>（單一來源）
