# Batch 83f: research-institute descriptions from About pages, pass 2

Base commit: `d4e9d3de56aaeb55bf47e2c5a9c255715b79cad0`. Proposer run 2026-12-18, 11:35–11:38 UTC (06:35–06:38 EST).

## Summary

- Targets: the 35 record ids in 83f-targets.json. All were still `not_researched` with a null description at this base.
- **Proposed: 21 lines**, each from one paragraph of the institute's own same-site About or Mission page, reached from its homepage. 20 new `org-page-<id>-about` sources, plus 1 reused (see below). No URL is cited twice.
- **Held: 14.**
  - 6 have an About link that goes only to the parent organization's About page: five Brandeis centers and the Boston Fed's NEPPC.
  - 3 have no same-site About, Overview or Mission link: Corcoran, Wealth and Philanthropy, HMS Primary Care.
  - 2 are script-only: BU CEID (counter labels only) and HMNI (copyright line only).
  - 1 opens with a mission slogan: BU CReM.
  - 1 is promotion: HBS BiGS.
  - 1 has only a director's welcome: Clough.

## Reused source

`org-page-harvard-gsd-cgbc-about` (https://harvardcgbc.org/about/) is already registered. Its reuse line now reads "Host-organization statement only; no other page text." It needs widening to cover a short paraphrased self-description, for example: "Name, link and a short paraphrased self-description (About page opening paragraph) only; no other page text." Every new source's reuse line names the page and paragraph used.

## Method

The 83d method with the 87i locator and copy-check refinements. Homepages and About pages were fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. No page showed a bot check. All 35 homepages and every About page used returned HTTP 200. The Brandeis Crown Center Mission page was re-fetched on its own after a duplicate parallel fetch, and its log line was replaced.

Locators give the page, the paragraph's position among non-empty body paragraphs (script, style, nav, header and footer skipped), its first three words, and the nearest h1–h3 heading above it.

Values start with "A" or "An" and stay within 25 words. They have no promotion, people's names or years, and mission paragraphs are kept as aims. A host is named only where the page names one, and each fits `host_organization_id` (boston-college, boston-university, harvard-university, brandeis-university).

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its page, listing every shared run of 5 or more words. The only runs left are proper names, each noted in `ambiguity`:
- Department of Earth and Environmental Sciences (Weston Observatory)
- Lynch School of Education and Human Development (Center for Child and Family Policy)
- Harvard Graduate School of Design (CGBC)

## For the reviewer

- Rappaport and the Center on Aging and Work are mission paragraphs, kept as aims. Judge whether either reads as a slogan.
- BU CTSI's paragraph is thin: tools, services and resources for clinical investigators. BU BDC and BU Photonics use promotional paragraphs with the promotion removed.

`python3 scripts/check_proposals.py` passes on proposals.jsonl.
