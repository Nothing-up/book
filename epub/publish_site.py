"""Publish the latest built EPUB, cover, diagrams, book.json, and book-catalogue.json into `book/dist/`.

Usage:
    python3 epub/publish_site.py [--out-dir dist]

Reads the highest `Nothing Up (vN).epub` beside this script (or `dist/nothing-up-my-sleeve.epub` if
regenerating metadata only) and writes:
  dist/nothing-up-my-sleeve.epub
  dist/cover.jpg
  dist/diagrams/d-<hash>.png
  dist/book.json
  dist/book-catalogue.json
"""
import datetime
import html as html_lib
import json
import pathlib
import re
import shutil
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
BOOK = HERE.parent
OUT = BOOK / "dist"
if len(sys.argv) >= 3 and sys.argv[1] == "--out-dir":
    OUT = pathlib.Path(sys.argv[2]).resolve()

versions = sorted(
    (
        (int(m.group(1)), p)
        for p in HERE.glob("Nothing Up* (v*).epub")
        if (m := re.fullmatch(r"Nothing Up(?: My Sleeve)? \(v(\d+)\)\.epub", p.name))
    ),
    key=lambda t: t[0],
)
if not versions:
    raise SystemExit("no `Nothing Up (vN).epub` beside epub/; build one first with epub/build_epub.py")
n, epub = versions[-1]


def build_catalogue(epub_path: pathlib.Path, version_str: str) -> dict:
    """Regenerate book-catalogue.json directly from the built EPUB's nav & chapters."""
    pages = []
    chap_num = 0
    with zipfile.ZipFile(epub_path) as z:
        nav = z.read("OEBPS/nav.xhtml").decode("utf-8")
        entries = re.findall(r'<a href="(c\d+\.xhtml)">([^<]+)</a>', nav)
        seen: set[str] = set()
        for href, raw_title in entries:
            if href in seen:
                continue
            seen.add(href)
            title = html_lib.unescape(raw_title).strip()
            body = z.read(f"OEBPS/{href}").decode("utf-8", errors="ignore")
            diagrams = len(re.findall(r'images/d-[0-9a-f]{12}\.png', body))
            footnotes = len(re.findall(r'epub:type="footnote"', body))
            text_only = re.sub(r"<[^>]+>", " ", re.sub(r"<aside\b[\s\S]*?</aside>", " ", body))
            words = len(re.findall(r"\b\w+(?:['’-]\w+)*\b", html_lib.unescape(text_only)))
            part_m = re.match(r"^Part\s+([IVX]+)\s*[·:\-]", title)
            if part_m:
                entry = {"href": href, "title": title, "kind": "part", "words": words, "diagrams": diagrams, "footnotes": footnotes, "part": part_m.group(1)}
            elif not pages or (len(pages) <= 2 and chap_num == 0 and not any(p["kind"] == "part" for p in pages)):
                entry = {"href": href, "title": title, "kind": "front", "words": words, "diagrams": diagrams, "footnotes": footnotes}
            else:
                chap_num += 1
                entry = {"href": href, "title": title, "kind": "chapter", "words": words, "diagrams": diagrams, "footnotes": footnotes, "num": chap_num}
            pages.append(entry)
    return {"version": version_str, "pages": pages}


front = (BOOK / "book.md").read_text(encoding="utf-8").split("\n\n")
standfirst = next((p.strip().strip("*") for p in front if p.strip().startswith("*")), "")
with zipfile.ZipFile(epub) as z:
    nav = z.read("OEBPS/nav.xhtml").decode("utf-8")
chapters = list(dict.fromkeys(re.findall(r'<a href="(c\d+\.xhtml)">', nav)))

OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(epub, OUT / "nothing-up-my-sleeve.epub")
if (HERE / "cover.jpg").exists():
    shutil.copyfile(HERE / "cover.jpg", OUT / "cover.jpg")

diagrams_dir = OUT / "diagrams"
diagrams_dir.mkdir(exist_ok=True)
for old in diagrams_dir.glob("d-*.png"):
    old.unlink()
with zipfile.ZipFile(epub) as z:
    for name in z.namelist():
        if re.fullmatch(r"OEBPS/images/d-[0-9a-f]{12}\.png", name):
            (diagrams_dir / pathlib.PurePosixPath(name).name).write_bytes(z.read(name))

version = f"v{n}"
(OUT / "book.json").write_text(
    json.dumps(
        {
            "title": "Nothing Up",
            "byline": "Gemini, author · Justin Trollip, Head of Metaphors · 2026",
            "standfirst": standfirst,
            "version": version,
            "file": "/book/nothing-up-my-sleeve.epub",
            "cover": "/book/cover.jpg",
            "downloadName": epub.name,
            "bytes": epub.stat().st_size,
            "chapters": len(chapters),
            "published": datetime.date.today().isoformat(),
        },
        indent=2,
        ensure_ascii=False,
    )
    + "\n",
    encoding="utf-8",
)
(OUT / "book-catalogue.json").write_text(
    json.dumps(build_catalogue(epub, version), indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)
print(f"published {epub.name} ({epub.stat().st_size / 1e6:.1f} MB, {len(chapters)} pages) to {OUT}")
