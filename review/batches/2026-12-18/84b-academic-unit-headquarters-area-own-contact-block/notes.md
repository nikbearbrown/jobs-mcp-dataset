# Batch 84b: academic-unit headquarters_area from the unit's own contact block (proposer notes)

This batch covers the 31 units that batch 84 held as "contact block on the unit's own page that does not name the unit": **30 proposed, 1 held (harvard-gsd)**. Base commit is `9e29b52`, the HEAD after batch 84 was applied. All 31 targets are still `not_researched`.

## Fetching

- Saved copies come from batch 84's run: `curl -L` with a generic Chrome User-Agent, 2026-12-18 05:13:28 to 05:16:25 EST, all HTTP 200.
- The work was done at about 05:31 EST, less than an hour later, so nothing was fetched again.
- Each line's `release_or_version` gives the fetch time and the HTML sha256 prefix.

## Rule

A unit was proposed only when all of the following hold:
- The block is on the unit's own site. That means the host or path of the record's `website_url`, not a parent school's or university's shared footer.
- The block reads as the unit's contact or location block.
- The page gives one municipality for the unit.

Locators quote only the city line, in the reviewer's override style.

## Points to check

- **bu-questrom and bu-sargent:** each block is the site's own footer, not a BU-wide one. BU sites each carry their own address (Arts & Sciences, Public Health and others differ).
  - The Questrom footer also appears on Questrom department pages. Those department records stay held: for a department it is a parent school's footer.
- **Harvard Chan (7 lines):** each "Location" block sits on the department's own path of hsph.harvard.edu, beside the department's own email, and gives that department's building or floor.
- **Northeastern College of Social Sciences and Humanities (CSSH) departments (5) and the college itself:** each footer contact block differs (building and room), so it is not the college template.
- **Northeastern College of Science departments (4):** the contact blocks are in the page body. News items mention other campuses (Oakland, Toronto), but none is given as the department's address.
- **Lines whose block does name the unit:** mit-economics and mit-math. Their locators say so.
- **mit-school-of-engineering:** the same block appears in the page body and the footer. A student Q&A mentions "Cambridge and Boston", which is not an address.
- **Held, harvard-gsd:** the only address is a Gund Hall building-hours block in the site's Resources menu, which is not a contact block, and its ZIP is mistyped. A GSD contact page would be better.

## Sources

- Every proposal cites its own new `org-page-<id>-home` entry: 30 unique URLs.
- None was already registered in `dataset/sources.json` at `9e29b52`, so `reused-sources.json` is `{}`.

Scratch: <scratch>/au-hq84/ (tools/gen84b.py, pages/, meta.tsv).
