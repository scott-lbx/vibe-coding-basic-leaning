"""產生錯誤訊息總表、各區索引頁與 zensical.toml 的 nav，並檢查卡片。

用法（repo 根目錄）：
    .venv\\Scripts\\python tools\\gen.py          # 產生並檢查
    .venv\\Scripts\\python tools\\gen.py --check  # 只檢查，不寫檔

檢查項目：frontmatter 必填欄、slug 與檔名一致、related 指到存在的卡、
卡內相對連結指到存在的檔、說明段字數、簡體字、已移除主題的殘留詞。
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TOML = ROOT / "zensical.toml"

AREAS = [
    ("win", "終端機與 VS Code"), ("git", "Git 與 GitHub"),
    ("pages", "網站發布"), ("py", "Python 環境"),
    ("gh", "GH Script 與 VS Code"), ("ai", "AI 工具"),
    ("proj", "專案結構"),
]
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
    if "--check" not in sys.argv:
        write_errors(cards)
        write_indexes(cards)
        write_nav(cards)
    print(f"卡片 {len(cards)} 張；問題 {len(problems)} 個")
    for x in problems:
        print("  -", x)
    return 1 if problems else 0


def order(cards, area):
    items = [(s, m) for s, (m, _, _) in cards.items() if m.get("area") == area]
    return sorted(
        items,
        key=lambda x: (x[1]["type"] != "concept", x[1]["priority"], x[0]),
    )


def write_errors(cards):
    """錯誤訊息總表：依區分組，區內依原文排序。"""
    out = [
        "---",
        "title: 錯誤訊息總表",
        "---",
        "",
        "# 錯誤訊息總表",
        "",
        "畫面上出現錯誤時，在這頁找錯誤原文裡的一段字，點右欄連到對應的卡。"
        "電腦按 ++ctrl+f++；手機用瀏覽器選單裡的「在網頁中尋找」。",
        "",
        "「原文」欄：**已實測**＝在本手冊環境實際看過這行字；**未核對**＝"
        "依來源或推論寫成，確切字樣可能和你畫面上的略有不同，找不到時改搜其中的關鍵字。",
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

    回傳 (原文, verified, 標題, 路徑) 的清單。
    """
    rows = []
    for meta, _, p in cards.values():
        if meta.get("area") != area:
            continue
        rel = p.relative_to(DOCS).as_posix()
        for e in meta.get("errors") or []:
            rows.append((e, meta["verified"], meta["title"], rel))
    return sorted(rows, key=lambda r: r[0].lower().lstrip("!* "))


def error_line(e, verified, title, rel):
    """一列表格：（未驗證）字尾或卡片未實測，標「未核對」。"""
    unverified = e.endswith("（未驗證）")
    cell = e.removesuffix("（未驗證）").rstrip().replace("|", "\\|")
    state = "已實測" if verified == "tested" and not unverified else "未核對"
    return f"| `{cell}` | {state} | [{title}]({rel}) |"


def write_indexes(cards):
    """各區索引：觀念卡、常見狀況；次要（P2）狀況收進可展開區塊。"""
    for area, name in AREAS:
        items = order(cards, area)
        out = ["---", f"title: {name}", "---", "", f"# {name}", ""]
        concept = [(s, m) for s, m in items if m["type"] == "concept"]
        main = [
            (s, m)
            for s, m in items
            if m["type"] == "problem" and m["priority"] != "P2"
        ]
        minor = [
            (s, m)
            for s, m in items
            if m["type"] == "problem" and m["priority"] == "P2"
        ]
        if concept:
            out += [
                "## 觀念卡", "",
                "先懂這幾件事，後面的狀況比較好對照。", "",
            ]
            out += [f"- [{m['title']}]({s}.md)" for s, m in concept] + [""]
        if main:
            out += ["## 狀況卡", "", "照你看到的畫面或錯誤找。", ""]
            out += [f"- [{m['title']}]({s}.md)" for s, m in main] + [""]
        if minor:
            out += [f'??? note "較少碰到的狀況（{len(minor)} 張）"', ""]
            out += [f"    - [{m['title']}]({s}.md)" for s, m in minor] + [""]
        (DOCS / area / "index.md").write_text("\n".join(out), encoding="utf-8")


def write_nav(cards):
    lines = [
        "nav = [", '  { "首頁" = "index.md" },',
        '  { "錯誤訊息總表" = "errors.md" },',
    ]
    for area, name in AREAS:
        lines.append(f'  {{ "{name}" = [')
        lines.append(f'    "{area}/index.md",')
        for s, m in order(cards, area):
            title = m["title"].replace('"', '\\"')
            lines.append(f'    {{ "{title}" = "{area}/{s}.md" }},')
        lines.append("  ] },")
    lines.append("]")
    text = TOML.read_text(encoding="utf-8")
    new = re.sub(
        r"(# >>> nav.*?\n).*?(# <<< nav)",
        lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2),
        text,
        flags=re.S,
    )
    TOML.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
