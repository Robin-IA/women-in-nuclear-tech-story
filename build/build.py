#!/usr/bin/env python3
"""Build the explorer's pages from the Markdown in content/.

    python3 build/build.py

Reads content/story.md, content/bios/*.md and content/about.md, and writes
index.html, chapter-1.html (one page per chapter; sections are not yet split
onto their own pages), bios/<slug>.html, sources.html, about.html,
data/sources.json and data/passages.json.

Needs the `markdown` package (pip install markdown).
"""

import json
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

TITLE = "Women in Nuclear and Atomic Science"
DESCRIPTION = ("The story of women in nuclear and atomic science, from the "
               "1938 discovery of nuclear fission through the Manhattan "
               "Project and into the Cold War-era computing it grew into, "
               "told through sources held in the Internet Archive, Open "
               "Library and, for biographical background, Wikipedia.")
CHECKED = "December 17, 2026"
FEEDBACK = "mailto:info@archive.org?subject=Democracy%27s%20Library%20Explorer"

TAGS = {
    "DL": "Democracy's Library",
    "IA": "Internet Archive",
    "WB": "Wayback Machine",
    "OL": "Open Library",
    "TV": "TV News Archive (Internet Archive)",
    "WP": "Wikipedia",
    "EXT": "Held elsewhere",
}

CITE_RE = re.compile(r"\(\[(DL|IA|WB|OL|WP|TV|EXT)(?::\s*([^\]]+))?\]\(([^)]+)\)\)")


def extract_citations(text, page, section=""):
    """Every citation in `text`, as dicts for sources.json."""
    out = []
    for m in CITE_RE.finditer(text):
        tag, label, url = m.group(1), m.group(2) or "", m.group(3)
        out.append({"tag": tag, "label": label.strip(), "url": url,
                    "page": page, "section": section})
    return out


def cite_html(text):
    """Turn `([TAG: Label](url))` into a tagged, styled inline link."""
    def repl(m):
        tag, label, url = m.group(1), m.group(2) or "", m.group(3)
        title = (label.strip() or TAGS[tag]).replace("*", "").replace('"', "&quot;")
        return ('(<a class="cite tag-%s" href="%s" title="%s">%s</a>)'
                % (tag, url, title, tag))
    return CITE_RE.sub(repl, text)


def render_md(text):
    text = cite_html(text)
    return markdown.markdown(text, extensions=["tables"])


def page(title, body, active=""):
    nav_items = [("index.html", "Home"), ("chapter-1.html", "Chapter 1"),
                 ("sources.html", "Sources"), ("about.html", "About")]
    nav = "\n".join(
        '<a href="%s"%s>%s</a>' % (href, ' class="active"' if href == active else "", label)
        for href, label in nav_items
    )
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s — %s</title>
<meta name="description" content="%s">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="banner">
<div class="banner-inner">
<a href="index.html" class="site-title">%s</a>
<nav>%s</nav>
</div>
</header>
<main>
%s
</main>
<footer>
<p>Checked live %s. <a href="%s">Feedback?</a></p>
</footer>
</body>
</html>
""" % (title, TITLE, DESCRIPTION, TITLE, nav, body, CHECKED, FEEDBACK)


def parse_story(path):
    """Split story.md into chapters of sections; return (intro_html, chapters)."""
    text = path.read_text(encoding="utf-8")
    # Drop the title line and the "How to read the sources" preamble block;
    # keep everything from the first "## Chapter" heading onward.
    chapters = []
    chunks = re.split(r"\n(?=## Chapter )", text)
    intro = chunks[0]
    for chunk in chunks[1:]:
        m = re.match(r"## (Chapter \d+\. .*)\n", chunk)
        title = m.group(1) if m else "Chapter"
        num = re.search(r"Chapter (\d+)", title).group(1)
        body = chunk[m.end():] if m else chunk
        sections = re.split(r"\n(?=### )", body)
        secs = []
        for s in sections:
            sm = re.match(r"### (.*)\n", s)
            if sm:
                secs.append((sm.group(1), s[sm.end():].strip()))
            elif s.strip():
                secs.append((None, s.strip()))
        chapters.append({"num": num, "title": title, "sections": secs})
    return intro, chapters


def parse_bio(path):
    text = path.read_text(encoding="utf-8")
    head, _, body = text.partition("\n\n")
    fields = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip().lower()] = v.strip()
    return fields, body.strip()


def main():
    intro_md, chapters = parse_story(CONTENT / "story.md")
    about_md = (CONTENT / "about.md").read_text(encoding="utf-8")
    tags_md = (CONTENT / "citation-tags.md").read_text(encoding="utf-8")

    bio_files = sorted((CONTENT / "bios").glob("*.md"))
    bios = []
    for bf in bio_files:
        fields, body = parse_bio(bf)
        bios.append({"slug": bf.stem, "fields": fields, "body": body})

    all_citations = extract_citations(intro_md, "index")
    for ch in chapters:
        for title, body in ch["sections"]:
            all_citations += extract_citations(body, "chapter-%s.html" % ch["num"], title or "")
    for b in bios:
        all_citations += extract_citations(b["body"], "bios/%s.html" % b["slug"], b["fields"].get("name", ""))

    # ---- index.html ----
    chapter_list = "\n".join(
        '<li><a href="chapter-%s.html">%s</a></li>' % (ch["num"], ch["title"])
        for ch in chapters
    )
    bio_list = "\n".join(
        '<li><a href="bios/%s.html">%s</a> <span class="dates">%s</span></li>'
        % (b["slug"], b["fields"].get("name", b["slug"]), b["fields"].get("dates", ""))
        for b in bios
    )
    index_body = """
