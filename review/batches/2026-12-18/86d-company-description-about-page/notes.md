# Batch 86d: company descriptions from About pages and homepage paragraphs

Base commit: `16d4fe5349e54ea20f100ed1853c7f165fd836ca`. Proposer run 2026-12-18, 11:39–11:42 UTC (06:39–06:42 EST).

## Summary

- Targets: the 25 record ids in 86d-targets.json. All were still `not_researched` with a null description at this base.
- **Proposed: 17 lines.**
  - 11 come from a homepage paragraph and reuse the company's registered `startup-site-<id>` source (listed in reused-sources.json).
  - 6 come from a same-site About, About Us or Mission page and add new `org-page-<id>-about` sources.
  - No URL is cited twice.
- **Held: 8.**
  - 3 are script-only, with no About link: Anthology, Cleo, Dawn Industries.
  - 2 are slogan only: Highland Instruments, AIR Robotics (whose About link returns to the homepage).
  - 1 is about the team: Active Surfaces.
  - 1 has contact details only: Ascend Robotics.
  - 1 describes the medical problem, not the company: CranioSense.

## Reused sources

The 11 `startup-site-*` sources carry the reuse line "Company operating name and public homepage URL only; no source prose." The applier will need to widen each one, as in batches 86 and 86b, to allow a short paraphrased self-description from the homepage paragraph named in the locator.

## Method

The 87i method applied to companies. Homepages and About pages were fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. All 25 homepages and 13 About pages returned HTTP 200 with real content. Several pages contain the string "captcha". In each case it is a contact or newsletter form widget, not a challenge page. Every such page loaded its full content, so per your earlier ruling none is held for it.

Locators give the page, the paragraph's position among non-empty body paragraphs (script, style, nav, header and footer skipped), its first three words, and the nearest h1–h3 heading above it. Where two or three short paragraphs form one statement, the locator names the range: Cellino first to third, Bloomer Tech and Algorized first and second, Commonwealth Fusion second and third.

Values start with "A" or "An" and stay within 25 words. They have no promotion, people's names, years, funding, customer counts, or first or best claims. Aims stay aims. Regulatory status appears once, for Bloomer Tech, whose homepage states plainly that its device is investigational and limited by US law to investigational use.

Copy check: every value was compared strictly (hyphens split, "&" read as "and") with all paragraph text on its cited page, listing every shared run of 5 or more words. **No run of 5 or more words remains in any value.**

`python3 scripts/check_proposals.py` passes on proposals.jsonl.
