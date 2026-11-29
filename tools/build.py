r"""建站：把 docs/ 的 Markdown 轉成靜態網站，輸出到 site/。

用法（repo 根目錄，要用專案的 .venv，因為用到 Markdown 套件）：
    .venv\Scripts\python tools\build.py

輸出 site/（每次先清空；已列在 .gitignore）：
    site/index.html                  封面（課程目錄）
    site/errors/index.html           錯誤訊息總表
    site/git-commands/index.html     Git 指令總表
    site/<區>/index.html             各章頁
    site/<區>/<slug>/index.html      卡片
    site/anim-gallery/index.html     全部動畫排在一頁（不在目錄裡）
    site/404.html                    GitHub Pages 的找不到頁面

網址是目錄式（例如 git/git-commit/），和舊版網站相同。站內連結一律寫到
index.html，所以本機直接用瀏覽器開 site/index.html 也能逐頁點。
外框（頁首、左側目錄、上一課／下一課）的樣式在 theme/。
建站最後檢查全站的站內連結與錨點，有找不到的就印出並回傳 1。
"""

import hashlib
import html
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

import markdown
import yaml
from pygments.formatters import HtmlFormatter
from pymdownx.slugs import slugify

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen  # noqa: E402

ROOT, DOCS = gen.ROOT, gen.DOCS
OUT = ROOT / "site"
THEME = ROOT / "theme"
SITE = gen.SITE
BASE = urlparse(SITE["url"]).path or "/"
FIG = re.compile(r'<figure class="anim">.*?</figure>', re.S)
EXTS = [
    "abbr", "admonition", "attr_list",
    "def_list", "md_in_html", "tables",
    "toc", "pymdownx.details", "pymdownx.highlight",
    "pymdownx.inlinehilite", "pymdownx.keys", "pymdownx.mark",
    "pymdownx.superfences", "pymdownx.tabbed",
]
EXT_CFG = {
    # 保留中文標題當錨點（例如 #常見狀況）
    "toc": {"permalink": "¶", "slugify": slugify(case="lower")},
    "pymdownx.highlight": {
        "anchor_linenums": True,
        "pygments_lang_class": True,
    },
    "pymdownx.tabbed": {
        "alternate_style": True,
        "combine_header_slug": True,
    },
}

PAGE = """<!doctype html>
<html lang="zh-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{robots}
<link rel="stylesheet" href="{up}assets/base.css?v={v[base]}">
<link rel="stylesheet" href="{up}assets/pygments.css?v={v[pyg]}">
<link rel="stylesheet" href="{up}stylesheets/extra.css?v={v[extra]}">
</head><body data-md-color-scheme="default" data-md-color-accent="blue">
<script>try{{var s=localStorage.getItem("color-scheme")||(matchMedia("(prefers-color-scheme: dark)").matches?"slate":"default");document.body.setAttribute("data-md-color-scheme",s)}}catch(e){{}}</script>
<a class="skip" href="#main">跳到內文</a>
{sprite}
<header class="top">
<button id="nav-toggle" type="button" aria-controls="side" aria-expanded="false">☰ 目錄</button>
<a class="site" href="{up}index.html">{site}</a><span class="sp"></span>
<button id="scheme-toggle" type="button">深色</button>
</header>
<div class="wrap">
<nav class="side" id="side" aria-label="目錄">{side}</nav>
<main class="md-typeset" id="main">{crumb}{body}{pager}<footer class="foot">{footer}</footer></main>
</div>
<script src="{up}assets/site.js?v={v[site]}"></script>
<script src="{up}javascripts/anim.js?v={v[anim]}"></script>
</body></html>
"""


def out_path(md_rel):
    """docs/ 底下的 .md 路徑 → site/ 底下的 .html 路徑（目錄式網址）。

    index.md → index.html；git/index.md → git/index.html；
    git/git-commit.md → git/git-commit/index.html。
    """
    stem = md_rel[: -len(".md")]
    if stem == "index" or stem.endswith("/index"):
        return stem + ".html"
    return stem + "/index.html"


def rel_url(target_out, page_out):
    """從 page_out 這頁連到 target_out 的相對網址。"""
    here = posixpath.dirname(page_out) or "."
    return posixpath.relpath(target_out, here)


