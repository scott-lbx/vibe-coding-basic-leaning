"""檢查卡片裡的動畫圖解（不需 Zensical）。

用法（repo 根目錄）：
    python tools/lint_anim.py              # 全部卡片
    python tools/lint_anim.py docs/git/git-commit.md docs/git/git-ignore.md
    python tools/lint_anim.py --allow-text  # 不比對卡片文字（見最後一項）
    python tools/lint_anim.py --allow-text docs/git/git-commit.md

檢查：
- 每張卡一個 <figure class="anim">，放在第一個「## 」標題之前，區塊內沒有空行。
- 兩個視圖：data-label 依序為「簡易觀念」「實際操作（…）」；各有一張 svg 與 3–7 步。
- XML 格式正確；data-s／data-at／data-hl 引用的步數不超過步驟數。
- <use> 用 xlink:href，且圖示存在；箭頭 url(#…) 只用共用箭頭；figure 內不定義 id。
- 座標與文字寬度不超出 viewBox。
- 圖以外的卡片文字和 git HEAD 版本完全相同（不准改到審過的文字）；
  帶 --allow-text 時略過這一項。
"""

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SPRITE = ROOT / "overrides" / "partials" / "anim-sprite.html"
FIG = re.compile(r'<figure class="anim">.*?</figure>\n?', re.S)
XL = "{http://www.w3.org/1999/xlink}href"
NUM_ATTR = {
    "x": 0,
    "x1": 0,
    "x2": 0,
    "cx": 0,
    "y": 1,
    "y1": 1,
    "y2": 1,
    "cy": 1,
}


def sprite_ids():
    """圖示與箭頭 id。"""
    text = SPRITE.read_text(encoding="utf-8")
    return set(re.findall(r'id="([\w-]+)"', text))


