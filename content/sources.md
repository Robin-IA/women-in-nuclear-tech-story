# Sources

Verification notes for every source cited in `story.md` and `bios/`. Checked
live against archive.org, Open Library and Wikipedia/Wikidata on
2026-12-17, from an environment that could not reach `web.archive.org` (see
`roster.md`) — no Wayback captures are cited yet.

A source counts as **DL** only if its archive.org identifier's metadata
carries a `collection` matching Democracy's Library's `search_collection`
scope expression; none of the items below qualify, so none is tagged DL this
pass (they are tagged IA instead, consistent with the Savannah River
explorer's conservative rule of not guessing DL membership).

## Chapter 1

| Tag | Identifier / URL | What it is | Verification |
|---|---|---|---|
| IA | `uraniumpeople0000libb_n1u9` | Leona Woods Marshall Libby, *The Uranium People* (1979), her own memoir | `archive.org/metadata/uraniumpeople0000libb_n1u9` confirms title, author and controlled-digital-lending collection (`internetarchivebooks`, `inlibrary`); full text not yet read (requires borrowing) |
| IA | `chienshiungwu0000stra` | *Chien-Shiung Wu* (2017), biography | confirmed via metadata API: collection `internetarchivebooks, inlibrary, printdisabled` |
| IA | `chienshiungwupio0000hamm` | *Chien-shiung Wu: Pioneering Nuclear Physicist* (2010), biography | confirmed via metadata API, same collection pattern |
| WP | `en.wikipedia.org/wiki/Lise_Meitner` | Lise Meitner's Wikipedia article | fetched via REST summary API; substantive (788+ character extract on related figures, confirmed non-stub) |
| WP | `en.wikipedia.org/wiki/Leona_Woods` | Leona Woods's Wikipedia article | fetched via REST summary API; exists, short but non-empty |
| WP | `en.wikipedia.org/wiki/Chien-Shiung_Wu` | Chien-Shiung Wu's Wikipedia article | fetched via REST summary API; substantive |

## Found but not yet used (candidates for Chapters 2–3 / bio pages)

| Tag | Identifier | What it is |
|---|---|---|
| IA | `nuclearphysicist0000bodd_v6l2` | *Nuclear Physicist Chien-Shiung Wu* — juvenile biography |
| IA | `particularpassio00gilbrich` | *Particular Passions: Talks with Women Who Have Shaped Our Times* (1981) — check for a Wu interview |
| TV | `CSPAN3_20150630_000000_Women_of_the_Manhattan_Project` and related C-SPAN3 broadcasts | "Women of the Manhattan Project" panel discussion, several airings, 2015 |
| IA | `gracehopperinven0000beye` | Kurt Beyer, *Grace Hopper and the Invention of the Information Age* (2009/2012 editions) |
| IA | `computerscientis0000reed` | *Computer Scientist Jean Bartik* (2016) |
| IA | `womenwholaunched0000calk` | *Women Who Launched the Computer Age* (2016) — covers the ENIAC programmers collectively |

## Open items

- No WB (Wayback) sources yet — `web.archive.org` was unreachable from this
  research environment. Re-run CDX checks (as the Savannah River explorer
  did) once that access is available, especially for Atomic Heritage
  Foundation / Voices of the Manhattan Project oral history pages, which are
  likely to carry first-person material for Woods and Wu.
- Full text of the memoirs/biographies above has not been read yet (they are
  controlled-digital-lending books); current citations support only the
  catalog-level facts stated in `story.md`, not page-specific claims.