<h1>%s</h1>
%s
<h2>Chapters</h2>
<ul class="chapter-list">
%s
</ul>
<h2>Women covered</h2>
<ul class="bio-list">
%s
</ul>
""" % (TITLE, render_md(intro_md.split("---", 1)[-1] if "---" in intro_md else ""), chapter_list, bio_list)
    (ROOT / "index.html").write_text(page("Home", index_body, "index.html"), encoding="utf-8")

    # ---- chapter pages ----
    for ch in chapters:
        secs_html = ""
        for title, body in ch["sections"]:
            if title:
                secs_html += "<h3>%s</h3>\n" % title
            secs_html += render_md(body) + "\n"
        body_html = "<h1>%s</h1>\n%s" % (ch["title"], secs_html)
        fname = "chapter-%s.html" % ch["num"]
        (ROOT / fname).write_text(page(ch["title"], body_html, fname), encoding="utf-8")

    # ---- bio pages ----
    (ROOT / "bios").mkdir(exist_ok=True)
    for b in bios:
        f = b["fields"]
        qid_link = ('<p class="wikidata"><a href="https://www.wikidata.org/wiki/%s">%s on Wikidata</a></p>'
                    % (f.get("qid", ""), f.get("qid", ""))) if f.get("qid") else ""
        body_html = """
<h1>%s</h1>
<p class="bio-dates">%s</p>
%s
%s
""" % (f.get("name", b["slug"]), f.get("dates", ""), qid_link, render_md(b["body"]))
        (ROOT / "bios" / (b["slug"] + ".html")).write_text(
            page(f.get("name", b["slug"]), body_html, ""), encoding="utf-8")

    # ---- sources.html ----
    rows = "\n".join(
        '<tr><td><a class="cite tag-%s" href="%s">%s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (c["tag"], c["url"], c["tag"], c["label"], c["section"], c["page"])
        for c in all_citations
    )
    sources_body = """
<h1>Sources</h1>
%s
<table class="sources-table">
<thead><tr><th>Tag</th><th>Label</th><th>Section</th><th>Page</th></tr></thead>
<tbody>
%s
</tbody>
</table>
""" % (render_md(tags_md), rows)
    (ROOT / "sources.html").write_text(page("Sources", sources_body, "sources.html"), encoding="utf-8")

    # ---- about.html ----
    (ROOT / "about.html").write_text(page("About", render_md(about_md), "about.html"), encoding="utf-8")

    # ---- data/*.json ----
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "sources.json").write_text(json.dumps(all_citations, indent=2), encoding="utf-8")

    passages = []
    for ch in chapters:
        for title, body in ch["sections"]:
            passages.append({"page": "chapter-%s.html" % ch["num"], "chapter": ch["title"],
                              "section": title, "text": re.sub(r"\s+", " ", CITE_RE.sub("", body)).strip()})
    for b in bios:
        passages.append({"page": "bios/%s.html" % b["slug"], "chapter": "Bio",
                          "section": b["fields"].get("name", b["slug"]),
                          "text": re.sub(r"\s+", " ", CITE_RE.sub("", b["body"])).strip()})
    (ROOT / "data" / "passages.json").write_text(json.dumps(passages, indent=2), encoding="utf-8")

    print("Built: index.html, %d chapter page(s), %d bio page(s), sources.html, about.html, data/*.json"
          % (len(chapters), len(bios)))


if __name__ == "__main__":
    main()
