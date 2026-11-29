"""建一份可直接雙擊開啟的離線版網站到 site_offline/。

用法（repo 根目錄）：
    .venv/Scripts/python tools/build_offline.py

做法：複製 zensical.toml，加上 offline 外掛（關掉目錄式網址，
file:// 也能點連結）與 site_dir，建置後刪掉暫用設定檔。
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "zensical.toml"
TMP = ROOT / "zensical.offline.toml"


def main():
    """產生暫用設定檔、建置離線版、清掉暫用檔。"""
    text = SRC.read_text(encoding="utf-8")
    text = text.replace(
        "[project]\n", '[project]\nsite_dir = "site_offline"\n', 1
    )
    text += "\n[project.plugins.offline]\nenabled = true\n"
    TMP.write_text(text, encoding="utf-8")
    exe = ROOT / ".venv" / "Scripts" / "zensical.exe"
    try:
        r = subprocess.run(
            [str(exe), "build", "--clean", "-f", str(TMP)], cwd=ROOT
        )
    finally:
        TMP.unlink(missing_ok=True)
    print("離線版：", ROOT / "site_offline" / "index.html")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
