r"""產生首頁課程目錄、各章頁與錯誤訊息總表，並檢查卡片。

課程結構（分部、章、課的順序）與網站名稱在 repo 根目錄的 curriculum.yml；
左側目錄由 tools/build.py 依同一份資料產生。

用法（repo 根目錄）：
    .venv\Scripts\python tools\gen.py          # 產生並檢查
    .venv\Scripts\python tools\gen.py --check  # 只檢查，不寫檔

檢查項目：frontmatter 必填欄、slug 與檔名一致、related 指到存在的卡、
卡內相對連結指到存在的檔、說明段字數、簡體字、已移除主題的殘留詞、
每張觀念卡都排進課程且只排一次。
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CURRICULUM = ROOT / "curriculum.yml"
PART_NO = "一二三四五六七八九"
# 章頁要連到 Git 指令總表的區
GIT_AREAS = ("git", "github", "branch", "conflict")


def load_curriculum():
    """讀 curriculum.yml，回傳 (網站設定, 分部清單, 章清單)。

    每章加上 no（章號）與 part（分部序）。
    """
    data = yaml.safe_load(CURRICULUM.read_text(encoding="utf-8"))
    site, parts, chapters = data["site"], data["parts"], []
    for i, part in enumerate(parts):
        part["label"] = f"第{PART_NO[i]}部　{part['title']}"
        for ch in part["chapters"]:
            ch["no"], ch["part"] = len(chapters) + 1, i
            chapters.append(ch)
    return site, parts, chapters


SITE, PARTS, CHAPTERS = load_curriculum()
AREAS = [(ch["area"], ch["title"]) for ch in CHAPTERS]
REQUIRED = [
    "slug", "type", "title", "area", "rhino",
    "errors", "verified", "sources", "priority", "related",
]
# 已移除主題：出現就是殘留（§1）
BANNED = [
    "Boids", "Dijkstra", "RhinoCommon",
    ".gha", "Visual Studio ", "Rhino.Templates",
    "GitHub Desktop", "GitHub Classroom", "練習題",
    "試試看", "搜尋框",
]
# 常見簡體字（出現就擋）
# 只列簡繁字形不同的字（「示」「置」「行」「制」「境」繁簡同形，不列）
SIMPLIFIED = set(
    "们这个为说对时会还没开关发现进远仓库码设运错误输复显让从网络环装键选项请统读写线图"
)


def read_card(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), m.group(2)


def section(body, name):
    m = re.search(rf"^## {name}\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return m.group(1) if m else ""


def check_meta(meta, area, p):
    """檢查 frontmatter 欄位，回傳問題清單。"""
    rel = p.relative_to(DOCS).as_posix()
    out = [f"{rel}: 缺欄位 {k}" for k in REQUIRED if k not in meta]
    if meta.get("slug") != p.stem:
        out.append(f"{rel}: slug 與檔名不同")
    if meta.get("area") != area:
        out.append(f"{rel}: area 與資料夾不同")
    if meta.get("type") not in ("concept", "problem"):
        out.append(f"{rel}: type 錯")
    if meta.get("verified") not in ("tested", "official-doc", "untested"):
        out.append(f"{rel}: verified 錯")
    if meta.get("verified") == "tested" and not meta.get("verified_env"):
        out.append(f"{rel}: tested 但沒寫 verified_env")
    return out


def load_cards():
    """讀所有卡片，回傳 (cards, problems)。"""
    cards, problems = {}, []
    for area, _ in AREAS:
        for p in sorted((DOCS / area).glob("*.md")):
            if p.name == "index.md":
                continue
            meta, body = read_card(p)
            if meta is None:
                problems.append(f"{p.name}: 沒有 frontmatter")
                continue
            problems += check_meta(meta, area, p)
            cards[p.stem] = (meta, body, p)
    return cards, problems


def prose_length(body):
    """算「說明」段字數：不計程式碼、表格、HTML，英文詞算一字。"""
    expl = section(body, "說明")
    prose = re.sub(r"```.*?```", "", expl, flags=re.S)
    prose = re.sub(r"^\s*\|.*$|`[^`\n]*`|<[^>]+>", "", prose, flags=re.M)
    prose = re.sub(r"[A-Za-z0-9][A-Za-z0-9._+\-]*", "x", prose)
    return len(re.sub(r"[\s*#>\[\]()（）：:]", "", prose))


def check_body(meta, body, p, cards):
    """檢查連結、簡體字、殘留詞與字數，回傳問題清單。"""
    rel = p.relative_to(DOCS).as_posix()
    out = [
        f"{rel}: related 指到不存在的 {r}"
        for r in meta.get("related") or []
        if r not in cards
    ]
    for link in re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", body):
        if not (p.parent / link).resolve().exists():
            out.append(f"{rel}: 連結不存在 {link}")
    bad = sorted({c for c in body if c in SIMPLIFIED})
    if bad:
        out.append(f"{rel}: 疑似簡體字 {''.join(bad)}")
    allow = set(meta.get("allow_terms") or [])
    out += [
        f"{rel}: 已移除主題殘留「{w}」"
        for w in BANNED
        if w in body and w not in allow
    ]
    if meta.get("type") == "concept":
        n = prose_length(body)
        if n > 90:
            out.append(f"{rel}: 說明段 {n} 字（目標 ≤90）")
    return out


def main():
    """產生頁面（除非 --check）並印出檢查結果。"""
    cards, problems = load_cards()
    for meta, body, p in cards.values():
        problems += check_body(meta, body, p, cards)
    problems += check_curriculum(cards)
    problems += check_short_titles(cards)
    if "--check" not in sys.argv and not problems:
        write_errors(cards)
        write_indexes(cards)
        write_cover(cards)
    print(f"卡片 {len(cards)} 張；問題 {len(problems)} 個")
    for x in problems:
        print("  -", x)
    return 1 if problems else 0


def check_short_titles(cards):
    """目錄用的短標題不得再有全形括號或冒號。"""
    out = []
    for m, _, p in cards.values():
        t = short_title(m["title"])
        if re.search("[（）：]", t):
            rel = p.relative_to(DOCS).as_posix()
            out.append(f"{rel}: 目錄短標題仍有括號或冒號「{t}」")
    return out


def check_curriculum(cards):
    """每張觀念卡都排進所屬章的 lessons，且只排一次；狀況卡不排。"""
    out, seen = [], {}
    for ch in CHAPTERS:
        for s in ch["lessons"]:
            m = cards.get(s, (None,))[0]
            if m is None:
                out.append(f"curriculum.yml: 找不到卡 {s}")
            elif m["type"] != "concept" or m["area"] != ch["area"]:
                out.append(f"curriculum.yml: {s} 不是 {ch['area']} 的觀念卡")
            seen[s] = seen.get(s, 0) + 1
    for s, (m, _, _) in cards.items():
        if m["type"] == "concept" and seen.get(s) != 1:
            out.append(f"curriculum.yml: 觀念卡 {s} 排了 {seen.get(s, 0)} 次")
    if {a for a, _ in AREAS} != {m["area"] for m, _, _ in cards.values()}:
        out.append("curriculum.yml: 章與 docs/ 的區不一致")
    return out


def chapter_cards(cards, ch):
    """一章的 (課, 常見狀況, 次要狀況)，各是 [(slug, meta)]。"""
    lessons = [(s, cards[s][0]) for s in ch["lessons"]]
    probs = sorted(
        (s, m)
        for s, (m, _, _) in cards.items()
        if m["area"] == ch["area"] and m["type"] == "problem"
    )
    main = [(s, m) for s, m in probs if m["priority"] != "P2"]
    minor = [(s, m) for s, m in probs if m["priority"] == "P2"]
    return lessons, main, minor


def order(cards, area):
    """一區的卡依課程順序：課、常見狀況、次要狀況。"""
    ch = next(c for c in CHAPTERS if c["area"] == area)
    lessons, main, minor = chapter_cards(cards, ch)
    return lessons + main + minor


def write_errors(cards):
    """錯誤訊息總表：依區分組，區內依原文排序。"""
    out = [
        "---",
        "title: 錯誤訊息總表",
        "---",
        "",
        "# 錯誤訊息總表",
        "",
        "錯誤原文的一段字，對應右欄的卡。"
        "電腦按 ++ctrl+f++；手機用瀏覽器選單的「在網頁中尋找」。"
        "先搜最特別的兩三個字（例如 `fetch first`）；"
        "從終端機整行複製時，連續的空格要改成一個。",
        "",
        "「原文」欄：**已實測**＝本手冊環境實際出現過的字樣；**未核對**＝"
        "依來源或推論寫成，字樣可能略有不同，找不到時改搜關鍵字。",
        "",
    ]
    for area, name in AREAS:
        rows = error_rows(cards, area)
        if rows:
            out += [
                f"## {name}",
                "",
                "| 錯誤原文 | 原文 | 卡片 |",
                "|---|---|---|",
            ]
            out += [error_line(*r) for r in rows] + [""]
    (DOCS / "errors.md").write_text("\n".join(out), encoding="utf-8")


def error_rows(cards, area):
    """某一區所有卡的 errors 欄，依原文排序。

    回傳 (原文, verified, 標題, 路徑, errors_when) 的清單；
    沒有 errors_when 的卡，最後一項是空字串。
    """
    rows = []
    for meta, _, p in cards.values():
        if meta.get("area") != area:
            continue
        rel = p.relative_to(DOCS).as_posix()
        when = str(meta.get("errors_when") or "").strip()
        for e in meta.get("errors") or []:
            rows.append((e, meta["verified"], meta["title"], rel, when))
    return sorted(rows, key=lambda r: r[0].lower().lstrip("!* "))


def error_line(e, verified, title, rel, when=""):
    """一列表格：（未驗證）字尾或卡片未實測，標「未核對」。

    when 是卡片的 errors_when（什麼情況下出現），有值就寫在卡片名稱前面，
    用來區分同一句原文對到兩張卡的情況。
    """
    unverified = e.endswith("（未驗證）")
    cell = e.removesuffix("（未驗證）").rstrip().replace("|", "\\|")
    state = "已實測" if verified == "tested" and not unverified else "未核對"
    card = f"[{title}]({rel})"
    if when:
        card = when.replace("|", "\\|") + "：" + card
    return f"| `{cell}` | {state} | {card} |"


def chapter_label(ch):
    """側欄與目錄用的章名，例如「1　終端機與 VS Code」。"""
    return f"{ch['no']}　{ch['title']}"


def short_title(title):
    """目錄用的短標題：去掉冒號後半段與結尾的全形括號補充。

    例如「三種終端機（PowerShell、cmd、Git Bash）」→「三種終端機」。
    卡片頁的 H1 與 frontmatter title 不變。
    """
    t = title.split("：", 1)[0]
    return re.sub(r"\s*（[^（）]*）\s*$", "", t).strip() or title


def lesson_lines(ch, lessons, prefix=""):
    """課程清單：每課前面標「章.課」編號；用短標題。"""
    return [
        f"- **{ch['no']}.{k}**　[{short_title(m['title'])}]({prefix}{s}.md)"
        for k, (s, m) in enumerate(lessons, 1)
    ]


def write_indexes(cards):
    """各章頁：本章介紹、課程（依序）、常見狀況；次要狀況收進可展開區塊。"""
    for ch in CHAPTERS:
        lessons, main, minor = chapter_cards(cards, ch)
        out = [
            "---",
            f"title: {ch['title']}",
            "---",
            "",
            f"# 第 {ch['no']} 章　{ch['title']}",
            "",
            ch["desc"],
            "",
            "## 課程",
            "",
            "依序閱讀的觀念卡。",
            "",
        ]
        out += lesson_lines(ch, lessons) + [""]
        if ch["area"] in GIT_AREAS:
            out += ["指令速查見 [Git 指令總表](../git-commands.md)。", ""]
        if main or minor:
            out += [
                "## 常見狀況",
                "",
                "依畫面或錯誤訊息查找；"
                "錯誤原文可以到[錯誤訊息總表](../errors.md)搜尋。",
                "",
            ]
            out += [f"- [{m['title']}]({s}.md)" for s, m in main] + [""]
        if minor:
            out += [f'??? note "次要狀況（{len(minor)} 張）"', ""]
            out += [f"    - [{m['title']}]({s}.md)" for s, m in minor] + [""]
        path = DOCS / ch["area"] / "index.md"
        path.write_text("\n".join(out), encoding="utf-8")


def cover_toc(cards):
    """首頁的課程目錄（Markdown），分部 → 章 → 課；狀況卡只列張數。"""
    out = ['<div class="course" markdown>', ""]
    for i, part in enumerate(PARTS, 1):
        out += [
            '<div class="part" markdown>',
            "",
            f"### {part['label']} {{#part-{i}}}",
            "",
            part["desc"],
            "{: .part-desc }",
            "",
            '<div class="chapters" markdown>',
            "",
        ]
        for ch in part["chapters"]:
            lessons, main, minor = chapter_cards(cards, ch)
            a = ch["area"]
            out += [
                '<div class="chapter" markdown>',
                "",
                f"#### [{chapter_label(ch)}]({a}/index.md)",
                "",
                ch["desc"],
                "{: .chapter-desc }",
                "",
            ]
            out += lesson_lines(ch, lessons, f"{a}/") + [""]
            n = len(main) + len(minor)
            if n:
                out += [
                    f"[常見狀況 {n} 張]({a}/index.md#常見狀況)",
                    "{: .chapter-more }",
                    "",
                ]
            out += ["</div>", ""]
        out += ["</div>", "", "</div>", ""]
    return out + ["</div>"]


def write_cover(cards):
    """把課程目錄寫進 docs/index.md 的標記之間。"""
    path = DOCS / "index.md"
    text = path.read_text(encoding="utf-8")
    block = "\n".join(cover_toc(cards))
    new = re.sub(
        r"(<!-- >>> 課程目錄.*?-->\n).*?(<!-- <<< 課程目錄 -->)",
        lambda m: m.group(1) + "\n" + block + "\n\n" + m.group(2),
        text,
        flags=re.S,
    )
    path.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