def fix_links(body, md_rel, page_out):
    """把 Markdown 裡指到 .md 的連結改成網站的相對網址。"""
    src_dir = posixpath.dirname(md_rel)

    def repl(m):
        target = posixpath.normpath(posixpath.join(src_dir, m.group(1)))
        url = rel_url(out_path(target + ".md"), page_out)
        return f'href="{url}{m.group(2) or ""}"'

    return re.sub(r'href="([^"#:]+?)\.md(#[^"]*)?"', repl, body)


def md_to_html(text, md_rel, page_out):
    """Markdown 轉 HTML（去掉 frontmatter），改寫 .md 連結、收合來源段。"""
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    body = markdown.Markdown(
        extensions=EXTS, extension_configs=EXT_CFG
    ).convert(text)
    body = collapse_sources(fix_links(body, md_rel, page_out))
    return FIGURE.sub(lambda m: static_last_step(m.group(0)), body)


FIGURE = re.compile(r'<figure class="anim">.*?</figure>', re.S)
VIEW = re.compile(r'(<div class="anim-view"[^>]*>)(.*?)(</div>)', re.S)
SHOWN = re.compile(r'<[a-zA-Z][^>]*\sdata-s="([^"]+)"[^>]*>')


def static_last_step(fig):
    """動畫在 JS 接手前（或 JS 沒載入）就顯示乾淨的最後一步。

    每個視圖：data-s 範圍不含最後一步的元素先加 a-off（看不見）；
    第二個以後的視圖先加 hidden。anim.js 載入後照常逐步切換。
    沒有這一步，JS 失效時每一步的字會全部疊在一起。
    """

    def view(m, first):
        inner = m.group(2)
        steps = inner.split('<ol class="anim-steps"', 1)[-1]
        n = len(re.findall(r"<li[ >]", steps))
        inner = SHOWN.sub(lambda t: hide_if_off(t, n), inner)
        head = m.group(1) if first else m.group(1)[:-1] + " hidden>"
        return head + inner + m.group(3)

    count = iter(range(1000))
    return VIEW.sub(lambda m: view(m, next(count) == 0), fig)


def hide_if_off(tag_match, n):
    """data-s 範圍（"2"、"1-2"、"=2"）不含第 n 步，就在標籤加上 a-off。"""
    tag, v = tag_match.group(0), tag_match.group(1).strip()
    if v.startswith("="):
        lo = hi = int(v[1:])
    elif "-" in v:
        lo, hi = (int(x) for x in v.split("-", 1))
    else:
        lo, hi = int(v), n
    if lo <= n <= hi:
        return tag
    if re.search(r'\sclass="', tag):
        return re.sub(r'(\sclass=")', r"\1a-off ", tag, count=1)
    return re.sub(r"^(<[a-zA-Z]+)", r'\1 class="a-off"', tag)


SOURCES = re.compile(r'<h2 id="來源">.*?</h2>(.*?)(?=<h2[ >]|\Z)', re.S)


def collapse_sources(body):
    """「## 來源」整段收進預設收起的 <details>，標題列出幾則來源。

    卡片 Markdown 不變；id 留在 <details> 上，#來源 的連結仍然有效。
    """

    def repl(m):
        inner = m.group(1).strip()
        n = len(re.findall(r"<li[ >]", inner))
        label = f"來源（{n} 則）" if n else "來源"
        return (
            f'<details class="sources" id="來源"><summary>{label}</summary>\n'
            f"{inner}\n</details>\n"
        )

    return SOURCES.sub(repl, body)


def front_title(text, default):
    """讀 frontmatter 的 title；沒有就用 default。"""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = yaml.safe_load(m.group(1)) if m else None
    return (meta or {}).get("title") or default


def chips(m):
    """卡片頁首的標籤：類型、Rhino 版本、驗證狀態、次要。"""
    out = [
        '<span class="chip chip-concept">觀念卡</span>'
        if m["type"] == "concept"
        else '<span class="chip chip-problem">狀況卡</span>'
    ]
    out += [
        f'<span class="chip chip-rhino">Rhino {v}</span>'
        for v in m.get("rhino") or []
    ]
    env = html.escape(m.get("verified_env") or "")
    if m["verified"] == "tested":
        out.append(
            f'<span class="chip chip-tested" title="{env}">已實測：{env}</span>'
        )
    elif m["verified"] == "official-doc":
        out.append('<span class="chip chip-doc">依官方文件，未實測</span>')
    else:
        out.append('<span class="chip chip-untested">未實測</span>')
    if m["type"] == "problem" and m["priority"] == "P2":
        out.append('<span class="chip chip-p2">次要</span>')
    return '<div class="card-meta">' + "".join(out) + "</div>"


