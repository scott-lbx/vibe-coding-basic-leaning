r"""不經 Zensical，在本機產生整站預覽（封面、各章、卡片＋左側目錄）。

用法（repo 根目錄，要用專案的 .venv，因為用到 Markdown 套件）：
    .venv\Scripts\python tools\preview.py

輸出到 preview/（已列在 .gitignore）：
    preview/index.html              封面（課程目錄）
    preview/errors.html             錯誤訊息總表
    preview/<區>/index.html         各章頁
    preview/<區>/<slug>.html        卡片
    preview/anim-gallery.html       全部動畫排在一頁

Markdown 用和 Zensical 同一套 Python-Markdown 擴充轉換；外框（左側目錄、
版面）是近似 Zensical 主題的簡化版，正式樣子以建站結果為準。直接用瀏覽器開檔即可。
"""

import html
import re
import sys
from pathlib import Path

import markdown
from pymdownx.slugs import slugify

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen  # noqa: E402

ROOT, DOCS = gen.ROOT, gen.DOCS
OUT = ROOT / "preview"
FIG = re.compile(r'<figure class="anim">.*?</figure>', re.S)
EXTS = [
    "abbr", "admonition", "attr_list",
    "def_list", "md_in_html", "tables",
    "toc", "pymdownx.details", "pymdownx.highlight",
    "pymdownx.inlinehilite", "pymdownx.keys", "pymdownx.mark",
    "pymdownx.superfences", "pymdownx.tabbed",
]
EXT_CFG = {
    "toc": {"permalink": "¶", "slugify": slugify(case="lower")},
    "pymdownx.tabbed": {"alternate_style": True},
}

