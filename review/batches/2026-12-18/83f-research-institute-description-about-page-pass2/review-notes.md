# Review notes: batch 83f, research-institute `description` from About and Mission pages, pass 2

Independent review, 2026-12-18.

- **Base:** `d4e9d3d`. **HEAD:** `16d4fe5`.
- The commits since the base touch none of the 21 target records.

## Summary

- **Accepted: 19.** Two need a required locator override: CGBC and BDC.
- **Rejected: 1.** Rappaport is close to a slogan. An exact replacement is below.
- **Conflict: 1.** For bc-early-childhood-policy the value is right for the page, but the record's name does not match the unit the page describes.
- **Blocked: none.** All 21 pages returned HTTP 200 with no redirect and no challenge page. The 9 BU pages' "recaptcha" match is a script-loader regex, not a gate.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method and state

1. **Fetch.** I fetched each cited page once with curl at about 2 a second, with a generic browser User-Agent; there was no browser use and no sec.gov.
2. **Parsing.** I parsed each page with `python3 -I` in my own scratch folder.
3. **Locators.** I checked each paragraph by its first three words, its position among `p` elements, and the nearest h1–h3 heading. All 21 match on all three points.
   - Schiller, Boisi, Mechanobiology and Child and Family Policy each have an anchor that matches two paragraphs. The position settles which.
4. **Copying check.** I took every shared word run of 5 or more words against the whole page. There are only three, all proper names:
   - "Department of Earth and Environmental Sciences" (Weston).
   - "Lynch School of Education and Human Development" (Child and Family Policy).
   - "Harvard Graduate School of Design" (CGBC).
5. **Field state at HEAD.** All 21 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
6. **Sources.**
   - None of the 20 new source IDs or URLs is registered.
   - The reused source `org-page-harvard-gsd-cgbc-about` is registered at the cited URL.
7. **Shape.** `scripts/check_proposals.py` reports "21 candidate lines pass format checks".
8. **Hosts.** Every host named (Boston College, its departments and schools, Harvard Law School, Harvard Kennedy School, Harvard GSD, Boston University) fits `host_organization_id`.
9. **People and years.** No value names a person or carries a year.

## The coordinator's questions

### Mission paragraphs: are they slogans?

- **Center on Aging and Work: not a slogan. Accepted.**
  - The real slogan is p1 ("To make longer life a better life"), and it was correctly skipped.
  - p2 names a concrete subject: opportunity, choice and quality of paid and unpaid work across the lifespan, with a focus on older adults.
  - It also names a method: research, plus translating research into practice.
- **Rappaport: close to a slogan. Rejected.**
  - p1 is only the mission line: to inspire, sustain and improve leadership in state and local law and public policy. The value says nothing about what the center does.
  - p2 does say it: a lecture series, a fellowship program, and visiting senior fellows and professors.
  - Exact replacement: **"A Boston College Law School center that aims to strengthen state and local leadership in public policy and law through lectures, fellowships and visiting scholars."** No copied run is over 4 words except the school name.
  - Locator for the replacement: `About page, first two paragraphs of body text, beginning "The mission of" and "We accomplish this" (under the heading "About")`
  - Reuse for `org-page-bc-rappaport-about`: "Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text."

### CTSI: thin, but accepted

The paragraph says what the institute does and for whom: it provides clinical investigators with tools, services and resources. "To help turn their discoveries into impact" keeps the vague part as a purpose.

Optional tighter wording: "An institute that provides clinical investigators with tools, services and resources for carrying their discoveries forward."

### BDC and Photonics: nothing overstated remains

- **Photonics.** "Scholarly pioneers", "groundbreaking" and "unique international resource" are all gone. The value lists only research areas. Accepted.
- **BDC.** "Positioned to lead this revolution", "international leadership" and "pioneering" are gone.
  - But the clause "aimed at new biomedical technologies" comes from p1 (bringing research areas together to generate ideas and biomedical technologies). The locator names only p2.
  - Accepted with a locator override and a reuse fix (below).

## Required locator overrides (apply with `--locator-override`)

```json
{"harvard-gsd-cgbc": "About page, opening paragraph of body text (under the heading \"About\")",
 "bu-bdc": "About page, first two paragraphs of body text, beginning \"The Biological Design\" and \"Spanning synthetic biology\" (under the heading \"About\")"}
```

- **CGBC.** The proposed anchor, "Located at 20", quotes the start of the center's street address, which our rules forbid copying into the dataset. Position and heading already settle the paragraph, so the override drops the anchor.
- **BDC.** The value uses both paragraphs.

## Reuse lines

### Reused source (direct edit to `dataset/sources.json`)

| Source ID | New `reuse` |
|---|---|
| org-page-harvard-gsd-cgbc-about | Host-organization statement and a short paraphrased self-description (About page opening paragraph) only; no street address or other page text. |

### New sources

| Source ID | Exact `reuse` |
|---|---|
| org-page-bu-bdc-about | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |
| org-page-bc-rappaport-about (with the replacement) | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |

The other new reuse lines name the page and paragraph actually used, and are right as written.

## Conflict: bc-early-childhood-policy

- **The value is accurate for the page.** The page describes the Center for Child and Family Policy, a joint effort of the Lynch School and the School of Social Work.
- **The record identity does not match.**
  - The record's `display_name` is "Institute of Early Childhood Policy", taken from `targets.csv`.
  - Its `website_url` is the Center for Child and Family Policy page.
  - That page never uses the record's name. "Early childhood" appears only in BC's membership of a national early childhood policy consortium, and in a program title.
- **What is needed first:** settle the record's identity. Either rename the record to the Center for Child and Family Policy, or fix its URL.
  - If renamed, keep the old name as a `search_variant`, or as a `former_name` only if a source shows a renaming.
- **After that,** the proposed value can be applied as written.

## Other notes

- **CISE.** The value uses the mission paragraph (p3). p1 is factual: CISE is a BU College of Engineering center within the Hariri federation. Leaving p1 out drops the host statement but contradicts nothing.
- **Skipped opening paragraphs.** In ISR, Neurophotonics and CFD, the skipped paragraphs are promotional or general context. Skipping them does not change what the unit is.
- **Weston Observatory.** The record's `website_url` path says `mcas` and the cited page says `morrissey`. Both are on `www.bc.edu`, and the page is the observatory's own.

## Not checked or changed

- **The 14 held lines:** not reviewed.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`, with no street address or personal name.
- **Scratch folder:** `<scratch>/reviewer-83f`.
