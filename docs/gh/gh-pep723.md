---
slug: gh-pep723
type: concept
title: Rhino 9 的 Script Package References（PEP 723）
area: gh
rhino: [9]
errors: []
verified: official-doc
verified_env: ""
verified_date: ""
sources: [RH30]
priority: P1
related: [gh-r-pkg, gh-runtime, gh-link, py-uv]
---

# Rhino 9 的 Script Package References（PEP 723）

**Rhino 9 讀得懂 PEP 723 套件清單，同一個 .py 在 Rhino 外也能用 uv 跑。**

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="一個 .py 開頭的 PEP 723 套件清單，Rhino 9 讀它自動安裝，Rhino 外用 uv run 也讀同一份">
<rect class="zone" x="16" y="40" width="190" height="190" rx="6" data-hl="2"/>
<text x="111" y="30" text-anchor="middle">Rhino 9</text>
<text class="sub" x="111" y="252" text-anchor="middle">只讀 dependencies</text>
<rect class="zone" x="514" y="40" width="190" height="190" rx="6" data-hl="3"/>
<text x="609" y="30" text-anchor="middle">Rhino 外（uv）</text>
<text class="sub" x="609" y="252" text-anchor="middle">同一個檔直接跑</text>
<text x="360" y="30" text-anchor="middle">同一個 .py</text>
<rect class="box" x="240" y="44" width="240" height="190" rx="4"/>
<rect class="zone" x="250" y="56" width="220" height="80" rx="4" data-hl="1"/>
<text class="mono" x="262" y="80" style="font-size:12px"># /// script</text>
<text class="mono" x="262" y="104" style="font-size:12px" data-hl="2-3"># dependencies = ["numpy"]</text>
<text class="mono" x="262" y="128" style="font-size:12px"># ///</text>
<path class="thin" d="M262 160H440M262 182H400M262 204H420"/>
<use xlink:href="#i-gh-comp" x="75" y="62" width="72" height="72"/>
<text class="sub" x="111" y="152" text-anchor="middle">Script 元件</text>
<g data-s="2">
<path class="arrow local flow" d="M240 100 H 160" marker-end="url(#a-arrow-local)"/>
<text class="sub ok" x="111" y="200" text-anchor="middle">自動安裝 numpy</text>
</g>
<use class="local" xlink:href="#i-terminal" x="581" y="66" width="56" height="56"/>
<g data-s="3">
<path class="arrow local flow" d="M480 100 H 570" marker-end="url(#a-arrow-local)"/>
<text class="mono" x="609" y="156" text-anchor="middle" style="font-size:12px">uv run 檔名.py</text>
<text class="sub" x="609" y="200" text-anchor="middle">（未驗證）</text>
</g>
<g data-s="4">
<use class="ok" xlink:href="#i-ok" x="160" y="50" width="34" height="34"/>
<use class="ok" xlink:href="#i-ok" x="658" y="50" width="34" height="34"/>
<text class="sub ok" x="360" y="276" text-anchor="middle">一份清單，兩邊共用</text>
</g>
</svg>
<ol class="anim-steps">
<li>腳本開頭用 <code># ///</code> 包一段套件清單，這是 PEP 723 格式。</li>
<li>Rhino 9 只讀其中的 <code>dependencies</code>，自動安裝 numpy。</li>
<li>在 Rhino 外，用 <code>uv run</code> 跑同一個檔（未驗證）。</li>
<li>同一個 .py，Rhino 裡外共用一份套件清單。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（Grasshopper＋終端機）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="Grasshopper 與終端機操作：在 Script 編輯器寫 PEP 723 區塊，再在終端機用 uv run 跑同一個檔">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="gh-canvas" x="0.5" y="0.5" width="200" height="239"/>
<path class="gh-grid" fill="none" d="M0 80H200M0 160H200M70 1V240M140 1V240"/>
<text class="gh-t" x="12" y="20">Grasshopper</text>
<rect class="v-row" x="44" y="84" width="112" height="72" rx="7" data-hl="1"/>
<rect class="gh-comp" x="50" y="90" width="100" height="60" rx="5"/>
<circle class="gh-port" cx="50" cy="108" r="4"/>
<circle class="gh-port" cx="50" cy="132" r="4"/>
<circle class="gh-port" cx="150" cy="120" r="4"/>
<use xlink:href="#i-py" x="80" y="100" width="40" height="40"/>
<text class="gh-t" x="100" y="172" text-anchor="middle">Python 3 Script</text>
<rect class="v-frame" x="210" y="8" width="502" height="226" rx="4"/>
<rect class="v-bar" x="210" y="8" width="502" height="26"/>
<rect class="v-code" x="222" y="17" width="120" height="9" rx="2"/>
<text class="v-dim" x="696" y="26" text-anchor="middle">✕</text>
<rect class="v-row" x="240" y="47" width="300" height="62" data-hl="2"/>
<rect class="v-row" x="240" y="68" width="300" height="20" data-hl="3"/>
<text class="v-dim" x="236" y="62" text-anchor="end">1</text>
<text class="v-dim" x="236" y="82" text-anchor="end">2</text>
<text class="v-dim" x="236" y="102" text-anchor="end">3</text>
<text class="v-dim" x="236" y="122" text-anchor="end">4</text>
<text class="v-dim" x="236" y="142" text-anchor="end">5</text>
<text class="v-dim" x="236" y="162" text-anchor="end">6</text>
<text class="v-dim" x="236" y="182" text-anchor="end">7</text>
<text class="v-dim" x="236" y="202" text-anchor="end">8</text>
<g data-s="2">
<text x="246" y="62" style="font-family:Consolas,monospace"># /// script</text>
<text x="246" y="82" style="font-family:Consolas,monospace"># dependencies = ["numpy"]</text>
<text x="246" y="102" style="font-family:Consolas,monospace"># ///</text>
</g>
<rect class="v-code" x="246" y="134" width="120" height="9" rx="2"/>
<rect class="v-code2" x="246" y="154" width="90" height="9" rx="2"/>
<rect class="v-code" x="262" y="174" width="220" height="9" rx="2"/>
<rect class="v-code" x="262" y="194" width="160" height="9" rx="2"/>
<rect class="v-bar" x="0.5" y="244" width="719" height="24"/>
<rect class="v-code" x="12" y="252" width="70" height="8" rx="2"/>
<rect class="t-bg" x="0.5" y="268" width="719" height="151.5"/>
<g data-s="4">
<text class="t-prompt" x="14" y="292">&gt;</text>
<text class="t" x="28" y="292">uv add --script 檔名.py numpy</text>
<rect x="28" y="304" width="230" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="5">
<text class="t-prompt" x="14" y="336">&gt;</text>
<text class="t" x="28" y="336">uv run 檔名.py</text>
<rect x="20" y="344" width="320" height="44" rx="3" style="fill:none;stroke:#3a3a3a" data-hl="5"/>
<rect x="28" y="352" width="200" height="8" rx="2" style="fill:#3a3a3a"/>
<rect x="28" y="370" width="260" height="8" rx="2" style="fill:#3a3a3a"/>
</g>
<g data-s="=1"><circle class="v-click" cx="100" cy="120" r="14"/></g>
<g data-s="=2"><circle class="v-click" cx="350" cy="58" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="420" cy="330" r="12"/></g>
<g data-at="1:-320,-210 2:-70,-272 3:-290,-150">
<path class="v-cursor" transform="translate(420,330)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>雙擊 Rhino 9 的 <b>Python 3 Script</b> 元件，打開編輯器。</li>
<li>在最上面寫 PEP 723 區塊，列出 <code>numpy</code>。</li>
<li>回 GH 重算：Rhino 9 讀 <code>dependencies</code> 自動安裝。</li>
<li>終端機打 <code>uv add --script 檔名.py numpy</code>（未驗證）。</li>
<li>再打 <code>uv run 檔名.py</code> 跑同一個檔（未驗證）。</li>
</ol>
</div>
</figure>