CHROME_CSS = """
:root { --md-default-fg-color: rgba(0,0,0,.87); --md-default-fg-color--light: rgba(0,0,0,.56);
  --md-default-fg-color--lighter: rgba(0,0,0,.32); --md-default-fg-color--lightest: rgba(0,0,0,.07);
  --md-default-bg-color: #fff; --md-code-bg-color: #f5f5f5;
  --md-text-font-family: "Inter", "Microsoft JhengHei", sans-serif;
  --md-code-font-family: Consolas, "Cascadia Mono", monospace; }
body[data-md-color-scheme="slate"] { --md-default-fg-color: rgba(226,228,233,.82);
  --md-default-fg-color--light: rgba(226,228,233,.56); --md-default-fg-color--lighter: rgba(226,228,233,.32);
  --md-default-fg-color--lightest: rgba(226,228,233,.12); --md-default-bg-color: #1e2029; --md-code-bg-color: #262a34; }
* { box-sizing: border-box; }
html { font-size: 125%; }
body { margin: 0; font-family: var(--md-text-font-family); color: var(--md-default-fg-color);
  background: var(--md-default-bg-color); }
a { color: var(--md-typeset-a-color); text-decoration: none; }
main a:hover { text-decoration: underline; }
.top { position: sticky; top: 0; z-index: 3; display: flex; align-items: center; gap: .8rem; height: 2.4rem;
  padding: 0 1rem; background: var(--md-default-bg-color); border-bottom: 1px solid var(--md-default-fg-color--lightest);
  font-size: .8rem; font-weight: 700; }
.top a { color: inherit; text-decoration: none; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.top button, .top label, .top .pv { white-space: nowrap; }
.top .sp { flex: 1; }
.top button, .top label { font: inherit; font-weight: 400; font-size: .7rem; cursor: pointer; background: none;
  border: 1px solid var(--md-default-fg-color--lighter); border-radius: .2rem; padding: .2rem .5rem; color: inherit; }
.wrap { display: flex; max-width: 76rem; margin: 0 auto; }
.side { width: 13rem; flex: none; position: sticky; top: 2.4rem; height: calc(100vh - 2.4rem); overflow-y: auto;
  padding: 1rem .6rem 2rem 1rem; font-size: .68rem; border-right: 1px solid var(--md-default-fg-color--lightest); }
.side a { display: block; padding: .18rem .3rem; border-radius: .15rem; color: var(--md-default-fg-color--light);
  text-decoration: none; line-height: 1.4; }
.side a:hover { color: var(--md-accent-fg-color); }
.side a.on { color: var(--md-accent-fg-color); background: var(--md-accent-fg-color--transparent); font-weight: 600; }
.side .side-part { margin: 1rem 0 .3rem; font-weight: 700; color: var(--md-default-fg-color); font-size: .7rem; }
.side details { margin: 0; }
.side summary { cursor: pointer; padding: .18rem .3rem; color: var(--md-default-fg-color); line-height: 1.4; }
.side details details summary { color: var(--md-default-fg-color--light); }
.side details > div { padding-left: .7rem; }
.side .no { font-variant-numeric: tabular-nums; margin-right: .25rem; }
main { flex: 1; min-width: 0; overflow-wrap: anywhere; padding: 1.2rem 1.6rem 4rem; max-width: 42rem; font-size: .8rem; line-height: 1.6; }
.crumb { font-size: .64rem; color: var(--md-default-fg-color--light); }
.crumb a { color: inherit; }
.md-typeset h1 { font-size: 1.5rem; font-weight: 700; margin: .4rem 0 1rem; line-height: 1.3; }
.md-typeset h2 { font-size: 1.1rem; margin: 2rem 0 .8rem; }
.md-typeset h3 { font-size: .95rem; margin: 1.6rem 0 .6rem; }
.md-typeset code { font-family: var(--md-code-font-family); font-size: .85em; background: var(--md-code-bg-color);
  padding: .05em .3em; border-radius: .15rem; }
.md-typeset pre { background: var(--md-code-bg-color); padding: .7rem .9rem; overflow-x: auto; border-radius: .15rem; }
.md-typeset pre code { background: none; padding: 0; }
.md-typeset table:not([class]) { border-collapse: collapse; display: block; overflow-x: auto; }
.md-typeset th, .md-typeset td { border-bottom: 1px solid var(--md-default-fg-color--lightest); padding: .4rem .7rem;
  text-align: left; vertical-align: top; }
.headerlink { margin-left: .3rem; opacity: 0; text-decoration: none; color: var(--md-default-fg-color--lighter); }
h1:hover .headerlink, h2:hover .headerlink, h3:hover .headerlink { opacity: 1; }
.admonition, details.note { border: 1px solid var(--md-default-fg-color--lightest); border-radius: .2rem;
  padding: .2rem .9rem; margin: 1rem 0; font-size: .74rem; }
.admonition-title, details.note summary { font-weight: 700; margin: .5rem 0; cursor: pointer; }
.keys kbd { font-family: var(--md-code-font-family); font-size: .8em; border: 1px solid var(--md-default-fg-color--lighter);
  border-radius: .15rem; padding: 0 .3em; }
.tabbed-set { display: flex; flex-wrap: wrap; margin: 1rem 0; border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: .2rem; }
.tabbed-set > input { position: absolute; opacity: 0; }
.tabbed-labels { display: flex; width: 100%; border-bottom: 1px solid var(--md-default-fg-color--lightest); }
.tabbed-labels > label { padding: .4rem .9rem; cursor: pointer; font-size: .72rem; color: var(--md-default-fg-color--light); }
.tabbed-content { width: 100%; }
.tabbed-block { display: none; padding: 0 .9rem; }
.tabbed-set > input:nth-child(1):checked ~ .tabbed-content > .tabbed-block:nth-child(1),
.tabbed-set > input:nth-child(2):checked ~ .tabbed-content > .tabbed-block:nth-child(2),
.tabbed-set > input:nth-child(3):checked ~ .tabbed-content > .tabbed-block:nth-child(3) { display: block; }
.tabbed-set > input:nth-child(1):checked ~ .tabbed-labels > label:nth-child(1),
.tabbed-set > input:nth-child(2):checked ~ .tabbed-labels > label:nth-child(2),
.tabbed-set > input:nth-child(3):checked ~ .tabbed-labels > label:nth-child(3) {
  color: var(--md-default-fg-color); font-weight: 700; box-shadow: inset 0 -2px var(--md-accent-fg-color); }
.pager { display: flex; justify-content: space-between; gap: 1rem; margin-top: 3rem; padding-top: 1rem;
  border-top: 1px solid var(--md-default-fg-color--lightest); font-size: .72rem; }
.pager a { text-decoration: none; } .pager small { display: block; color: var(--md-default-fg-color--light); }
#nav-toggle { display: none; }
@media (max-width: 44.9375em) {
  #nav-toggle { display: inline-block; }
  .side { display: none; position: fixed; z-index: 4; top: 2.4rem; left: 0; background: var(--md-default-bg-color);
    width: 16rem; height: calc(100vh - 2.4rem); }
  body.nav-open .side { display: block; }
  main { padding: 1rem; }
  .top .pv { display: none; }
}
"""

