---
slug: git-conflict
type: problem
title: "文字檔衝突（<<<<<<< 與 =======）"
area: conflict
rhino: []
errors:
  - "CONFLICT (content): Merge conflict in"
  - "Automatic merge failed; fix conflicts and then commit the result."
errors_when: "merge、pull 時"
verified: tested
verified_env: "Git for Windows 2.46.2（Git Bash）"
verified_date: 2026-11-28
sources: [V3, L1]
priority: P1
related: [git-conflict-gh, git-rejected, git-branch, conflict-merge, conflict-rebase]
---

# 文字檔衝突（<<<<<<< 與 =======）

<figure class="anim">
<div class="anim-view" data-label="簡易觀念">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 300" role="img" aria-label="兩條 branch 改了同一行，Git 把兩邊都寫進檔案；選一個留下、刪掉記號後 commit">
<rect class="box local" x="24" y="50" width="196" height="84" rx="6" data-hl="1"/>
<text class="sub local" x="122" y="74" text-anchor="middle">Current（HEAD）</text>
<text class="big" x="122" y="110" text-anchor="middle">樓層數：8</text>
<rect class="box remote" x="24" y="170" width="196" height="84" rx="6" data-hl="1"/>
<text class="sub remote" x="122" y="194" text-anchor="middle">Incoming（b1）</text>
<text class="big" x="122" y="230" text-anchor="middle">樓層數：4</text>
<text class="sub" x="362" y="42" text-anchor="middle">README.md</text>
<rect class="box" x="262" y="50" width="200" height="204" rx="6" data-hl="2"/>
<text class="sub" x="278" y="80"># 專案名稱</text>
<g data-s="2">
<path class="arrow local" d="M222 92 C 240 92, 244 128, 258 128" marker-end="url(#a-arrow-local)"/>
<path class="arrow remote" d="M222 212 C 240 212, 244 180, 258 180" marker-end="url(#a-arrow-remote)"/>
<text class="mono bad" x="278" y="106">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</text>
<text class="local" x="278" y="132">樓層數：8</text>
<text class="mono bad" x="278" y="158">=======</text>
<text class="remote" x="278" y="184">樓層數：4</text>
<text class="mono bad" x="278" y="210">&gt;&gt;&gt;&gt;&gt;&gt;&gt; b1</text>
</g>
<g data-s="3">
<path class="arrow bad" d="M274 101 H 376"/>
<path class="arrow bad" d="M274 153 H 340"/>
<path class="arrow bad" d="M274 179 H 360"/>
<path class="arrow bad" d="M274 205 H 362"/>
<path class="arrow ok" d="M464 128 C 480 128, 484 92, 498 92" marker-end="url(#a-arrow-ok)"/>
<rect class="box ok" x="500" y="50" width="196" height="84" rx="6" data-hl="3"/>
<text class="sub ok" x="598" y="74" text-anchor="middle">留下 Current</text>
<text class="big" x="598" y="110" text-anchor="middle">樓層數：8</text>
</g>
<g data-s="4">
<path class="arrow ok" d="M598 136 V 180" marker-end="url(#a-arrow-ok)"/>
<circle class="node ok" cx="598" cy="198" r="14"/>
<text class="mono ok" x="598" y="236" text-anchor="middle">merge: 合併 b1</text>
<text class="sub" x="598" y="262" text-anchor="middle">存檔、stage、Commit</text>
</g>
</svg>
<ol class="anim-steps">
<li><code>git merge b1</code> 時兩邊改了同一段：Current 寫 8，Incoming 寫 4。</li>
<li>Git 不知道要留哪個，把兩邊都寫進檔案，用三行記號隔開。</li>
<li>留下要的版本（這裡留 8），三行記號全部刪光。</li>
<li>存檔、stage、<b>Commit</b>：合併完成。</li>
</ol>
</div>
<div class="anim-view" data-label="實際操作（VS Code）">
<svg class="vsc" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 720 420" role="img" aria-label="VS Code 打開衝突檔，按 Accept Current Change 留下樓層數 8，按 + 後 Commit">
<rect class="v-frame" x="0.5" y="0.5" width="719" height="419" rx="6"/>
<rect class="v-bar" x="0.5" y="0.5" width="719" height="30"/>
<text class="v-dim" x="640" y="20">—</text><text class="v-dim" x="666" y="20">☐</text><text class="v-dim" x="692" y="20">✕</text>
<rect class="v-side" x="0.5" y="30" width="46" height="366"/>
<use class="v-icon" xlink:href="#i-file" x="11" y="42" width="24" height="24"/>
<use class="v-icon" xlink:href="#i-search" x="11" y="88" width="24" height="24"/>
<rect x="0.5" y="138" width="2.5" height="38" style="fill:#005fb8"/>
<g class="v-icon-on" fill="none" stroke="currentColor" stroke-width="1.8">
<circle cx="17" cy="148" r="3"/><circle cx="17" cy="166" r="3"/><circle cx="30" cy="152" r="3"/>
<path d="M17 151v12M30 155c0 6-13 4-13 8"/>
</g>
<use class="v-icon" xlink:href="#i-box" x="11" y="196" width="24" height="24"/>
<rect class="v-side" x="46.5" y="30" width="183.5" height="366"/>
<text class="v-head" x="58" y="50">SOURCE CONTROL</text>
<rect class="v-input" x="56" y="62" width="164" height="30" rx="2"/>
<rect class="v-code" x="64" y="73" width="110" height="8" rx="2"/>
<rect class="v-btn" x="56" y="100" width="164" height="28" rx="2" data-hl="5"/>
<text class="v-btn-t" x="138" y="118" text-anchor="middle">✓ Commit</text>
<g data-s="1-4">
<text class="v-dim" x="56" y="152">⌄</text>
<text x="70" y="152" style="font-weight:700;font-size:11px">Merge Changes</text>
</g>
<g data-s="5">
<text class="v-dim" x="56" y="152">⌄</text>
<rect class="v-code" x="70" y="145" width="90" height="8" rx="2"/>
</g>
<text class="v-dim" x="218" y="152" text-anchor="end">1</text>
<rect class="v-row" x="50" y="160" width="176" height="22" data-hl="1"/>
<use class="v-icon" xlink:href="#i-file" x="64" y="162" width="17" height="17"/>
<text x="86" y="175">README.md</text>
<text x="204" y="176" text-anchor="middle" style="font-size:15px;fill:#1f1f1f" data-s="=4">+</text>
<rect class="v-bar" x="230" y="30" width="489.5" height="30"/>
<rect x="230" y="30" width="130" height="30" style="fill:#ffffff"/>
<use class="v-icon" xlink:href="#i-file" x="238" y="37" width="16" height="16"/>
<text x="260" y="50">README.md</text>
<text class="v-dim" x="252" y="90" text-anchor="end">1</text><text x="266" y="90"># 專案名稱</text>
<g data-s="1-2">
<text class="v-dim" x="266" y="111" style="font-size:11px" data-hl="2">Accept Current Change | Accept Incoming Change | Accept Both Changes</text>
<rect x="231" y="117" width="488" height="20" style="fill:#cfe5d5"/>
<rect x="231" y="137" width="488" height="20" style="fill:#eaf4ed"/>
<rect x="231" y="177" width="488" height="20" style="fill:#e6eef7"/>
<rect x="231" y="197" width="488" height="20" style="fill:#d3e0ef"/>
<text class="v-dim" x="252" y="131" text-anchor="end">2</text><text x="266" y="131">&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</text>
<text class="v-dim" x="252" y="151" text-anchor="end">3</text><text x="266" y="151">樓層數：8</text>
<text class="v-dim" x="252" y="171" text-anchor="end">4</text><text x="266" y="171">=======</text>
<text class="v-dim" x="252" y="191" text-anchor="end">5</text><text x="266" y="191">樓層數：4</text>
<text class="v-dim" x="252" y="211" text-anchor="end">6</text><text x="266" y="211">&gt;&gt;&gt;&gt;&gt;&gt;&gt; b1</text>
<rect class="v-input" x="548" y="360" width="160" height="26" rx="3"/>
<text x="628" y="377" text-anchor="middle" style="font-size:11px">Resolve in Merge Editor</text>
</g>
<g data-s="3">
<rect class="v-row" x="231" y="117" width="488" height="20" data-hl="3"/>
<text class="v-dim" x="252" y="131" text-anchor="end">2</text><text x="266" y="131">樓層數：8</text>
</g>
<rect class="v-status" x="0.5" y="396" width="719" height="23.5"/>
<g data-s="=1"><circle class="v-click" cx="110" cy="171" r="14"/></g>
<g data-s="=3"><circle class="v-click" cx="330" cy="107" r="12"/></g>
<g data-s="=4"><circle class="v-click" cx="204" cy="171" r="12"/></g>
<g data-s="=5"><circle class="v-click" cx="138" cy="114" r="14"/></g>
<g data-at="1:-28,57 2:282,-2 3:192,-7 4:66,57">
<path class="v-cursor" transform="translate(138,114)" d="M0 0V19l5-4.5 3.8 8.4 3-1.3-3.8-8.3h6.6z"/>
</g>
</svg>
<ol class="anim-steps">
<li>在 Source Control 的 <b>Merge Changes</b> 區點開衝突檔 README.md。</li>
<li>衝突處上方出現 <b>Accept Current Change</b> 等三個選項。</li>
<li>按 <b>Accept Current Change</b>：留下「樓層數：8」，三行記號消失。</li>
<li>存檔，在檔名旁按 <code>+</code>（stage，放進這次要存的清單）。</li>
<li>按 <b>Commit</b>，合併完成。</li>
</ol>
</div>
</figure>

