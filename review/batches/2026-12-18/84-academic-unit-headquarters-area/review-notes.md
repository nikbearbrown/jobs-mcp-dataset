# Review notes: batch 84, academic-unit headquarters_area

Reviewer: independent reviewer, 2026-12-18 (EST). I fetched every cited page myself and read it with my own parser. I did not open the proposer's scratch files. held.json was not reviewed line by line; I only checked it for street, ZIP, phone, email and person names.

## Summary

**74 accepted, 0 needs_more_evidence, 0 rejected, 0 conflict** (74 lines).

- Every cited page loaded HTTP 200, with no bot check. Each page shows a city line for the unit's own address block, and every value matches it. No unit has a second city.
- Every target field is all-null, with no evidence and `not_researched`, at HEAD bb43c90. Every URL is new, registered once in new-sources.json, and cited by one line only.
- HEAD moved to 3ed43f7 during the review, through two research-institute description commits: 34be71d and 3ed43f7. I re-ran the field and source checks there. No academic-unit record changed. None of the 74 URLs, and none of the new ids, is now in dataset/sources.json.
- No batch file contains a street, room number, ZIP, phone number, email address or person's name (checked by script and by reading the locators).

Before applying:
1. **Apply the 39 locator overrides in section 6.** Those locators also quote a block heading, such as "Contact Us", "Contact Information" or "Find Us". The rule is that a locator quotes only the city and state. The overrides keep the proposer's description but quote only the city line. The other 35 locators already quote only "… City, ST".
2. **mit-cmsw: correct the ambiguity note.** It says both footer addresses are in Cambridge, MA. The second address (the Writing and Communications Center) has no city line on the page. The value is unaffected.

## 1. Method

