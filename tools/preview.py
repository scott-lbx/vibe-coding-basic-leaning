"""不經 Zensical，產生動畫圖解的本機預覽頁 preview/index.html。

用法（repo 根目錄）：
    python tools/preview.py

做法：從 docs/ 所有卡片抽出 <figure class="anim"> 區塊，
連同 extra.css、anim.js、圖示庫（overrides/partials/anim-sprite.html）
組成一頁。只用 Python 標準函式庫，直接用瀏覽器開檔即可。
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "preview" / "index.html"
FIG = re.compile(r'<figure class="anim">.*?</figure>', re.S)

PAGE = """<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>動畫圖解預覽</title>
<link rel="stylesheet" href="../docs/stylesheets/extra.css">
<style>
body {{ font-family: "Microsoft JhengHei", sans-serif; max-width: 820px;
  margin: 1.5rem auto; padding: 0 1rem; font-size: 18px; color: #222; }}
body.dark {{ background: #1e2129; color: #e4e6ea; }}
h2 {{ font-size: 1.1rem; margin-top: 2.2rem; }}
.md-typeset .anim-steps li {{ font-size: .9rem; }}
code {{ background: rgba(127,127,127,.15); padding: 0 .2em; }}
</style>
</head><body class="md-typeset">
{sprite}
<p><label><input type="checkbox" id="dark"> 深色模式</label>
（網站的深色模式在這頁用勾選模擬）</p>
<h1>動畫圖解預覽（{count} 張）</h1>
{body}
<script>
document.getElementById("dark").addEventListener("change", function (e) {{
  document.body.classList.toggle("dark", e.target.checked);
  document.body.setAttribute("data-md-color-scheme", e.target.checked ? "slate" : "default");
}});
</script>
<script src="../docs/javascripts/anim.js"></script>
</body></html>
"""


def main():
    """抽出所有動畫區塊並寫出預覽頁。"""
    sprite_src = ROOT / "overrides" / "partials" / "anim-sprite.html"
    sprite = re.sub(
        r"\{#.*?#\}\s*", "", sprite_src.read_text(encoding="utf-8")
    )
    parts = []
    for p in sorted(DOCS.rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        for i, fig in enumerate(FIG.findall(text), 1):
            title = re.search(r"^# (.+)$", text, re.M)
            name = title.group(1) if title else p.stem
            parts.append(
                f"<h2>{name}（{p.relative_to(DOCS).as_posix()}）</h2>\n{fig}"
            )
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(
        PAGE.format(sprite=sprite, count=len(parts), body="\n".join(parts)),
        encoding="utf-8",
    )
    print(f"動畫 {len(parts)} 張 → {OUT}")
    return 0 if parts else 1


if __name__ == "__main__":
    sys.exit(main())
