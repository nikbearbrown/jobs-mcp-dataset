# Batch 31d review: lab `subtype_details.host_organization_id` from the labs' own pages

**Verdict: all 7 lines accepted.** All 7 reused sources need their reuse line widened before applying; the exact texts are below. Of the 2 holds, allegretti's is right. digital-reskilling's is too cautious: the page's own description tag says the lab is "at HBS", so the lab can be proposed with host harvard-university (details below).

## Checks
- **Fetching.** I re-fetched the 7 cited pages with curl and a generic browser User-Agent, between 11:41:42 and 11:41:47 UTC on 2026-12-18. All returned HTTP 200, with no redirect and no bot check. I used no browser and sent no contact headers. I also fetched the two held labs' pages at 11:41:48 UTC, and the Allegretti Contact page at 11:42:52 UTC.
- **Same page.** Each cited URL is the record's own website_url, or that site's About page in the SPL case.
- **Quoted phrases.** Every quoted phrase is in the page text or the page title. Word counts are 2 to 8, so all are within the 8-word limit. Quotes were matched after normalizing curly quotes.
- **Host basis.** Each host comes from a statement about the lab or from the lab's own header, never only from the head's appointment. The per-line reason lists the other institutions seen and why they don't compete.
- **Record state.**
  - At base 16d4fe5, each target field is null with status `not_researched`, and each host record exists.
  - HEAD has since moved to c98c84d, through 308752d and c98c84d (both research-institute descriptions).
  - Those commits touched none of the 9 lab records, held or proposed, and none of the 7 reused sources. The fields are still null and `not_researched` at c98c84d.
  - `check_proposals.py` passes.

## Hospital plus HMS: Miyamoto and LSDH (and Brain Modulation's meta tag)
Batch 31's review-notes ("Convention check") say hospital labs record the hospital even when Harvard Medical School is also named. Kozberg ("at MGH and HMS"), Shin, Van Galen, Mentzer and Tokuda were all recorded that way. HMS in these headers is the faculty's academic affiliation, not a second home for the lab. So "hospital + HMS" is **not** two homes. Both lines record MGH correctly. Miyamoto's page also gives the PI's contact as MGH, at its Charlestown campus.

That differs from the batch 31 Neural Prosthetic case. There, the "Home Institutions" block listed a second, separate institution (the Boston VA), and the line was held as joint.

## Fishman
The basis is stronger than the page title and footer alone:
- The lab's own Contact Information block places it in the Sherman Fairchild building.
- The same page's "Where We Are" list labels that building "Harvard University Bauer-Sherman Fairchild Complex".
- HSCRB is "a joint department between Harvard Faculty of Arts and Sciences and Harvard Medical School", and both are Harvard.

This matches batch 31's SCRB Whited acceptance and its Rubin lead. MGH and the other hospitals appear only in the department-wide locations list and in the PI's biography.

Optional tighter locator, with each quote 8 words or fewer and no street or room:

`Lab page titled "Fishman Lab | HSCRB"; its contact block names the Sherman Fairchild building, which the page's footer labels "Harvard University Bauer-Sherman Fairchild Complex"`

## Holds
- **allegretti: hold is right.** Both the homepage and its description tag name Brigham and Women's Hospital only as Dr. Allegretti's workplace ("a gastroenterologist at the Brigham & Women's Hospital"). The lab's Contact page gives a suburban suite address and names no institution. No sentence or header names the lab's home.
- **digital-reskilling: hold is too cautious.** The page's own description tag (`name="description"` and `og:description`) begins "The Digital Reskilling Lab at HBS researches …". That is a statement about the lab naming its home, not site chrome. The page is also one of the Labs on the HBS AI Institute site. Under batch 31's convention, a Harvard school's lab records `harvard-university`; the narrower `harvard-hbs` can come later. A follow-up line could use:
  - value: `harvard-university`
  - source: the registered `org-home-harvard-digital-reskilling-lab`, at https://aiinstitute.hbs.edu/digital-reskilling. That URL redirects once, adding a trailing slash.
  - locator: `Page description tag: "The Digital Reskilling Lab at HBS"`
  - widened reuse: `Name, link, a short paraphrased self-description (page meta description), and the host affiliation that tag states, restated as an organization ID, only; no other page text.`

## Widened reuse lines (exact text; each keeps what it already allows)
- `org-page-mass-general-brigham-surgical-planning-laboratory-spl-about`:
  `Name, link, a short paraphrased self-description (About page opening paragraph), and the host affiliation that paragraph states, restated as an organization ID, only; no other page text.`
- `org-page-mass-general-brigham-elia-lab-home`:
  `Name, link, a short paraphrased self-description (homepage opening paragraph), and the host affiliation that paragraph states, restated as an organization ID, only; no other page text.`
- `lab-loc-mass-general-brigham-miyamoto-lab`:
  `Lab location city and state, a short paraphrased self-description (homepage first full paragraph), and the host affiliation from the affiliation line under the lab's name, restated as an organization ID, only; no street address, room, phone or other page text.`
- `lab-loc-harvard-university-whipple-lab`:
  `Lab location city and state, a short paraphrased self-description (page meta description), and the host affiliation stated in the meta description and the homepage research statement, restated as an organization ID, only; no street address, room, phone or other page text.`
- `org-home-mass-general-brigham-brain-modulation-lab`:
  `Name, link, a short paraphrased self-description (page meta description), and the host affiliation from the homepage about paragraph and page title, restated as an organization ID, only; no other page text.`
- `lab-loc-harvard-fishman-lab`:
  `Lab location city and state, a short paraphrased self-description (page meta description), and the host affiliation from the page title, the lab's contact block and the department footer, restated as an organization ID, only; no street address, room, phone or other page text.`
- `lab-loc-mass-general-brigham-laboratory-for-sleep-and-digita` (full id as in reused-sources.json):
  `Lab location city and state, a short paraphrased self-description (page meta description), and the host affiliation from the site header above the lab's name, restated as an organization ID, only; no street address, room, phone or other page text.`

## Scratch
All files are under <scratch>/reviewer-31d/:
- pages/: the 7 cited pages, with meta.tsv
- held/: the 2 held labs' pages
- contact/: the Allegretti Contact page
