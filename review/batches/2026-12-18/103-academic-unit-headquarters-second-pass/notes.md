# Batch 103: academic-unit headquarters_area, second pass (Tufts University, 15 units), proposer notes

**9 proposed and 6 held, covering all 15 targets.** Base `ea0311861cd9ef659077a9f430f9b8227ac05ec2` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, unchanged during the run). At the base, every target record has `headquarters_area.value` all null, no evidence, and `value_status.headquarters_area` "not_researched". `current_value` is the all-null object, copied from the records as the brief asks (batch 95 wrote `null`).

Proposed values (all region "Massachusetts", country_code "US"):

| city | lines | units |
|---|---|---|
| Medford | 7 | tufts-bme, tufts-cbe, tufts-cee, tufts-cs, tufts-ece, tufts-me, tufts-engineering |
| Boston | 2 | tufts-medicine, tufts-immunology |

Held (6): tufts-dmcb, tufts-mbm, tufts-neuroscience, tufts-phcm, tufts-dental-bcts (no location for the department itself), tufts-vet-idgh (no geocoder match for its own street). Reasons, with the URLs read, are in held.json.

`scripts/check_proposals.py` passes: "9 candidate lines pass format checks."

## Look at these first

1. **tufts-engineering (rule 7).** Batch 95 held it for the "Atlanta Campus" menu item. The Atlanta page describes "our Atlanta campus in Ponce City Market" as the venue for optional in-person immersive experiences in two online, part-time Tufts Gordon Institute master's programmes (MSEM, MSTML). The school's own About page gives one location, "Location: Medford, Massachusetts", and its Contact Us page sends all other inquiries to the Dean's office at 200 College Avenue, Medford, MA 02155. I proposed Medford on the About page's line. Please decide whether that line, together with the Dean's office block, marks Medford as the school's home or administrative location. If it does not, hold the line.
2. **tufts-medicine (rule 7).** The DPT Campus Locations page lists DPT programme sites in Atlanta, Boston (spanning the Medford and Boston campuses), Phoenix and Seattle. The school's Contact Us page labels 145 Harrison Avenue, Boston, MA 02111 the school's "Main Physical Address". The site-wide footer's 136 Harrison Avenue is the "Main Mailing Address" and is not used. Please confirm that "Main Physical Address" counts as marking the main location.
3. **tufts-immunology.** The evidence is a location sentence on the department's own page with no street: "We are located in Boston on the Health Sciences Campus of Tufts University." It names the institution and a city, so rule 4 accepts it. The source is already registered with a narrow reuse line; see Sources below.
4. **Engineering departments and the Atlanta campus.** Each of the six departments cites its own page: an About sentence (BME) or its own Contact page (the other five). Each also has a footer Contact block on the department site that names it, all in Medford. The school-level website_url pages carry the school menu's "Atlanta Campus" link. The Atlanta page names no department, and no department page I read mentions Atlanta. I treated Atlanta as a school-level (Tufts Gordon Institute) site, not a second location of any department.
5. **Medford/Somerville.** The CEE and ECE directions mention "the Medford/Somerville campus" (the campus name), but each department's own sentence or block says Medford. Every street line reads "Medford, MA 02155". Rule 6 is not triggered: Medford is a municipality, and the written city agrees with the ZIP code. I still ran four check-only geocoder queries, which none of the proposals cite: 4 Colby Street, 171 College Avenue and 177 College Avenue each matched once in 'Medford city', and 200 College Avenue returned no match. That last address is the ME and CEE street. CEE's own sentence says "in Medford", and ME's block reads Medford, MA 02155.

## Rules applied

- City = the municipality where the unit physically sits, from the unit's own location sentence or a block that names it. No value comes from a school-wide footer that does not name the unit.
- Mailing lines are not used. The School of Medicine footer (136 Harrison Avenue) is the school's "Main Mailing Address". The School of Dental Medicine footer (1 Kneeland Street) is labelled "Mailing Address" on its Visit page.
- Rule 7: two or more cities for a unit are held unless an official page about the unit marks one as main or home. Items 1 and 2 above depend on this.
- Rule 6: North Grafton is not a municipality. Two geocoder queries for the IDGH street (the original and one abbreviation) both returned no match, so the line is held.
- Locators quote institutional street and city lines only. Rooms, floors, phones, faxes, emails and people's names are left out. Two building names that are a person's full name are left out of every locator: the CS building and the engineering building complex. Surname-only hall names (Anderson Hall, Halligan Hall) are kept, as batch 95 did.