## 你會看到

這張講 `git merge` 與 `git pull`（**Sync Changes** 也會 pull）的衝突；正在 rebase 看[rebase 衝突的處理](conflict-rebase.md)，`git stash pop` 之後出現的看[stash 的衝突](conflict-stash.md)，cherry-pick 的放棄與繼續指令看[挑選單一 commit](../branch/git-cherry-pick.md)。

不確定是哪一種就打 `git status`：有 `You are currently rebasing` 這行的是 rebase。

merge 時在終端機會看到：

```text
$ git merge b1
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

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

兩邊改了同一段文字，Git 不知道要留哪個，就把兩邊都寫進檔案讓你選。`<<<<<<< HEAD` 到 `=======` 是你目前這條 branch 的（Current），`=======` 到 `>>>>>>>` 是要合進來的（Incoming）[L1][V3]；這個對應只適用 merge、pull，rebase 時相反，見[rebase 衝突的處理](conflict-rebase.md)。

## 解法

1. 在 Source Control 的 **Merge Changes** 區點開衝突檔，衝突處上方會出現 **Accept Current Change**、**Accept Incoming Change**、**Accept Both Changes** [V3]。
2. 按一個留下要的版本；想兩邊混合就手改並刪光三行記號，也可以按 **Resolve in Merge Editor** 用三欄畫面處理。
3. 存檔，在檔名旁按 `+`（stage，放進這次要存的清單），再按 **Commit**；終端機的話照下面第一段。
4. 不想處理了：終端機打 `git merge --abort`（只適用 merge、pull），回到合併前的樣子。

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
- [L1] Git 章草稿實測紀錄（Git 2.46.2，Git Bash）— 本機草稿（範例的檔名與內容在實測後改寫過，訊息格式相同）