class Sidebar:
    """左側目錄：首頁、兩張總表、分部 → 章 → 課｜常見狀況（短標題）。

    分部是群組標題；章與常見狀況用 <details> 收合，
    只有目前這頁所在的章（與它的常見狀況）預設展開。
    """

    def __init__(self, cards, cur, up):
        self.cards, self.cur, self.up = cards, cur, up

    def link(self, md_rel, text, key):
        """一個連結；目前頁標 .on。"""
        on = ' class="on" aria-current="page"' if key == self.cur else ""
        return f'<a href="{self.up}{out_path(md_rel)}"{on}>{text}</a>'

    def chapter(self, ch):
        """一章：章頁、課（標章.課編號）、常見狀況。"""
        a = ch["area"]
        lessons, main, minor = gen.chapter_cards(self.cards, ch)
        probs = main + minor
        here = self.cur in {a} | {s for s, _ in lessons + probs}
        attrs = ' class="cur" open' if here else ""

        # 章頁與課
        out = [
            f"<details{attrs}><summary>{gen.chapter_label(ch)}</summary><div>",
            self.link(f"{a}/index.md", "本章介紹", a),
        ]
        for k, (s, m) in enumerate(lessons, 1):
            no = f'<span class="no">{ch["no"]}.{k}</span>'
            title = no + gen.short_title(m["title"])
            out.append(self.link(f"{a}/{s}.md", title, s))

        # 常見狀況：再收一層，目前頁在裡面才展開
        if probs:
            po = " open" if self.cur in {s for s, _ in probs} else ""
            out.append(f"<details{po}><summary>常見狀況</summary><div>")
            out += [
                self.link(f"{a}/{s}.md", gen.short_title(m["title"]), s)
                for s, m in probs
            ]
            out.append("</div></details>")
        out.append("</div></details>")
        return out

    def render(self):
        """整個目錄的 HTML。"""
        out = [
            self.link("index.md", "首頁", "index"),
            self.link("errors.md", "錯誤訊息總表", "errors"),
            self.link("git-commands.md", "Git 指令總表", "git-commands"),
        ]
        for part in gen.PARTS:
            out.append(f'<div class="side-part">{part["label"]}</div>')
            for ch in part["chapters"]:
                out += self.chapter(ch)
        return "\n".join(out)


def reading_order(cards):
    """上一課／下一課的順序：封面 → 每章（章頁、課），[(key, md_rel, 標籤)]。"""
    seq = [("index", "index.md", "首頁")]
    for ch in gen.CHAPTERS:
        lessons, _, _ = gen.chapter_cards(cards, ch)
        a = ch["area"]
        label = f"第 {ch['no']} 章　{ch['title']}"
        seq.append((a, f"{a}/index.md", label))
        seq += [
            (
                s,
                f"{a}/{s}.md",
                f"{ch['no']}.{k}　{gen.short_title(m['title'])}",
            )
            for k, (s, m) in enumerate(lessons, 1)
        ]
    return seq


def pager(seq, cur, up):
    """頁尾的上一課／下一課；不在閱讀順序裡的頁（狀況卡、總表）不放。"""
    keys = [k for k, _, _ in seq]
    if cur not in keys:
        return ""
    i = keys.index(cur)
    prev = nxt = "<span></span>"
    if i > 0:
        _, md, label = seq[i - 1]
        prev = f'<a href="{up}{out_path(md)}"><small>上一課</small>{label}</a>'
    if i + 1 < len(seq):
        _, md, label = seq[i + 1]
        nxt = (
            f'<a href="{up}{out_path(md)}" style="text-align:right">'
            f"<small>下一課</small>{label}</a>"
        )
    return f'<nav class="pager" aria-label="上一課與下一課">{prev}{nxt}</nav>'