## Fetch log

- `curl -L` GET with a generic desktop Chrome User-Agent, `Accept` and `Accept-Language`. No contact details were sent in any header. No browser was used.
- Requests went one at a time, at least 1.5 s apart (pages and geocoder share one timer).
- **36 page requests, 2026-12-20 17:18:05 to 17:21:44 UTC. All returned HTTP 200, with no 403, 429, bot check, CAPTCHA or login wall.** By host: engineering.tufts.edu 21, medicine.tufts.edu 10, dental.tufts.edu 3, campusmaps.tufts.edu 1, vet.tufts.edu 1.
- Four requests had one same-site redirect each:
  - http to https for the department sites chbe/, cee/ and ece/, as linked from the website_url pages;
  - the dental-bcts website_url, to /academics/departments/basic-clinical-translational-sciences.
- No unit used more than 6 page requests. Page reads per unit:
  - BME 3, CBE 3, CEE 3, CS 2, ECE 3, ME 3;
  - School of Engineering 4 (home, Atlanta Campus, Contact Us, About);
  - School of Medicine 4 (home, Contact Us, Directions, DPT Campus Locations);
  - each of the five medicine departments 5: its own page, plus the shared Academic Departments, Directions, Contact Us and Boston campus map pages;
  - dental-bcts 3, vet-idgh 1.
- Scratch copies:
  - pages: <scratch>/prop-103/pages/
  - page log: <scratch>/prop-103/fetchlog.tsv (UTC time, URL, status, final URL, redirects, sha256 prefix)
  - geocoder responses: <scratch>/prop-103/geo/
  - geocoder log: <scratch>/prop-103/geolog.tsv
- Reading: a stdlib HTMLParser (`python3 -I`) that skips script, style and SVG and marks header, nav, main, aside and footer. I grepped for city, campus and "mailing" words, then read each cited block by eye in the raw HTML.

## Geocoder log

All queries used `https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json` on 2026-12-20. All returned HTTP 200. None is cited by a proposal, so extra-evidence.json is `{}`.

| query | time (UTC) | response sha256 | result | use |
|---|---|---|---|---|
| 20 Wildlife Drive, North Grafton, MA 01536 | 17:21:57 | 31aa71bff7b00a7e… | no match | tufts-vet-idgh, rule 6 (held) |
| 20 Wildlife Dr, North Grafton, MA 01536 | 17:22:00 | eaf4ed2db2e8b780… | no match | tufts-vet-idgh, the one permitted retry (held) |
| 4 Colby Street, Medford, MA 02155 | 17:22:14 | bd5ef5fbfca2a5f5… | one match '4 COLBY ST, MEDFORD, MA, 02155'; Place and County Subdivision 'Medford city' (2539835 / 2501739835); Middlesex County | check only (BME, CBE) |
| 200 College Avenue, Medford, MA 02155 | 17:22:16 | 596fe7a695a37ce5… | no match | check only (CEE, ME); not required |
| 171 College Avenue, Medford, MA 02155 | 17:22:17 | 0413579a9fe08bae… | one match '171 COLLEGE AVE, MEDFORD, MA, 02155'; 'Medford city' | check only (ECE) |
| 177 College Avenue, Medford, MA 02155 | 17:22:19 | eafcbf5337eecd33… | one match '177 COLLEGE AVE, MEDFORD, MA, 02155'; 'Medford city' | check only (CS) |

**About batch 95's IDGH query.** My first query returned a response byte-identical to batch 95's (sha256 prefix 31aa71bff7b0), so the query itself was formed correctly. The address is simply absent from the Census address ranges; Wildlife Drive appears to be a campus road. The abbreviated retry also failed, so the line stays held. Settling it needs an owner decision (a ZIP-level or campus-level rule) or an official source for the building that the geocoder can place.

## Per-line address block used