<div class="shot-todo"><b>①</b>Rhino 9 Python 3 Script 元件的編輯器｜開頭有 PEP 723 區塊｜框整個區塊</div>

<div class="shot-todo"><b>②</b>VS Code 終端機｜uv run 同一個檔｜框輸出</div>

## 說明

PEP 723（腳本開頭列套件的官方格式）用 `# ///` 包起來。Rhino 9 只讀其中的 `dependencies` 欄並自動安裝，其他欄位不理 [RH30]；官方頁只標 Rhino 9，Rhino 8 能不能用（未驗證）。

```python
# /// script
# dependencies = ["numpy"]
# ///
```

在 Rhino 外用 [uv](../py/py-uv.md) 跑同一個檔（未驗證）：

```powershell
uv add --script 檔名.py numpy
uv run 檔名.py
```

`#r` 另有幾種來源 [RH30]：

| 寫法 | 用途 |
|---|---|
| `#r "pip: --editable 路徑"` | 從自己開發中的資料夾就地安裝 |
| `#r "pip: git+網址"` | 直接從 Git 網址裝 |
| `#r "yak: 名稱, 版本"` | 從 Rhino 的套件庫（yak）裝 |

## 常見狀況

- [GH 的 Python 說 No module named 'numpy'](gh-r-pkg.md)
- [Rhino 8 與 9 的 Script 執行環境不一樣](gh-runtime.md)
- [用 uv 開新專案](../py/py-uv.md)

## 來源

- [RH30] Rhino Developer：Script Package References — <https://developer.rhino3d.com/guides/scripting/advanced-packages>（官方）
