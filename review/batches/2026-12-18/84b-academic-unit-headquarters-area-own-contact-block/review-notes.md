# Review notes: batch 84b, academic-unit headquarters_area from the unit's own contact block

Reviewer: independent reviewer, 2026-12-18 (EST). I fetched every cited page myself; I did not use the proposer's saved copies. held.json (1 line, harvard-gsd) was read but not re-checked against the page.

## Summary

**30 accepted, 0 needs_more_evidence, 0 rejected, 0 conflict.**

- Every cited page loaded HTTP 200 at the cited URL, with no redirect and no bot check. The quoted city line appears on every page.
- No unit has a second city: every other city on these pages is in a news item, an event or a menu link.
- Every target field is all-null, with no evidence and `not_researched`, at HEAD 974c6c9 (base 9e29b52).
  - HEAD moved to ba8bc45 during the review, through one research-institute description commit. I re-ran the checks there. No academic-unit record changed, and no URL or new id is now in dataset/sources.json.
- Every URL is unregistered, registered once in new-sources.json and cited by one line only. All 30 reuse lines read "Name, link, and the unit's city and state only; no street address, room, other page text or contact details."
- No batch file has a street, room number, ZIP, phone number, email address or person's name (checked by script).

**Before applying:** apply the 14 locator overrides in section 5. Those locators quote a block heading ("Location", "Our Contacts", "Contact", "Contact Us") as well as the city line. The other 16 locators already quote only the city line.

## 1. Method

- **Fetching:** `curl -L` GET with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language` headers, with no contact details. One page at a time, 0.6 s apart. No browser and no sec.gov.
- **Main run:** the 30 cited URLs, 05:32:50 to 05:33:13 EST, all HTTP 200.
- **Redirect checks:** at 05:33:14 to 05:33:20 EST I fetched the 7 record `website_url`s that lack the trailing slash (bu-questrom and six Northeastern units). Each redirects in one same-site hop to the cited URL.
- **Comparison page:** the Harvard Chan home page at 05:33:20 EST, to compare its footer with the department pages. Two guessed comparison URLs (a Questrom departments page and an HLS contact page) returned 404 and are not used as evidence.
- **Reading:** the same stdlib HTMLParser and regex tools as batch 84. For each page I read the cited block, every other "City, ST" on the page, and campus words.
- **Is the block the unit's own?** To decide this I compared the street, building and room against:
  - the sibling units in this batch;
  - the batch 84 pages already fetched (BU schools, HMS departments);
  - the parent's own address.
- **Scratch files:** <scratch>/reviewer-84b/ (pages/, redirects/, tools/, overrides.json).

## 2. Counts

| city | lines |
|---|---|
| Boston | 23 (BU 3, HMS 3, Harvard Chan 7, Northeastern 10) |
| Cambridge | 7 (Harvard EPS, HLS; MIT Biology, Economics, History, Mathematics, School of Engineering) |

All with region "Massachusetts" and country_code "US".

## 3. Whose block is it? (the points the coordinator asked about)

**bu-questrom and bu-sargent: accepted, Boston.**
- **Questrom:** the footer names the school's own building. That is not a BU-wide address. BU school sites each carry their own address: Arts & Sciences, Engineering, Public Health and Wheelock all differ (batch 84 pages).
- **Sargent:** the footer reads only "Boston University" plus an address. That address is the college's own building, not BU's central address, so it is the Sargent site's footer, not a BU-wide one. It is the weaker of the two BU lines, but it passes the batch 84 rule: the unit's own block on its own site.
- On the Questrom page, Charlotte, North Carolina is a student convention in a news story.

**bu-vim: accepted.** A one-line "Contact:" entry on the department's own page, with a department-specific mail code.

**Harvard Chan (7): accepted, Boston. The block is the department's, not the school's.**
- Each "Location" block sits in the department's header panel on its own hsph.harvard.edu path, which is the record's website_url.
- The panel sits under the department's name heading, next to the department's own email address and (on most pages) its phone number.
- Each block gives a different building, floor or room.
- The school-wide footer is a separate block: one school address, the same on every department page and on the school home page.

**Northeastern (10): accepted, Boston.**
- **College of Science departments (biology, chemistry, physics, psychology):** each has a page-body "Contact Us" block with the department's own building and an "email the department" link, and the blocks differ from one another.
  - Oakland and Toronto appear only in news items and a "Global Campuses" menu link.
  - San Jose, California (a student's home town) and Baltimore, MD (a conference venue) are also only in stories.
  - None of these is given as a department address.
- **College of Social Sciences and Humanities units:** I compared the footers' building and room lines. They are all different:
  - the college (cssh);
  - Economics: its own hall;
  - Public Policy and Urban Affairs, Political Science, Sociology and Anthropology: each a different room in the same building as the college;
  - Criminology and Criminal Justice: its own hall.

  So each footer is the unit's own, not the college template.
  - Seattle on the college page is a student club; New York on the political science page is a news headline.

**HMS (3): accepted, Boston.**
- GHSM, HCP and Neurobiology use the HMS footer layout, but each fills it with its own street address. Neurobiology also gives a building and room.
- These addresses differ from each other, from the batch 84 HMS departments (DBMI, Genetics, Immunology) and from HMS's main address.

**Harvard EPS and HLS: accepted, Cambridge.**
- Each is an unlabelled address line in the unit's own site footer, giving the unit's own building, not a Harvard-wide address.
- HLS's Fenway Park mention is an event.

**MIT (5): accepted, Cambridge.**
- Economics and Mathematics: the blocks name the unit.
- Biology and History: the unit's own site footer, with a unit-specific building and room.
- School of Engineering: the same block appears in the body and the footer. It gives MIT's street address with the school's own office room, on the school's own site. "Cambridge and Boston" is a student Q&A question, not an address.

## 4. Held line

harvard-gsd is held by the proposer: the only address is a building-hours block. I agree that it is not a contact block, and I have nothing to add.

## 5. Locator overrides

Each override quotes only the city line. The checked_locator in verdicts.jsonl matches these values for these 14 lines.

```json
{
 "harvard-hsph-biostatistics": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-environmental-health": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-epidemiology": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-ghp": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-hpm": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-nutrition": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "harvard-hsph-sbs": "page body, location block in the department's own header panel: city line \"Boston, MA\"",
 "mit-biology": "site footer, contact block on the department's own site: city line \"Cambridge, MA\"",
 "mit-history": "site footer, contact block on the unit's own site: city line \"Cambridge, MA\"",
 "northeastern-biology": "page body, contact block on the department's own page: city line \"Boston, MA\"",
 "northeastern-chemistry": "page body, contact block on the department's own page: city line \"Boston, MA\"",
 "northeastern-cssh": "site footer, contact block on the college's own site: city line \"Boston, MA\"",
 "northeastern-physics": "page body, contact block on the department's own page: city line \"Boston, MA\"",
 "northeastern-psychology": "page body, contact block on the department's own page: city line \"Boston, MA\""
}
```

The same object is in <scratch>/reviewer-84b/overrides.json.

## Files

- review/batches/2026-12-18/84b-academic-unit-headquarters-area-own-contact-block/verdicts.jsonl: 30 lines, in proposal order.
- review/batches/2026-12-18/84b-academic-unit-headquarters-area-own-contact-block/review-notes.md: this file.
