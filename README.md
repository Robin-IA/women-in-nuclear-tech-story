# Women in Nuclear and Atomic Science

**A history of women in nuclear and atomic science, from the 1938 discovery
of nuclear fission through the Manhattan Project and into the Cold War-era
computing it grew into, told from sources held in the Internet Archive,
Open Library and, for biographical background, Wikipedia — with every
source labeled by where it is held.**

This explorer is a single repository, published via GitHub Pages from the
`main` branch, root folder — unlike its model, the
[Savannah River Plant explorer](https://github.com/Robin-IA/savannah-river-plant-explorer-dev),
which splits development and publishing across three repositories. That
split can be adopted here too if this project grows enough to need it.

**This is a scaffold, not a finished explorer.** Chapter 1 and five bio
pages are built and sourced; Chapters 2 and 3 are stubs. See
[content/roster.md](content/roster.md) for exactly what is built, what is
next, and what was checked and dropped.

## What it does

- **Home** (`index.html`): the chapters built so far and the women covered,
  each linking to her bio page.
- **Chapter pages** (`chapter-1.html`, more to come): the history, with a
  tag on every citation — see [content/citation-tags.md](content/citation-tags.md)
  for the full list, including **WP**, new to this explorer, for
  Wikipedia-sourced biographical background.
- **Bio pages** (`bios/<slug>.html`): one per woman covered, each linking
  her Wikidata entry and citing her Wikipedia article for background,
  alongside primary sources for anything specific to this story.
- **Sources** (`sources.html`): every citation in the built pages, pulled
  automatically from the Markdown.
- **About** (`about.html`): the project, its scope, and how it was built.

Not yet built: a Timeline page, a Glossary, a Search page, filterable
source tables with URL-persisted filters, and the ebook download — all
present in the Savannah River explorer this one is modeled on. See
`content/roster.md` for the planned chapter structure they would serve.

## The roster so far

Leona Woods, Chien-Shiung Wu, Lise Meitner (as context/contrast, not a
Manhattan Project participant), Grace Hopper and Jean Bartik. Every
inclusion, every drop, and why, is recorded in
[content/roster.md](content/roster.md).

## How it was built

### The research

Checked live against `archive.org/advancedsearch.php`, the `archive.org/metadata`
API, `openlibrary.org/search.json`, the Wikidata API and the Wikipedia REST
summary API on December 17, 2026 — see [content/sources.md](content/sources.md)
for the verification note on every source. **The Wayback Machine
(`web.archive.org`) was not reachable from the environment this research
pass ran in**, so no WB sources are cited yet; re-running those checks,
the way the Savannah River explorer's CDX checks were done, is the first
item for the next research pass.

A source counts as **DL** (Democracy's Library) only if its archive.org
identifier's metadata collection matches Democracy's Library's
`search_collection` scope expression; none of the sources found this pass
qualify, so none is tagged DL yet.

### The code

- `content/` is the source of truth: `story.md` (the chapters), `bios/*.md`
  (one file per woman, a small `Key: value` header followed by the body),
  `about.md`, `citation-tags.md`, `roster.md` and `sources.md`.
- `build/build.py` reads `content/` and writes `index.html`, `chapter-N.html`,
  `bios/*.html`, `sources.html`, `about.html`, `data/sources.json` and
  `data/passages.json`. It needs the `markdown` package
  (`pip install -r requirements.txt`).
- Citations are written inline as `([TAG: Label](url))` or `([TAG](url))`
  and parsed directly out of the Markdown — a simpler mechanism than the
  Savannah River explorer's reference-style links, adequate for a project
  this size; `data/sources.json` is built from the same parse, not from a
  separately curated source list.
- `style.css` is written by hand. No JavaScript yet — search, timeline
  filters and URL-persisted filters are not built.
- Published with GitHub Pages from the `main` branch, root folder.

To rebuild after editing anything in `content/`:

```bash
pip3 install -r requirements.txt
python3 build/build.py
```

To run it locally:

```bash
python3 -m http.server 8000
```

then open http://localhost:8000/.

### Who built it

Robin Fay, Project Manager, Digital Collections, Democracy's Library, with
[Claude Code](https://claude.com/claude-code), in December 2026. Robin
chose the subject and the sourcing discipline; Claude did the research,
drafted the story and wrote the code. Each commit names Claude as
co-author.

Feedback on the story? Email info@archive.org with the subject *Democracy's
Library Explorer*. Want to collaborate, report a bug, or ask a question
about the code? Open an issue here — Robin Fay maintains this repository.
Unsourced facts are kept out of the story; gaps are tracked as issues
labeled `source-gap`.
