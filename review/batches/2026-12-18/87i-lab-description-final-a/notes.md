# Batch 87i: lab descriptions, final pass A

Base commit: `1105c35a1b163b5b5c8810ac561d49dbff913bb8`. Proposer run 2026-12-18, 11:24–11:36 UTC (06:24–06:36 EST).

## Summary

- Targets: the 36 record ids in 87i-targets.json. All were still `not_researched` with a null description at this base.
- **Proposed: 34 lines.** 31 come from a homepage paragraph (new `org-page-<id>-home` sources) and 3 from a same-site About or Research page (new `org-page-<id>-about` sources). 29 new sources; 5 reused.
- **Held: 2** (Shivdasani and Ramanathan; reasons in held.json).

## Method

The 87e method, plus homepage paragraphs as allowed for this batch. Homepages and linked pages were fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. No page showed a bot check.

Locators: each names the page, the paragraph's position among the non-empty body paragraphs (script, style, nav, header and footer skipped), the paragraph's first three words, and the nearest h1–h3 heading above it when there is one. No locator claims that a paragraph has no heading.

Values start with "A" or "An", stay within 25 words, name no people, carry no promotion or years, and keep aims as aims. A host is named only where the cited paragraph names it, and none contradicts `host_organization_id`.

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its cited page, listing every shared run of 5 or more words, not only the longest. The only runs over 4 words are proper names or subject terms, each noted in `ambiguity`: Department of Cancer Immunology and Virology (Marasco) and hormone receptor positive breast cancer (Jeselsohn).

Lessons from 87e applied: all runs are checked, not just the longest; no claims beyond the paragraph; host-free wording where the page names a place only for the lab head; locators name the paragraph actually used.

No page text is pasted in these files beyond three-word paragraph anchors and headings in locators. No URL is cited twice.

`python3 scripts/check_proposals.py` passes on proposals.jsonl.

## Reused sources

Five homepages are already registered at the exact URL, so they are reused and listed in reused-sources.json rather than added: two `lab-loc-*` (Danial, Franklin) and three `lab-site-*` (Blair BE-Lab, A2J Lab, People Lab). Their current reuse lines cover location or host only. The applier will need to widen each one to allow a short paraphrased self-description, as it did for `startup-site-*` sources.