PAGE = """<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} - {site}</title>
<link rel="stylesheet" href="{up}../docs/stylesheets/extra.css">
<style>{css}</style>
</head><body data-md-color-scheme="default" data-md-color-accent="indigo">
{sprite}
<header class="top">
<button id="nav-toggle" type="button" aria-label="打開目錄">☰ 目錄</button>
<a href="{up}index.html">{site}</a><span class="sp"></span>
<label><input type="checkbox" id="dark"> 深色</label>
<span class="pv" style="font-weight:400;font-size:.6rem;opacity:.6">本機預覽</span>
</header>
<div class="wrap">
<nav class="side" aria-label="目錄">{side}</nav>
<main class="md-typeset">{crumb}{body}{pager}</main>
</div>
<script>
(function () {{
  var d = document.getElementById("dark"), b = document.body;
  function set(on) {{ b.setAttribute("data-md-color-scheme", on ? "slate" : "default"); d.checked = on; }}
  try {{ set(localStorage.getItem("pv-dark") === "1"); }} catch (e) {{}}
  d.addEventListener("change", function () {{ set(d.checked); try {{ localStorage.setItem("pv-dark", d.checked ? "1" : "0"); }} catch (e) {{}} }});
  document.getElementById("nav-toggle").addEventListener("click", function () {{ b.classList.toggle("nav-open"); }});
  var on = document.querySelector(".side a.on"), sd = document.querySelector(".side"); if (on) sd.scrollTop = on.offsetTop - sd.clientHeight / 2;
}})();
</script>
<script src="{up}../docs/javascripts/anim.js"></script>
</body></html>
"""


def md_to_html(text, up):
    """Markdown 轉 HTML；.md 連結改成預覽頁的 .html。"""
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    body = markdown.Markdown(
        extensions=EXTS, extension_configs=EXT_CFG
    ).convert(text)
    return re.sub(r'href="([^"#:]+?)\.md(#[^"]*)?"', r'href="\1.html\2"', body)


def chips(m):
    """卡片頁首的標籤（同 overrides/partials/content.html）。"""
    out = [
        '<span class="chip chip-concept">觀念卡</span>'
        if m["type"] == "concept"
        else '<span class="chip chip-problem">狀況卡</span>'
    ]
    out += [
        f'<span class="chip chip-rhino">Rhino {v}</span>'
        for v in m.get("rhino") or []
    ]
    if m["verified"] == "tested":
        out.append(
            f'<span class="chip chip-tested">已實測：{html.escape(m.get("verified_env") or "")}</span>'
        )
    elif m["verified"] == "official-doc":
        out.append('<span class="chip chip-doc">依官方文件，未實測</span>')
    else:
        out.append('<span class="chip chip-untested">未實測</span>')
    if m["type"] == "problem" and m["priority"] == "P2":
        out.append('<span class="chip chip-p2">次要</span>')
    return '<div class="card-meta">' + "".join(out) + "</div>"


def sidebar(cards, cur, up):
    """左側目錄：首頁、錯誤總表、分部 → 章 → 課｜常見狀況。目前頁標 .on 並展開。"""

    def link(href, text, key):
        on = ' class="on" aria-current="page"' if key == cur else ""
        return f'<a href="{up}{href}"{on}>{text}</a>'

    out = [
        link("index.html", "首頁（課程目錄）", "index"),
        link("errors.html", "錯誤訊息總表", "errors"),
        link("git-commands.html", "Git 指令總表", "git-commands"),
    ]
    for part in gen.PARTS:
        out.append(f'<div class="side-part">{part["label"]}</div>')
        for ch in part["chapters"]:
            a = ch["area"]
            lessons, main, minor = gen.chapter_cards(cards, ch)
            keys = {a} | {s for s, _ in lessons + main + minor}
            opn = " open" if cur in keys else ""
            out.append(
                f"<details{opn}><summary>{gen.chapter_label(ch)}</summary><div>"
            )
            out.append(link(f"{a}/index.html", "本章介紹", a))
            out += [
                link(
                    f"{a}/{s}.html",
                    f'<span class="no">{ch["no"]}.{k}</span>{m["title"]}',
                    s,
                )
                for k, (s, m) in enumerate(lessons, 1)
            ]
            probs = main + minor
            if probs:
                po = " open" if cur in {s for s, _ in probs} else ""
                out.append(
                    f"<details{po}><summary>常見狀況（{len(probs)}）</summary><div>"
                )
                out += [link(f"{a}/{s}.html", m["title"], s) for s, m in probs]
                out.append("</div></details>")
            out.append("</div></details>")
    return "\n".join(out)


def reading_order(cards):
    """上一頁／下一頁的順序：封面 → 每章（章頁、課）。"""
    seq = [("index", "index.html", "首頁")]
    for ch in gen.CHAPTERS:
        lessons, _, _ = gen.chapter_cards(cards, ch)
        a = ch["area"]
        seq.append((a, f"{a}/index.html", f"第 {ch['no']} 章　{ch['title']}"))
        seq += [
            (s, f"{a}/{s}.html", f"{ch['no']}.{k}　{m['title']}")
            for k, (s, m) in enumerate(lessons, 1)
        ]
    return seq