def card_body(cards, s):
    """卡片頁：H1 後放標籤；狀況卡尾端加相關卡。"""
    m, _, p = cards[s]
    md_rel = p.relative_to(DOCS).as_posix()
    page_out = out_path(md_rel)
    text = p.read_text(encoding="utf-8")
    out = md_to_html(text, md_rel, page_out)
    out = out.replace("</h1>", "</h1>" + chips(m), 1)
    if m["type"] == "problem" and m.get("related"):
        out += related_list(cards, m["related"], page_out)
    return out


def related_list(cards, related, page_out):
    """狀況卡尾端的「相關卡」清單（完整標題）。"""
    lis = ""
    for r in related:
        if r not in cards:
            continue
        rm = cards[r][0]
        url = rel_url(out_path(f"{rm['area']}/{r}.md"), page_out)
        lis += f'<li><a href="{url}">{rm["title"]}</a></li>'
    return (
        '<h2 class="related-head">相關卡</h2>'
        f'<ul class="related-list">{lis}</ul>'
    )


class Writer:
    """把一頁套上外框寫進 site/。"""

    def __init__(self, cards, ver):
        self.cards, self.ver = cards, ver
        self.seq = reading_order(cards)
        self.sprite = (THEME / "anim-sprite.html").read_text(encoding="utf-8")

    def page(self, page_out, key, title, body, crumb="", up=None):
        """寫一頁；up 是回到網站根目錄的路徑（預設依 page_out 的層數算）。"""
        if up is None:
            up = "../" * page_out.count("/")
        full = SITE["name"] if key == "index" else f"{title} - {SITE['name']}"
        text = PAGE.format(
            title=html.escape(full),
            desc=html.escape(SITE["description"]),
            robots=(
                '\n<meta name="robots" content="noindex">'
                if key in ("404", "gallery")
                else ""
            ),
            up=up,
            v=self.ver,
            site=html.escape(SITE["name"]),
            sprite=self.sprite,
            side=Sidebar(self.cards, key, up).render()
            if key != "gallery"
            else "",
            crumb=crumb,
            body=body,
            pager=pager(self.seq, key, up),
            footer=html.escape(SITE["footer"]),
        )
        path = OUT / page_out
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def doc(self, md_rel, key, crumb=""):
        """docs/ 底下一頁非卡片的 Markdown（封面、總表、章頁）。"""
        text = (DOCS / md_rel).read_text(encoding="utf-8")
        page_out = out_path(md_rel)
        title = front_title(text, key)
        self.page(
            page_out, key, title, md_to_html(text, md_rel, page_out), crumb
        )


def crumb(up, *items):
    """麵包屑：首頁 › 分部 › 章；items 是 (文字, md_rel 或 None)。"""
    parts = [f'<a href="{up}index.html">首頁</a>']
    for text, md in items:
        parts.append(
            f'<a href="{up}{out_path(md)}">{text}</a>' if md else text
        )
    return '<div class="crumb">' + " › ".join(parts) + "</div>"


def write_chapters(w, cards):
    """各章頁與卡片。"""
    for ch in gen.CHAPTERS:
        a = ch["area"]
        part = gen.PARTS[ch["part"]]["label"]
        w.doc(f"{a}/index.md", a, crumb("../", (part, None)))
        for s, (m, _, _) in cards.items():
            if m["area"] != a:
                continue
            c = crumb(
                "../../",
                (part, None),
                (gen.chapter_label(ch), f"{a}/index.md"),
            )
            w.page(
                f"{a}/{s}/index.html", s, m["title"], card_body(cards, s), c
            )


