---
slug: win-zh-username
type: problem
title: 使用者名稱是中文，Rhino Python 或 conda 起不來
area: win
rhino: [8, 9]
errors: []
verified: untested
verified_env: ""
verified_date: ""
sources: [RH14]
priority: P2
related: [gh-init-failed, proj-path, py-conda]
---

# 使用者名稱是中文，Rhino Python 或 conda 起不來

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="中文使用者資料夾可能讓 Python 3 或 conda 起不來；改用英文路徑或英文帳號">
<rect class="zone" x="16" y="40" width="330" height="220" rx="6" data-hl="1-2"/>
<text x="181" y="30" text-anchor="middle">中文帳號</text>
<rect class="zone" x="374" y="40" width="330" height="220" rx="6" data-hl="3-4"/>
<text x="539" y="30" text-anchor="middle">英文路徑</text>
<use class="local" xlink:href="#i-user" x="40" y="56" width="48" height="48"/>
<text x="100" y="86">使用者名稱</text>
<use class="local" xlink:href="#i-folder" x="40" y="116" width="48" height="48"/>
<text class="mono local" x="100" y="146">C:\Users\中文名稱</text>
<text class="sub bad" x="262" y="208" data-s="=2">可能起不來</text>
<use class="ok" xlink:href="#i-folder" x="398" y="116" width="48" height="48" data-s="3"/>
<text class="mono ok" x="458" y="146" data-s="3">C:\miniforge3</text>
<use class="ok" xlink:href="#i-user" x="398" y="56" width="48" height="48" data-s="4"/>
<text class="ok" x="458" y="86" data-s="4">英文帳號</text>
<g data-s="2" data-at="2:-358,0 3:-358,0">
<use class="local" xlink:href="#i-py" x="418" y="180" width="44" height="44"/>
<text class="sub" x="440" y="240" text-anchor="middle">Python 3</text>
</g>
<g data-s="2" data-at="2:-358,0">
<use class="local" xlink:href="#i-box" x="558" y="180" width="44" height="44"/>
<text class="sub" x="580" y="240" text-anchor="middle">conda</text>
</g>
</svg>
<ol class="anim-steps">
<li>Windows 使用者名稱，就是 <code>C:\Users\</code> 底下那個資料夾。</li>
<li>名稱是中文時，Python 3 或 conda 可能起不來（未驗證）。</li>
<li>conda 改裝在 <code>C:\miniforge3</code> 這類英文路徑（未驗證）。</li>
<li>都不行：另建英文名稱的 Windows 帳號，在那裡用 Rhino（未驗證）。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Windows 檔案總管）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="檔案總管：C:\Users\ 底下的中文資料夾，以及 C:\ 底下的 miniforge3">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<use class="v-icon" xlink:href="#i-folder" x="10" y="7" width="16" height="16"/>
<rect class="v-code" x="32" y="11" width="90" height="8" rx="2"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<text class="v-dim" x="16" y="62">←</text><text class="v-dim" x="40" y="62">→</text><text class="v-dim" x="64" y="62">↑</text>
<rect class="v-input" x="96" y="44" width="430" height="26" rx="3" data-hl="1"/>
<text x="106" y="62" data-s="1-2">C:\Users\</text>
<text x="106" y="62" data-s="3">C:\</text>
<rect class="v-input" x="540" y="44" width="166" height="26" rx="3"/>
<use class="v-icon" xlink:href="#i-search" x="548" y="49" width="16" height="16"/>
<rect class="v-code" x="570" y="53" width="70" height="8" rx="2"/>
<rect class="v-side" x="0.5" y="80" width="170" height="339"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="96" width="16" height="16"/>
<rect class="v-code" x="36" y="100" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="124" width="16" height="16"/>
<rect class="v-code" x="36" y="128" width="100" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="14" y="152" width="16" height="16"/>
<rect class="v-code" x="36" y="156" width="60" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-laptop" x="14" y="190" width="16" height="16"/>
<rect class="v-code" x="36" y="194" width="70" height="8" rx="2"/>
<rect class="v-code" x="190" y="86" width="60" height="8" rx="2"/>
<rect class="v-code" x="420" y="86" width="80" height="8" rx="2"/>
<g data-s="1-2">
<use class="v-icon" xlink:href="#i-folder" x="190" y="104" width="18" height="18"/>
<rect class="v-code" x="216" y="109" width="70" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="190" y="130" width="18" height="18"/>
<rect class="v-code" x="216" y="135" width="50" height="8" rx="2"/>
<rect class="v-row" x="182" y="152" width="520" height="26" data-hl="2"/>
<use class="v-icon" xlink:href="#i-folder" x="190" y="156" width="18" height="18"/>
<text x="216" y="170">中文名稱</text>
</g>
<g data-s="3">
<rect class="v-row" x="182" y="100" width="520" height="26" data-hl="3"/>
<use class="v-icon" xlink:href="#i-folder" x="190" y="104" width="18" height="18"/>
<text x="216" y="118">miniforge3</text>
<use class="v-icon" xlink:href="#i-folder" x="190" y="130" width="18" height="18"/>
<rect class="v-code" x="216" y="135" width="80" height="8" rx="2"/>
<use class="v-icon" xlink:href="#i-folder" x="190" y="156" width="18" height="18"/>
<text x="216" y="170">Users</text>
<use class="v-icon" xlink:href="#i-folder" x="190" y="182" width="18" height="18"/>
<rect class="v-code" x="216" y="187" width="60" height="8" rx="2"/>
</g>
<g data-s="=1"><circle class="v-click" cx="300" cy="57" r="12"/></g>
<g data-s="=3"><circle class="v-click" cx="260" cy="113" r="12"/></g>
<g data-at="1:40,-56 2:40,52">
<path class="v-cursor" transform="translate(260,113)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在檔案總管的網址列到 <code>C:\Users\</code>。</li>
<li>你的資料夾名稱是中文，可能讓 Python 3 起不來（未驗證）。</li>
<li>Miniforge 改裝在 <code>C:\miniforge3</code>，沒有中文（未驗證）。</li>
</ol>
</div>
</figure>

