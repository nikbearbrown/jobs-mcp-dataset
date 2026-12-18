# Batch 89f: academic-unit descriptions from unit About pages, pass 3

Base commit: `724295fde7690c8957a84d2bdadc9908a6790ca8`. Proposer run 2026-12-18, 11:32–11:35 UTC (06:32–06:35 EST).

## Summary

- Targets: the 37 record ids in 89f-targets.json. All were still `not_researched` with a null description at this base.
- **Proposed: 13 lines**, each from one paragraph of the unit's own same-site About page, reached from its homepage. 13 new `org-page-<id>-about` sources; none reused (no exact-URL registered source existed).
- **Held: 24.**
  - 19 link only to the parent school's About page: six Harvard SEAS departments (SEAS About), five Northeastern College of Science departments (COS About), five Tufts engineering departments (School of Engineering About), Tufts PHCM (School of Medicine About), and Northeastern pharmaceutical sciences and physical therapy (Bouvé About).
  - 3 have no About, Overview or Mission link on the homepage: Khoury, D'Amore-McKim and Tufts vet clinical programs.
  - 2 are held as promotion: the Northeastern College of Engineering and School of Public Policy and Urban Affairs About pages.

## Method

The 83d and 87i method applied to academic units. Homepages and About pages were fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. No page showed a bot check. All 37 homepages and the 15 About pages fetched returned HTTP 200.

Locators follow the 87i style: page, the paragraph's position among non-empty body paragraphs (script, style, nav, header and footer skipped), its first three words, and the nearest h1–h3 heading above it.

Values start with "A" or "An", stay within 25 words, and give the kind of unit, what it teaches or studies, and a parent only where the page names it. They have no rankings, counts, years, people's names or promotion. Where the opening paragraph was promotional, a later factual paragraph is used and named in the locator; each such case is noted in `ambiguity`.

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its page, listing every shared run of 5 or more words. The only one left is the unit's own name, School of Humanities, Arts and Social Sciences (MIT SHASS), noted in `ambiguity`.

No page text is pasted in these files beyond three-word paragraph anchors and headings in locators. No URL is cited twice.

`python3 scripts/check_proposals.py` passes on proposals.jsonl.

## Unit kind

The records list mit-sts and the three MIT Sloan groups (IT, TIES, WOS) as `unit_kind` "department". The values follow each page's own word for itself: "program" for STS (whose page also says "department") and "group" for the Sloan units. The reviewer may prefer the record's word.
