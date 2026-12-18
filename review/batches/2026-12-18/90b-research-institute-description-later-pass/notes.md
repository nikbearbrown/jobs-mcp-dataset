# Batch 90b: description later pass (research-institutes half)

Base commit: `af3dcda3c5890276d9a80ac3f257e6ebd5125a30`. Proposer run 2026-12-18, 11:43–11:46 UTC (06:43–06:46 EST).

## Summary

- **Proposed: 4 research-institute lines**: MassINC, MIT IWER, MIT Leadership Center and Northeastern SSEHRI. No holds.
- Sources: 3 new `org-page-<id>-about` (MassINC About Us, IWER About, SSEHRI About). 1 reused, listed in reused-sources.json: `org-page-mit-sloan-leadership-location`. Its reuse line ("Main location city and state only") **needs widening** to allow a short paraphrased self-description.
- MIT Leadership Center: the record's website_url (/welcome) redirects to the "our impact" page. That page is the one read and cited, and the redirect is noted in the locator and `ambiguity`.
- The five lab lines from the same target list are in 90-description-later-pass/.

## Judgement notes for the reviewer

- **MassINC:** the values draw on the About Us page's first two paragraphs. The divisions come from the first and "nonpartisan" and "Massachusetts" from the mission. The belief statement is left out.
- **SSEHRI:** the opening paragraph names the sponsoring colleges and is not used. The value restates the listed work areas (paragraphs 2–4) and names no host.

## Method (both halves)

The 87i method. Each page was fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. No page showed a bot check, and all returned HTTP 200. The pages are the ones named in the holds: the lab homepages from 87i and 87j, and for the institutes the About pages from 83g or the record's own website_url.

Locators give the page, the paragraph's position among non-empty body paragraphs (script, style, nav, header and footer skipped), its first three words, and the nearest h1–h3 heading above it. Where the describing sentence is not where the paragraph starts, or the value draws on a short run of paragraphs, the locator says so.

Values start with "A" or "An" and stay within 25 words. Slogans, promotion, mission rhetoric, sponsors, names and years are dropped, and aims stay aims. A host is named only where the page names one and it fits `host_organization_id`. Each line's `ambiguity` field says what was dropped and why that paragraph was chosen.

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its cited page, listing every shared run of 5 or more words. **No run of 5 or more words remains in any of the nine values.**

## Why two folders

`scripts/check_proposals.py` accepts only one record family per batch ("Use a nonempty batch for one revision, family and field."). The nine lines are therefore split:
- the five labs (record_family "lab") are in 90-description-later-pass/;
- the four research institutes (record_family "research_institute") are in 90b-research-institute-description-later-pass/.

Both halves use the same base commit and method, and both pass the checker.
