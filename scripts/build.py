#!/usr/bin/env python3
"""Build index.html from src/template.html and src/content.json.

    python3 scripts/build.py          # write index.html
    python3 scripts/build.py --check  # exit 1 if index.html is out of date

Pull the site's latest content back from a published page (for example one
saved from the Claude-hosted editor) into src/content.json:

    python3 scripts/build.py --extract path/to/page.html
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "template.html"
CONTENT = ROOT / "src" / "content.json"
OUT = ROOT / "index.html"
MARK = "__CONTENT__"
BLOCK = re.compile(r'<script type="application/json" id="content">(.*?)</script>', re.S)


def build() -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARK) != 1:
        sys.exit(f"{TEMPLATE} must contain {MARK} exactly once")
    content = json.loads(CONTENT.read_text(encoding="utf-8"))
    for key in ("site", "sections"):
        if key not in content:
            sys.exit(f"{CONTENT} is missing '{key}'")
    data = json.dumps(content, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return template.replace(MARK, data)


def extract(page: Path) -> None:
    match = BLOCK.search(page.read_text(encoding="utf-8"))
    if not match:
        sys.exit(f"No content block found in {page}")
    content = json.loads(match.group(1))
    CONTENT.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {CONTENT.relative_to(ROOT)} from {page}")


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["--extract"] and len(args) == 2:
        extract(Path(args[1]))
        return
    html = build()
    if args == ["--check"]:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != html:
            sys.exit("index.html is out of date: run python3 scripts/build.py")
        print("index.html is up to date")
        return
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
