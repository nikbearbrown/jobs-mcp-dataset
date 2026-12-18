# Batch 87l: lab descriptions from a homepage paragraph

Base commit: `0c7336d20e5e9b5abf61d0280ae4bf9d4f30c5f1`. Proposer run 2026-12-18, 11:48–11:51 UTC (06:48–06:51 EST).

## Summary

- Targets: the 19 record ids in 87l-targets.json. All were still `not_researched` with a null description at this base.
- **Proposed: 15 lines**, each from a describing paragraph in the body of the record's website_url, even when it is not the first paragraph.
- **Sources:**
  - 6 reuse the registered exact-URL source, listed in reused-sources.json. **All six reuse lines need widening** to allow a short paraphrased self-description. They are five `lab-loc-*` sources (location only): Rubenstein, Burns, Camargo, Richard Liu and Albers. The sixth is `lab-site-harvard-university-park-research-group` (host and location only).
  - 9 have no registered source and get a new `org-page-<id>-home` entry.
  - No URL is cited twice.
- **Held: 4.**
  - Script-only: Kahn and Jennifer Brown (no readable paragraph).
  - Template text: Beroukhim (truncated teasers run together with "more info" link text).
  - Slogan only: Allan (a one-line tagline about transplantation).

## Notes for the reviewer

- **Blacklow:** the website_url is the lab head's Harvard Medical School faculty profile page. Its opening paragraph describes the laboratory's work in the first person, and only that paragraph is used. The rest of the page is biography. Hold it if a profile page should count as "only describes the head".
- **Richard Liu:** the website_url is the group's About page (/about-1), and the locator says so. Only the field, the stated aims and the techniques are used. The recruiting and promotional wording and the single-project examples are not.
- **Agarwal:** the value draws on the fourth paragraph (the approach) and the fifth to seventh (the current topics). The locator names the range.
- **Lex:** the funded database project is left out, so the value keeps the lab's overall question rather than one project.

## Method

The 87i method applied to the homepage body. Each website_url was fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. All 19 returned HTTP 200, and none showed a bot check.

Locators give the page, the paragraph's position among non-empty body paragraphs (script, style, nav, header and footer skipped), its first three words, and the nearest h1–h3 heading above it.

Values start with "A" or "An" and stay within 25 words. They have no promotion, people's names or years, and aims stay aims. No host is named, because none of the cited paragraphs names one that the value needed.

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its page, listing every shared run of 5 or more words. **No run of 5 or more words remains in any value.** Lex and Rubenstein were reworded after the first check flagged runs.

`python3 scripts/check_proposals.py` passes on proposals.jsonl.