def write_gallery(w):
    """動畫總覽頁：全部動畫排在一頁，方便目視檢查（不在目錄裡）。"""
    parts = []
    for p in sorted(DOCS.rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", text, re.M)
        name = title.group(1) if title else p.stem
        for fig in FIG.findall(text):
            rel = p.relative_to(DOCS).as_posix()
            parts.append(f"<h2>{html.escape(name)}（{rel}）</h2>\n{fig}")
    body = f"<h1>動畫圖解總覽（{len(parts)} 張）</h1>" + "\n".join(parts)
    w.page("anim-gallery/index.html", "gallery", "動畫圖解總覽", body)
    return len(parts)


def write_404(w):
    """找不到頁面：GitHub Pages 會用它回應任何網址，所以連結用絕對路徑。"""
    body = (
        "<h1>找不到這一頁</h1>"
        f'<p>網址可能打錯，或這一頁已經移動。回到<a href="{BASE}index.html">首頁</a>，'
        f'或到<a href="{BASE}errors/index.html">錯誤訊息總表</a>搜尋。</p>'
    )
    w.page("404.html", "404", "找不到這一頁", body, up=BASE)


def copy_assets():
    """docs/ 底下的非 Markdown 檔（extra.css、anim.js）原樣複製；外框樣式放 assets/。"""
    for p in DOCS.rglob("*"):
        if p.is_file() and p.suffix != ".md":
            dest = OUT / p.relative_to(DOCS)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)
    assets = OUT / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("base.css", "site.js"):
        shutil.copy2(THEME / name, assets / name)

    # 程式碼上色：淺色、深色各一組
    light = HtmlFormatter(style="default").get_style_defs(".highlight")
    dark = HtmlFormatter(style="github-dark").get_style_defs(
        '[data-md-color-scheme="slate"] .highlight'
    )
    reset = (
        '.highlight, [data-md-color-scheme="slate"] .highlight '
        "{ background: transparent; }\n"
    )
    (assets / "pygments.css").write_text(
        light + "\n" + dark + "\n" + reset, encoding="utf-8"
    )
    return asset_versions()


def asset_versions():
    """CSS、JS 的內容 hash，接在網址後面（?v=）。

    GitHub Pages 讓瀏覽器快取 10 分鐘；網址不變時，剛部署完可能拿到舊的
    anim.js 配新的頁面，動畫的步驟會全部疊在一起。內容一改網址就變。
    """
    files = {
        "base": "assets/base.css", "pyg": "assets/pygments.css",
        "extra": "stylesheets/extra.css", "site": "assets/site.js",
        "anim": "javascripts/anim.js",
    }
    return {
        k: hashlib.sha1((OUT / f).read_bytes()).hexdigest()[:10]
        for k, f in files.items()
    }


def site_href(page, href):
    """站內連結 → site/ 底下的檔案路徑；站外連結回傳 None。"""
    if href.startswith(BASE) and href != "/":
        return OUT / unquote(href[len(BASE) :] or "index.html")
    path = (page.parent / unquote(href)).resolve()
    return path / "index.html" if href.endswith("/") else path


def check_links():
    """檢查 site/ 裡每個站內連結與錨點都存在，回傳問題清單。"""
    pages = {
        p.resolve(): p.read_text(encoding="utf-8") for p in OUT.rglob("*.html")
    }
    ids = {
        p: {html.unescape(i) for i in re.findall(r'\sid="([^"]+)"', t)}
        for p, t in pages.items()
    }
    out = []
    for p, t in pages.items():
        for href in re.findall(r'(?<![\w:-])(?:href|src)="([^"]+)"', t):
            href = html.unescape(href)
            if re.match(r"[a-z]+:|//|#", href):
                continue
            path, _, frag = href.partition("#")
            path = path.partition("?")[0]
            target = site_href(p, path)
            where = p.relative_to(OUT.resolve()).as_posix()
            if not target.exists():
                out.append(f"{where}: 連結不存在 {href}")
            elif frag and target in ids and unquote(frag) not in ids[target]:
                out.append(f"{where}: 錨點不存在 {href}")
    return out


def main():
    """清空 site/，寫出整站，最後檢查站內連結。"""
    cards, problems = gen.load_cards()
    problems += gen.check_curriculum(cards)
    if problems:
        print("先修好 gen.py 的問題：", *problems, sep="\n  ")
        return 1
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    ver = copy_assets()

    # 封面、兩張總表、各章頁與卡片、動畫總覽、404
    w = Writer(cards, ver)
    w.doc("index.md", "index")
    w.doc("errors.md", "errors")
    w.doc("git-commands.md", "git-commands")
    write_chapters(w, cards)
    n = write_gallery(w)
    write_404(w)

    bad = check_links()
    pages = len(list(OUT.rglob("*.html")))
    print(
        f"建站 {pages} 頁（卡片 {len(cards)} 張、{len(gen.CHAPTERS)} 章、動畫 {n} 張）"
        f" → {OUT / 'index.html'}；站內連結問題 {len(bad)} 個"
    )
    for x in bad:
        print("  -", x)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