## 你會看到

<div class="shot-todo"><b>①</b>中文帳號下的 ScriptEditor｜初始化失敗（重現得到才拍）｜框訊息</div>

Windows 的使用者名稱（`C:\Users\` 底下那個資料夾名稱）是中文，Rhino 的 ScriptEditor（腳本編輯器）一開 Python 3 就初始化失敗，或 conda 裝不起來。實際的錯誤原文收在 [Python 3 failed initialization](../gh/gh-init-failed.md)。

## 原因

McNeel 論壇上，McNeel 人員指出使用者名稱含特殊字元、或使用者資料夾被 OneDrive 重新導向，都曾讓 Rhino 的 Python 3 初始化失敗；Miniforge 也有類似回報（未驗證）。中文名稱是不是一定會出事，論壇沒有結論，這張卡的做法也都還沒實測（未驗證）。

## 解法

1. 先照 [Python 3 failed initialization](../gh/gh-init-failed.md) 查一遍，排除其他原因。
2. conda：把 Miniforge 裝在 `C:\miniforge3` 這類英文路徑（未驗證）。
3. 都不行：另建一個英文名稱的 Windows 帳號，在那個帳號下使用 Rhino 與 Python（未驗證）。

使用者資料夾被 OneDrive 重新導向的情況，見 [專案放雲端、中文或太深的路徑](../proj/proj-path.md)。

## 預防

新電腦建立 Windows 帳號時，用英文名稱（未驗證）。

## 來源

- [RH14] McNeel 論壇：Rhino 9 beta 刪掉 .rhinocode 後 Python 3 仍失敗 — <https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716>（單一來源，未下結論）