def pager(seq, cur, up):
    keys = [k for k, _, _ in seq]
    if cur not in keys:
        return ""
    i = keys.index(cur)
    prev = (
        f'<a href="{up}{seq[i - 1][1]}"><small>上一課</small>{seq[i - 1][2]}</a>'
        if i > 0
        else "<span></span>"
    )
    nxt = (
        f'<a href="{up}{seq[i + 1][1]}" style="text-align:right"><small>下一課</small>{seq[i + 1][2]}</a>'
        if i + 1 < len(seq)
        else "<span></span>"
    )
    return f'<nav class="pager">{prev}{nxt}</nav>'


def card_body(cards, s, up):
    """卡片頁：H1 後放標籤；狀況卡尾端加相關卡。"""
    m, body, p = cards[s]
    out = md_to_html(body, up)
    out = out.replace("</h1>", "</h1>" + chips(m), 1)
    if m["type"] == "problem" and m.get("related"):
        lis = "".join(
            f'<li><a href="{up}{cards[r][0]["area"]}/{r}.html">{cards[r][0]["title"]}</a></li>'
            for r in m["related"]
            if r in cards
        )
        out += f'<h2 class="related-head">相關卡</h2><ul class="related-list">{lis}</ul>'
    return out


def write(rel, title, side_key, body, cards, sprite, seq, crumb=""):
    up = "../" * rel.count("/")
    page = PAGE.format(
        title=title,
        site=SITE,
        up=up,
        css=CHROME_CSS,
        sprite=sprite,
        side=sidebar(cards, side_key, up),
        crumb=crumb,
        body=body,
        pager=pager(seq, side_key, up),
    )
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")


def gallery(sprite):
    """舊的動畫總覽頁：全部動畫排在一頁。"""
    parts = []
    for p in sorted(DOCS.rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", text, re.M)
        for fig in FIG.findall(text):
            name = title.group(1) if title else p.stem
            parts.append(
                f"<h2>{name}（{p.relative_to(DOCS).as_posix()}）</h2>\n{fig}"
            )
    body = f"<h1>動畫圖解總覽（{len(parts)} 張）</h1>" + "\n".join(parts)
    page = PAGE.format(
        title="動畫圖解總覽",
        site=SITE,
        up="",
        css=CHROME_CSS,
        sprite=sprite,
        side="",
        crumb="",
        body=body,
        pager="",
    )
    (OUT / "anim-gallery.html").write_text(page, encoding="utf-8")
    return len(parts)


SITE = re.search(
    r'^site_name = "(.*)"', gen.TOML.read_text(encoding="utf-8"), re.M
).group(1)


def main():
    """寫出整站預覽。"""
    cards, problems = gen.load_cards()
    problems += gen.check_curriculum(cards)
    if problems:
        print("先修好 gen.py 的問題：", *problems, sep="\n  ")
        return 1
    sprite = re.sub(
        r"\{#.*?#\}\s*",
        "",
        (ROOT / "overrides/partials/anim-sprite.html").read_text(
            encoding="utf-8"
        ),
    )
    seq = reading_order(cards)
    write(
        "index.html",
        "首頁",
        "index",
        md_to_html((DOCS / "index.md").read_text(encoding="utf-8"), ""),
        cards,
        sprite,
        seq,
    )
    write(
        "errors.html",
        "錯誤訊息總表",
        "errors",
        md_to_html((DOCS / "errors.md").read_text(encoding="utf-8"), ""),
        cards,
        sprite,
        seq,
    )
    write(
        "git-commands.html",
        "Git 指令總表",
        "git-commands",
        md_to_html((DOCS / "git-commands.md").read_text(encoding="utf-8"), ""),
        cards,
        sprite,
        seq,
    )
    for ch in gen.CHAPTERS:
        a = ch["area"]
        part = gen.PARTS[ch["part"]]["label"]
        crumb = f'<div class="crumb"><a href="../index.html">首頁</a> › {part}</div>'
        write(
            f"{a}/index.html",
            ch["title"],
            a,
            md_to_html(
                (DOCS / a / "index.md").read_text(encoding="utf-8"), "../"
            ),
            cards,
            sprite,
            seq,
            crumb,
        )
        for s, (m, _, _) in cards.items():
            if m["area"] != a:
                continue
            crumb = (
                f'<div class="crumb"><a href="../index.html">首頁</a> › {part} › '
                f'<a href="index.html">{gen.chapter_label(ch)}</a></div>'
            )
            write(
                f"{a}/{s}.html",
                m["title"],
                s,
                card_body(cards, s, "../"),
                cards,
                sprite,
                seq,
                crumb,
            )
    n = gallery(sprite)
    print(
        f"預覽 {len(cards)} 張卡＋{len(gen.CHAPTERS)} 章＋封面、錯誤總表；動畫 {n} 張 → {OUT / 'index.html'}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