def head_text(path):
    """git HEAD 版本的卡片文字；新檔回傳 None。"""
    rel = path.relative_to(ROOT).as_posix()
    r = subprocess.run(
        ["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True
    )
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def text_width(el, s):
    """粗估文字寬度：全形 1 個字號，半形 0.58 個字號。"""
    style = el.get("style", "")
    m = re.search(r"font-size:\s*([\d.]+)", style)
    cls = el.get("class", "")
    if m:
        fs = float(m.group(1))
    elif "sub" in cls.split():
        fs = 12
    elif "big" in cls.split():
        fs = 18
    else:
        fs = 12 if VSC else 15
    wide = sum(1 for c in s if ord(c) > 0x2E80)
    return wide * fs + (len(s) - wide) * fs * 0.58


VSC = False


def check_svg(svg, n, where, ids, out):
    """檢查一張 svg。"""
    global VSC
    VSC = "vsc" in (svg.get("class") or "")
    vb = [float(v) for v in (svg.get("viewBox") or "0 0 0 0").split()]
    if vb[2] <= 0:
        out.append(f"{where}: svg 沒有 viewBox")
        return
    W, H = vb[2], vb[3]
    for el in svg.iter():
        tag = el.tag.split("}")[-1]
        if el.get("id"):
            out.append(f"{where}: figure 內不要定義 id（{el.get('id')}）")
        if tag == "use":
            ref = el.get(XL) or ""
            if el.get("href"):
                out.append(f"{where}: <use> 要寫 xlink:href，不要 href")
            elif ref.lstrip("#") not in ids:
                out.append(f"{where}: 圖示不存在 {ref}")
        for k in ("marker-end", "marker-start"):
            v = el.get(k)
            if v:
                mid = re.sub(r"url\(#(.*)\)", r"\1", v)
                if mid not in ids:
                    out.append(f"{where}: 箭頭不存在 {v}")
        for a, axis in NUM_ATTR.items():
            v = el.get(a)
            if v and re.fullmatch(r"-?[\d.]+", v):
                lim = W if axis == 0 else H
                if not (-5 <= float(v) <= lim + 5):
                    out.append(f"{where}: {tag} {a}={v} 超出 viewBox")
        for a in ("data-s", "data-hl"):
            v = el.get(a)
            if v:
                nums = [int(x) for x in re.findall(r"\d+", v)]
                if any(k < 1 or k > n for k in nums):
                    out.append(f'{where}: {a}="{v}" 超過步驟數 {n}')
        v = el.get("data-at")
        if v:
            for tok in v.split():
                m = re.fullmatch(r"(\d+):(-?[\d.]+),(-?[\d.]+)", tok)
                if not m:
                    out.append(f'{where}: data-at 格式錯 "{tok}"')
                elif not 1 <= int(m.group(1)) <= n:
                    out.append(f"{where}: data-at 步數 {m.group(1)} 超過 {n}")
        if tag == "text":
            s = "".join(el.itertext()).strip()
            x = el.get("x")
            if s and x and re.fullmatch(r"-?[\d.]+", x):
                w = text_width(el, s)
                anchor = el.get("text-anchor", "start")
                x = float(x)
                left = x - (
                    w
                    if anchor == "end"
                    else w / 2
                    if anchor == "middle"
                    else 0
                )
                if left < -5 or left + w > W + 5:
                    out.append(f"{where}: 文字可能超出邊界「{s[:20]}」")


def check_figure(fig, where, ids, out):
    """檢查一個 figure 區塊。"""
    if "\n\n" in fig:
        out.append(f"{where}: figure 內有空行（Markdown 會切斷 HTML）")
    try:
        root = ET.fromstring(fig.replace("&nbsp;", " "))
    except ET.ParseError as e:
        out.append(f"{where}: XML 格式錯 {e}")
        return
    views = [v for v in root if "anim-view" in (v.get("class") or "")]
    if len(views) != 2:
        out.append(f"{where}: 要有 2 個 anim-view，現在 {len(views)}")
        return
    labels = [v.get("data-label") or "" for v in views]
    if labels[0] != "簡易觀念" or not labels[1].startswith("實際操作"):
        out.append(
            f"{where}: 視圖名稱要是「簡易觀念」「實際操作（…）」，現在 {labels}"
        )
    for v, lab in zip(views, labels):
        svgs = [e for e in v if e.tag.split("}")[-1] == "svg"]
        ols = [e for e in v if e.tag == "ol"]
        if len(svgs) != 1 or len(ols) != 1:
            out.append(f"{where}［{lab}］: 要剛好一個 svg 與一個 ol")
            continue
        n = len(list(ols[0]))
        if not 3 <= n <= 7:
            out.append(f"{where}［{lab}］: 步驟 {n} 步（要 3–7）")
        check_svg(svgs[0], n, f"{where}［{lab}］", ids, out)
    if 'class="vsc"' not in fig and 'class="vsc ' not in fig:
        out.append(f'{where}: 實際操作的 svg 要有 class="vsc"')


def check_card(p, ids, out, require, allow_text=False):
    """檢查一張卡。allow_text 為真時不比對圖以外的文字。"""
    rel = p.relative_to(DOCS).as_posix()
    text = p.read_text(encoding="utf-8")
    figs = FIG.findall(text)
    if not figs:
        if require:
            out.append(f"{rel}: 沒有動畫圖解")
        return False
    if len(figs) > 1:
        out.append(f"{rel}: 動畫圖解超過一個")
    body = text.split("\n---\n", 1)[-1]
    first_h2 = body.find("\n## ")
    if first_h2 >= 0 and body.find('<figure class="anim">') > first_h2:
        out.append(f"{rel}: 動畫要放在第一個「## 」標題之前")
    check_figure(figs[0], rel, ids, out)
    old = None if allow_text else head_text(p)
    if old is not None and strip(old) != strip(text):
        out.append(f"{rel}: 圖以外的文字和 git HEAD 不同（不准改卡片文字）")
    return True


def strip(text):
    """拿掉動畫區塊與 Mermaid 圖（動畫取代 Mermaid），只留卡片文字比對。"""
    text = FIG.sub("", text)
    text = re.sub(r"```mermaid\n.*?```\n?", "", text, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", text)


def main():
    """逐張檢查並印出問題。"""
    ids = sprite_ids()
    allow_text = "--allow-text" in sys.argv[1:]
    args = [Path(a).resolve() for a in sys.argv[1:] if a != "--allow-text"]
    cards = args or sorted(
        p
        for p in DOCS.rglob("*.md")
        if p.parent != DOCS and p.name != "index.md"
    )
    out, done = [], 0
    for p in cards:
        done += check_card(p, ids, out, bool(args), allow_text)
    print(f"檢查 {len(cards)} 張；有動畫 {done} 張；問題 {len(out)} 個")
    for x in out:
        print("  -", x)
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
