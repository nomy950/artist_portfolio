#!/usr/bin/env python3
"""Build the site into _site/ from src/template.html and content/content.json.

    python3 scripts/build.py           # build _site/ (what GitHub Pages serves)
    python3 scripts/build.py --check   # validate content only, build nothing

Needs only Python 3. GitHub Actions runs this on every push to main.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "template.html"
CONTENT = ROOT / "content" / "content.json"
OUT = ROOT / "_site"
COPY = ["images", "media", "admin"]
MARK = "__CONTENT__"
MEDIA_PATH = re.compile(r"^(images|media)/[\w\-. /]+$")
MEDIA_KEYS = {"img", "video", "heroImg", "portrait", "file"}


def media_refs(node):
    """Yield every photo/video path the content points at."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key in MEDIA_KEYS and isinstance(value, str) and value:
                yield value
            else:
                yield from media_refs(value)
    elif isinstance(node, list):
        for value in node:
            yield from media_refs(value)


def load_content():
    try:
        content = json.loads(CONTENT.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        sys.exit(f"{CONTENT.relative_to(ROOT)} is not valid JSON: {err}")
    for key in ("site", "sections"):
        if key not in content:
            sys.exit(f"{CONTENT.relative_to(ROOT)} is missing '{key}'")
    problems = []
    for ref in media_refs(content):
        if not MEDIA_PATH.match(ref) or ".." in ref:
            problems.append(f"not an images/ or media/ path: {ref}")
        elif not (ROOT / ref).is_file():
            problems.append(f"file not found: {ref}")
    for p in problems:
        print(f"warning: {p}", file=sys.stderr)
    return content


def build(content) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARK) != 1:
        sys.exit(f"{TEMPLATE.relative_to(ROOT)} must contain {MARK} exactly once")
    data = json.dumps(content, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    site = content["site"]
    name = html.escape(site.get("name", ""))
    desc = html.escape(" ".join(str(site.get("tagline") or "").split()) or f"{site.get('name', '')}: artist and scenic designer.")
    template = re.sub(r"<title>.*?</title>", f"<title>{name}</title>", template, count=1)
    template = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', template, count=1)
    look = "dark" if str(content["site"].get("theme", "Light")).lower() == "dark" else "light"
    return template.replace(MARK, data).replace('<html lang="en">', f'<html lang="en" data-look="{look}">', 1)


def main() -> None:
    content = load_content()
    html = build(content)
    if sys.argv[1:] == ["--check"]:
        print("content is valid")
        return
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "404.html").write_text(html, encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    access = ROOT / "content" / "editor-access.json"
    if access.is_file():
        shutil.copyfile(access, OUT / "editor-access.json")
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, OUT / name, ignore=shutil.ignore_patterns(".gitkeep", ".DS_Store"))
    print(f"Built {OUT.relative_to(ROOT)}/ ({len(html):,} bytes of HTML)")


if __name__ == "__main__":
    main()
