---
slug: py-three
type: concept
title: 三個 Python，與 venv、uv、conda 怎麼選
area: py
rhino: [8, 9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH7, RH1, W6, W8, W15]
priority: P1
related: [py-uv, py-conda, py-no-module, gh-runtime, gh-r-pkg, win-not-found]
---

# 三個 Python，與 venv、uv、conda 怎麼選

**電腦裡通常有三個 Python，各有自己的套件，裝在一邊、另一邊看不到。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="三個 Python 各有自己的套件：numpy 裝進專案 .venv，系統 Python 與 Rhino 內建 Python 都看不到">
<rect class="zone" x="16" y="50" width="210" height="200" rx="6" data-hl="1"/>
<text x="121" y="40" text-anchor="middle">系統 Python</text>
<use xlink:href="#i-py" x="93" y="62" width="56" height="56"/>
<text class="sub mono" x="121" y="140" text-anchor="middle">python.exe</text>
<rect class="box" x="36" y="158" width="170" height="76" rx="6" data-hl="3"/>
<text class="sub" x="46" y="176">套件</text>
<rect class="zone" x="255" y="50" width="210" height="200" rx="6" data-hl="1-2"/>
<text class="local" x="360" y="40" text-anchor="middle">專案 .venv</text>
<use class="local" xlink:href="#i-py" x="332" y="62" width="56" height="56"/>
<text class="sub mono" x="360" y="140" text-anchor="middle">.venv\Scripts\python.exe</text>
<rect class="box local" x="275" y="158" width="170" height="76" rx="6"/>
<text class="sub" x="285" y="176">套件</text>
<g data-s="2">
<use class="ok" xlink:href="#i-box" x="310" y="182" width="40" height="40"/>
<text class="ok" x="358" y="208">numpy</text>
</g>
<rect class="zone" x="494" y="50" width="210" height="200" rx="6" data-hl="1"/>
<text x="599" y="40" text-anchor="middle">Rhino 內建 Python</text>
<use xlink:href="#i-py" x="571" y="62" width="56" height="56"/>
<text class="sub mono" x="599" y="140" text-anchor="middle">%USERPROFILE%\.rhinocode</text>
<rect class="box" x="514" y="158" width="170" height="76" rx="6" data-hl="4"/>
<text class="sub" x="524" y="176">套件</text>
<g data-s="3">
<use class="bad" xlink:href="#i-no" x="71" y="182" width="40" height="40"/>
<text class="sub bad" x="119" y="208">看不到 numpy</text>
</g>
<g data-s="4">
<use class="bad" xlink:href="#i-no" x="549" y="182" width="40" height="40"/>
<text class="sub bad" x="597" y="208">看不到 numpy</text>
<text class="sub" x="599" y="272" text-anchor="middle">Rhino 的套件要另外裝</text>
</g>
</svg>
<ol class="anim-steps">
<li>電腦裡通常有三個 Python，各有自己的套件箱。</li>
<li>在專案 <b>.venv</b> 裝了 numpy：只裝進這一個。</li>
<li>系統 Python 看不到這個 numpy。</li>
<li>Rhino 裡也還是沒有；Rhino 的套件要另外裝。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="終端機操作：where.exe python 查 Python，建立並啟用 .venv，再用 pip 把套件裝進 .venv">
<rect class="t-bg" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect x="0.5" y="0.5" width="719" height="34" rx="6" style="fill:#202020"/>
<text class="t-dim" x="640" y="22">—</text><text class="t-dim" x="666" y="22">☐</text><text class="t-dim" x="692" y="22">✕</text>
<rect class="t-bg" x="8" y="6" width="160" height="29" rx="4"/>
<use xlink:href="#i-terminal" x="18" y="12" width="16" height="16" style="color:#cccccc"/>
<rect x="42" y="16" width="90" height="8" rx="2" style="fill:#767676"/>
<text class="t" x="184" y="25" text-anchor="middle" style="font-size:16px">+</text>
<text class="t" x="16" y="64">&gt;</text><text class="t" x="30" y="64">where.exe python</text>
<rect x="16" y="76" width="300" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="96" width="260" height="9" rx="2" style="fill:#767676"/>
<rect x="10" y="50" width="320" height="60" rx="2" style="fill:none;stroke-width:2" data-hl="1"/>
<text class="t" x="16" y="128">&gt;</text>
<rect class="t-caret" x="30" y="118" width="7" height="13" data-s="=1"/>
<text class="t" x="30" y="128" data-s="2">py -m venv .venv</text>
<rect x="26" y="114" width="122" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="2"/>
<text class="t" x="16" y="152" data-s="2">&gt;</text>
<rect class="t-caret" x="30" y="142" width="7" height="13" data-s="=2"/>
<text class="t" x="30" y="152" data-s="3">.venv\Scripts\activate</text>
<rect x="26" y="138" width="166" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="3"/>
<text class="t" x="16" y="176" data-s="3">&gt;</text>
<rect class="t-caret" x="30" y="166" width="7" height="13" data-s="=3"/>
<g data-s="4">
<text class="t" x="30" y="176">python -m pip install -r requirements.txt</text>
<rect x="26" y="162" width="300" height="20" rx="2" style="fill:none;stroke-width:2" data-hl="4"/>
<rect x="16" y="188" width="340" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="208" width="280" height="9" rx="2" style="fill:#767676"/>
<rect x="16" y="228" width="380" height="9" rx="2" style="fill:#767676"/>
<text class="t" x="16" y="260">&gt;</text>
<rect class="t-caret" x="30" y="250" width="7" height="13"/>
</g>
<g data-at="1:-110,-80 2:-170,-46 3:-130,-22">
<path class="v-cursor" transform="translate(340,180)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>打 <code>where.exe python</code>，看電腦找得到哪些 Python。</li>
<li>打 <code>py -m venv .venv</code>，在專案裡建 .venv。</li>
<li>打 <code>.venv\Scripts\activate</code> 啟用 .venv。</li>
<li>用 <code>python -m pip install</code> 裝套件：只進這個 .venv。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>終端機｜執行 <code>where.exe python</code>｜框各行路徑（遮蔽使用者名稱）</div>