- **Tools:** `curl -L` GET with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language` headers, with no contact details in any header. I fetched one page at a time, 0.6 s apart. I read the pages with `python3 -I`, using a stdlib HTMLParser that skips script, style and SVG and marks `<footer>` and `<nav>` regions, plus regex. I did not use a browser and did not fetch sec.gov.
- **Main run:** the 74 cited URLs, 05:23:29 to 05:24:32 EST.
  - All 74 returned HTTP 200 at the cited URL itself, with no redirect.
  - None had a CAPTCHA, Cloudflare challenge or other bot check (I grepped for the usual markers and read the text).
- **Redirect checks:** at 05:25:25 to 05:25:38 EST I fetched the 15 record `website_url`s that differ from the cited URL.
  - bu-wheelock: /sed/ goes to /wheelock/ in 2 same-site hops.
  - The 10 HBS units: each old /faculty/units/…/Pages/default.aspx path goes to the cited /faculty/academic-units/… page in 1 same-site hop.
  - mit-school-of-science, tufts-as, tufts-chemistry, tufts-math: these differ only by a trailing slash and load the same page.
- **Per line, I checked:**
  1. The proposed city line exists on the page (the locator's quoted "City, ST" matched the page text in all 74).
  2. The block belongs to the unit, and the unit name on the page matches the record's display_name.
  3. Every other "City, ST" on the page, plus campus words (campus, Seattle, Charlotte, Nahant, Burlington, SMFA, Grafton and so on), to look for a second city for the unit.
  4. The field at HEAD, read with `git show HEAD:<record_path>`.
  5. Source registration: against dataset/sources.json after normalising scheme, `www.` and trailing slash; against other batches' new-sources dated 2026-12-18; and against the URL strings in all other records.
- **Scratch files:** <scratch>/reviewer-84/ (pages/, redirects/, tools/, overrides.json).

## 2. Counts

| verdict | lines |
|---|---|
| accepted | 74 |
| needs_more_evidence | 0 |
| rejected | 0 |
| conflict | 0 |

Accepted values by city (all with region "Massachusetts" and country_code "US"):

| city | lines | units |
|---|---|---|
| Boston | 34 | 12 BU; 11 HBS (including the school); 3 HMS departments; Dana-Farber CIV; 3 Northeastern Bouvé departments; Tufts Dental, Friedman and GSBS; UMass Boston CS |
| Cambridge | 20 | 18 MIT; Harvard GSE; Radcliffe |
| Medford | 13 | Tufts A&S, Tisch College and 11 Tufts A&S departments |
| Waltham | 7 | Brandeis |

## 3. Does the address block belong to the unit?

- **No line relies on a shared university-wide footer.** For every line the cited block is either:
  - a block that names the unit (70 lines), or
  - the unit's own contact block on the unit's own site (4 lines: brandeis-computer-science, mit-cmsw, mit-mta and mit-philosophy).
- **BU footers** (bumc.bu.edu and bu.edu) are a shared BU template, but each one is filled in with the school or department's own name and address. They count as the unit's own block.
- **umass-boston-computer-science:** the cited block is the department's own contact block in the page body. The university footer below it also says Boston, but it is not the evidence.

## 4. Points flagged by the proposer

**HBS (11 lines, Boston): accepted.**
- Each unit page has a "Contact Information" block in the page body that names the unit and Harvard Business School, and its city line reads "Boston, MA". The school footer and the hbs.edu home page footer say the same.
- HBS sits in Allston, a neighbourhood of the City of Boston, so the convention gives Boston. None of the 11 pages mentions Allston or Cambridge.
- All 10 unit redirects are confirmed as same-site.

**Northeastern Bouvé departments (applied-psych, pt, public-health): accepted, Boston.**
- On each page, "Speech-Language Center, Charlotte, NC" is an item in the shared Bouvé College menu, under the college's Speech-Language and Hearing Center. It is a college clinic, not the department.
- Each department's own contact block, in the page body, names the department and gives one address, in Boston. The college footer is also in Boston.
- **Not flagged by the proposer:** the pt page also gives Alexandria, Virginia. That is the address of the programme's accreditor (CAPTE) in the accreditation statement, not the department.

**Name mismatches: both accepted.**
- **brandeis-computer-science:** the cited page is the record's own website_url. Its title and masthead are "Michtom School of Computer Science", and its own body text calls the unit "The Department of Computer Science". The footer is that site's contact block, so it is the unit's own block.
  - Side note: the record's display_name may want "Michtom School of Computer Science" as an alias. That is a separate field and a separate batch.
- **mit-philosophy:** the page (title "MIT Philosophy") says the philosophy unit is "one half of the Department of Linguistics and Philosophy". The footer "Contact Us" block names that department and carries the philosophy section's own email address. It is the unit's own contact block, giving its parent department's single Cambridge address.
- **Two milder name cases, also accepted:**
  - bu-cas: the site brands itself "Arts & Sciences" rather than "College of Arts & Sciences", but it is the CAS site.
  - harvard-radcliffe: "Radcliffe Institute for Advanced Study, Harvard University" is the same institute as the record's "Harvard Radcliffe Institute".

**Other cities on the page: all are events, profiles or programmes, not the unit's address.**
- bu-gms: two event venues in the events list, one in Cambridge, MA and one in Boston.
- mit-literature: Santa Barbara, CA, the venue of a talk at another university.
- tufts-tisch: Providence, RI, one place a summer fellowship can be held.
- brandeis-mathematics: Weston, MA in a student profile, plus Washington, DC in a faculty-honour sentence.
- tufts-as (not flagged by the proposer): the page links "SMFA at Tufts", the school's Boston-based art school, as a menu and admissions item, but gives it no address. The school's own contact block gives one address, in Medford. That is right for headquarters; a Boston office area for SMFA would be a separate claim.
- tufts-biology: "two locations", both with the city line Medford, MA.

**Redirects:** all 11 confirmed as same-site (see section 1). Each proposal names the original URL in `release_or_version`.

## 5. Source registration

- 74 new-sources entries, all used, each by exactly one line.
  - No URL is in dataset/sources.json, after normalising scheme, `www.` and trailing slash.
  - No id collides with an existing id.
  - No exact URL overlap with batch 57's new sources. Batch 57 has other hbs.edu and mitsloan.mit.edu paths, but not these URLs.
  - No other record carries any of these URLs.
- All 74 entries have the same fields: source_type `official_organization_page`, checked_on 2026-12-18, and the reuse line "Name, link, and the unit's city and state only; no street address, room, other page text or contact details." That limits use as required.
- reused-sources.json is `{}`.

## 6. Locator overrides

These 39 lines' locators quote a block heading as well as the city line. Each override quotes only the city and state. The checked_locator in verdicts.jsonl matches these values for the 39 lines; for the other 35 lines it is the same style.

```json
{
 "brandeis-biology": "page body and site footer, contact blocks headed by the Department of Biology: city line \"Waltham, MA\"",
 "brandeis-psychology": "page body and site footer, contact blocks headed by the Department of Psychology: city line \"Waltham, MA\"",
 "bu-anatneuro": "site footer, contact block naming the school and the Department of Anatomy & Neurobiology: city line \"Boston, Massachusetts\"",
 "bu-camed": "site footer, school address block with the school's name below it: city line \"Boston, MA\"",
 "bu-pardee": "page body, contact block for the Pardee School near the foot of the page: city line \"Boston, MA\"",
 "dana-farber-cancer-immunology-virology": "page body, department contact block (mailing address): city line \"Boston, MA\"",
 "harvard-hbs-am": "page body, contact block naming the Accounting & Management Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-bgie": "page body, contact block naming the Business, Government & the International Economy Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-em": "page body, contact block naming the Entrepreneurial Management Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-finance": "page body, contact block naming the Finance Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-gm": "page body, contact block naming the General Management Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-marketing": "page body, contact block naming the Marketing Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-nom": "page body, contact block naming the Negotiation, Organizations & Markets Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-ob": "page body, contact block naming the Organizational Behavior Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-strategy": "page body, contact block naming the Strategy Unit, Harvard Business School: city line \"Boston, MA\"",
 "harvard-hbs-tom": "page body, contact block naming the Technology & Operations Management Unit, Harvard Business School: city line \"Boston, MA\"",
 "mit-cmsw": "site footer, contact block for the unit's headquarters: city line \"Cambridge, MA\"",
 "mit-mta": "site footer, section administration block giving the section headquarters: city line \"Cambridge, MA\"",
 "mit-philosophy": "site footer, contact block naming the Department of Linguistics and Philosophy: city line \"Cambridge, MA\"",
 "mit-school-of-science": "page body and foot, contact blocks naming the MIT School of Science: city line \"Cambridge, MA\"",
 "mit-sloan": "site footer, location block naming the MIT Sloan School of Management: city line \"Cambridge, MA\"",
 "northeastern-applied-psych": "page body, departmental contact block naming the Department of Applied Psychology: city line \"Boston, MA\"",
 "northeastern-public-health": "page body, contact block naming the Department of Public Health and Health Sciences: city line \"Boston, MA\"",
 "tufts-anthropology": "site footer, contact block naming the Department of Anthropology, Tufts University: city line \"Medford, MA\"",
 "tufts-as": "site footer, contact block naming the Tufts University School of Arts and Sciences: city line \"Medford, MA\"",
 "tufts-biology": "site footer, contact block for the Department of Biology listing two locations: city line \"Medford, MA\"",
 "tufts-chemistry": "site footer, contact block naming the Department of Chemistry, Tufts University: city line \"Medford, MA\"",
 "tufts-commhealth": "site footer, contact block naming the Department of Community Health, Tufts University: city line \"Medford, MA\"",
 "tufts-economics": "site footer, contact block naming the Department of Economics, Tufts University: city line \"Medford, MA\"",
 "tufts-ecs": "site footer, contact block naming the Department of Earth and Climate Sciences, Tufts University: city line \"Medford, MA\"",
 "tufts-epcshd": "site footer, contact block naming the Eliot-Pearson Department of Child Study and Human Development, Tufts University: city line \"Medford, MA\"",
 "tufts-friedman": "site footer, address block naming the Friedman School of Nutrition Science and Policy: city line \"Boston, MA\"",
 "tufts-gsbs": "site footer, contact block naming the Graduate School of Biomedical Sciences, Tufts University: city line \"Boston, MA\"",
 "tufts-math": "site footer, contact block naming the Department of Mathematics, Tufts University: city line \"Medford, MA\"",
 "tufts-polisci": "site footer, contact block naming the Department of Political Science, Tufts University: city line \"Medford, MA\"",
 "tufts-psychology": "site footer, contact block naming the Department of Psychology, Tufts University: city line \"Medford, MA\"",
 "tufts-sociology": "site footer, contact block naming the Department of Sociology, Tufts University: city line \"Medford, MA\"",
 "tufts-tisch": "site footer, contact block naming Tisch College: city line \"Medford, MA\"",
 "umass-boston-computer-science": "page body, contact block naming the Department of Computer Science, University of Massachusetts Boston: city line \"Boston, MA\""
}
```

## Files

- review/batches/2026-12-18/84-academic-unit-headquarters-area/verdicts.jsonl: 74 lines, in proposal order.
- review/batches/2026-12-18/84-academic-unit-headquarters-area/review-notes.md: this file.