- **tufts-bme** → Medford. https://engineering.tufts.edu/bme/about, page body: "the Biomedical Engineering Department is located in the Science and Technology Center (4 Colby Street, Medford, MA)". The department footer block repeats "4 Colby Street" / "Medford, MA 02155".
- **tufts-cbe** → Medford. https://engineering.tufts.edu/chbe/about/contact-and-directions, page body: "The Department of Chemical and Biological Engineering main office is located at:" Science and Technology Center / "4 Colby Street" / "Medford, MA 02155" (room omitted).
- **tufts-cee** → Medford. https://engineering.tufts.edu/cee/about/contact-and-directions, page body: "The Department of Civil and Environmental Engineering is housed in Anderson Hall" … "at the intersection of Boston Avenue and College Avenue in Medford." The footer block names the department with "200 College Avenue" / "Medford, MA 02155".
- **tufts-cs** → Medford. https://engineering.tufts.edu/cs/about/contact-information, page body: block headed "Department of Computer Science" with "177 College Avenue, Medford, MA 02155". The building name (a person's full name) and room are omitted.
- **tufts-ece** → Medford. https://engineering.tufts.edu/ece/about/contact-and-visiting, sidebar callout: "The Department of Electrical and Computer Engineering main office is located at:" Halligan Hall / "171 College Avenue" / "Medford, MA, 02155".
- **tufts-me** → Medford. https://engineering.tufts.edu/me/about/contact-and-directions, page body "Contact": "The Department of Mechanical Engineering main office is located at:" … "200 College Avenue" / "Medford, MA 02155". The complex name (a person's full name), hall and room are omitted.
- **tufts-engineering** → Medford. https://engineering.tufts.edu/about, main content fact list: "Location: Medford, Massachusetts". Corroborated by the Contact Us page's Dean's office block (200 College Avenue, Medford, MA 02155). See item 1 above.
- **tufts-medicine** → Boston. https://medicine.tufts.edu/contact-us, block "Main Physical Address": "145 Harrison Avenue" / "Boston, MA 02111". See item 2 above.
- **tufts-immunology** → Boston. https://medicine.tufts.edu/about/departments-offices/academic-departments/immunology, section "Research Opportunities": "We are located in Boston on the Health Sciences Campus of Tufts University."

## Holds, briefly

- **tufts-dmcb, tufts-mbm, tufts-neuroscience, tufts-phcm:**
  - The department pages give no location for the department.
  - The footer is the school's mailing line.
  - The school's Academic Departments page lists names only.
  - The Directions page names no department.
  - The department pages link no Contact, About or Visit page of their own.
- **tufts-dental-bcts:**
  - The department page gives no location.
  - The footer's 1 Kneeland Street is labelled "Mailing Address" on the school's Visit page.
  - The Departments page lists names only.
  - "Located in the heart of Boston" on the Visit page is about the school, not the department.
- **tufts-vet-idgh:** no geocoder match, as above.

## Needs browser rendering

None of the target pages is a JavaScript shell; every one rendered its full text without a browser.

One possible lead for the four held medicine departments: the Boston campus map (https://campusmaps.tufts.edu/boston/). It embeds an iframe map application (map-only.php), and its HTML contains no department text. Rendered, it might show buildings that list departments. It was not rendered.

## Unreviewed leads from another run

- **tufts-bme:** https://engineering.tufts.edu/bme/about. Fetched (HTTP 200, no redirect). The page has the department's location sentence and its footer block, both Medford. Cited.
- **tufts-cs:** https://engineering.tufts.edu/cs/about/contact-information. Fetched (HTTP 200, no redirect). The page has the department's contact block and footer block, both Medford. Cited.

## Sources

**new-sources.json:** 8 entries, `unit-page-<record_id>-<page>`, source_type `official_organization_page`, checked_on 2026-12-20. Reuse line: "Name, link, and the unit's city and state from the address block or location sentence named in the locator (street address kept only as location evidence); no other page text."
- No id collides with dataset/sources.json.
- None of the 8 URLs is in dataset/sources.json (scheme, `www.` and trailing slash normalised).
- None of the 8 URLs is in any other batch's new-sources under review/batches/. https://engineering.tufts.edu/about appears only in held.json of batches 89f and 98, which are not registrations.

**reused-sources.json:** 1 entry.
- `org-home-tufts-immunology` (https://medicine.tufts.edu/about/departments-offices/academic-departments/immunology). Its current reuse line does not cover city and state:
  - current: "Name, link and a short paraphrased self-description (page meta description) only; no other page text."
  - suggested widening: "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state from the location sentence named in the locator; no other page text."
- The geocoder (`census-geocoder-2026-12-18`) is not listed: no proposal cites it. Its queries are logged above for the held line and the checks.

**extra-evidence.json:** `{}`. No proposal rests on a geocoder query.
