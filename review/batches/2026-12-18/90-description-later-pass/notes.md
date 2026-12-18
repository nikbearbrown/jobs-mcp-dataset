# Batch 90: description later pass (labs half)

Base commit: `af3dcda3c5890276d9a80ac3f257e6ebd5125a30`. Proposer run 2026-12-18, 11:43–11:46 UTC (06:43–06:46 EST).

## Summary

- **Proposed: 5 lab lines**, all from the lab homepages: Ramanathan, BioTranslation (Joshi), Butovsky, Gerber and Laidlaw. No holds.
- Sources: 2 new `org-page-<id>-about` (BioTranslation, Butovsky). 3 reused exact-URL sources, listed in reused-sources.json. **All three reused reuse lines need widening** to allow a short paraphrased self-description:
  - `lab-loc-harvard-ramanathan-lab` (location only)
  - `lab-loc-mass-general-brigham-gerber-lab` (location only)
  - `lab-site-mass-general-brigham-laidlaw-lab` (host and location only)
- The four research-institute lines from the same target list are in the sibling folder 90b-research-institute-description-later-pass/. See "Why two folders" below.

## Judgement notes for the reviewer

- **Gerber and Laidlaw** come from mission statements (Gerber's is a quotation). The values keep only what each lab does or studies; improving care stays an aim.
- **Ramanathan:** the describing sentences sit in the homepage's opening paragraph after donation-button script text. The locator names them. The later paragraphs, which describe the lab head by name, are not used.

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