## 說明

在 .venv（專案專用的套件箱）裝了 numpy，Rhino 裡還是沒有；Rhino 的套件要另外裝 [RH7]。專案的套件用下表其中一種工具管。

| 名稱 | 是什麼 | 什麼情況用 |
|---|---|---|
| venv＋pip | Python 內建的做法：`py -m venv .venv` 建箱，啟用後用 `python -m pip install` 裝套件 [W8] | 照舊教學、作業指定用 pip |
| uv | 一個工具管 Python 版本、.venv 與套件清單 | 自己開新專案，見 [用 uv 開新專案](py-uv.md) |
| conda（Miniforge） | 另一套環境管理，能裝非 Python 的函式庫 | pip 裝不起來的套件（例如 GDAL）才考慮（未驗證） |
| requirements.txt | venv＋pip 的套件清單（套件==版本） | 換電腦時 `python -m pip install -r requirements.txt` 重裝 |

venv＋pip：

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

裝 Python 本身用 Python install manager（Python 官方的安裝與切換版本工具）[W6][W15]：

| 項目 | 內容 |
|---|---|
| 從哪裝 | Microsoft Store，或 `winget install 9NQ7512CXL7T` |
| 裝之前 | 先移除舊的 Python launcher，兩者都用 `py` 指令 |
| 系統 | 只支援 Windows 10、Server 2022 以上 |
| 版本 | 預設裝最新版，不一定和 Rhino 9 的 3.13 相同 [RH1]；要用 uv 或 PEP 723 測給 Rhino 9 用的程式碼，就釘 3.13（未驗證） |
| 常用指令 | `py list` 看已裝版本，`py install 3.13` 加裝別版 [W6] |
| 舊安裝程式 | Python 3.16 起不再提供 [W15] |

Python install manager：

```powershell
winget install 9NQ7512CXL7T
py list
py install 3.13
```

## 常見狀況

- [裝了套件還是黃線或 No module named](py-no-module.md)
- [Microsoft Visual C++ 14.0 or greater is required／Failed building wheel](py-build-failed.md)
- [打指令說找不到：git、python、pip、claude、uv](../win/win-not-found.md)
- [GH 的 Python 說 No module named 'numpy'](../gh/gh-r-pkg.md)
- [conda 與 Miniforge：(base)、服務條款錯誤](py-conda.md)

## 來源

- [RH7] Rhino Developer：Language Initialization — <https://developer.rhino3d.com/guides/scripting/advanced-langinit>（官方）
- [RH1] Rhino Developer：What's new in Rhino 9 — <https://developer.rhino3d.com/guides/general/new-in-v9/>（官方）
- [W6] Python Docs：Using Python on Windows — <https://docs.python.org/3/using/windows.html>（官方）
- [W8] Python Packaging User Guide：Install packages in a virtual environment using pip and venv — <https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments>（官方）
- [W15] Python.org：Python install manager 26.2 — <https://www.python.org/downloads/release/pymanager-262/>（官方）
