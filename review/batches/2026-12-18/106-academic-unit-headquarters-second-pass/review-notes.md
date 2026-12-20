# Batch 106 review notes: academic-unit headquarters_area, second pass (Boston University and UMass Boston), 2026-12-20

Reviewer: independent reviewer. I fetched every cited page myself, plus the pages needed to judge the flagged points and the held spot-checks. I did not open the proposer's scratch folder or any other reviewer's folder. I wrote only `verdicts.jsonl` and this file. I changed no records, sources or scripts, and ran no git command that changes state.

## Summary

**6 accepted, 0 rejected, 0 needs_more_evidence, 0 conflict** (6 lines). All six values are Boston, Massachusetts, US.

- **One locator override (bu-ssw).** It adds the page's "On-Campus (Boston -Charles River) Program" and "Off-Campus & Worcester Hybrid Program" labels, which the rule-7 decision partly rests on.
- **No source corrections.** No reused-source changes. No geocoder entries.
- **Held spot-checks: 5 lines, all holds right.** These were bu-me, bu-questrom-is, umass-boston-mathematics, umass-boston-chemistry and umass-boston-mccormack. The same ENG page also confirms the bu-mse and bu-se holds.

Decisions on the four points I was asked to judge:

1. **bu-ssw: accepted.** The sentence's subject is the School itself, which "is centrally located … in Boston". Every other site is introduced as "the BUSSW … Campus" located at a host college. The same page labels the Boston programme "On-Campus" and the rest "Off-Campus". That marks Boston as the unit's home under rule 7 (the "based in Boston, with programmes in …" structure), not merely the university's main campus.
2. **umass-boston-school-for-environment: accepted, the weakest line.**
   - "Our campus" is in the School's own voice, under a heading that names the School. On single-campus UMass Boston, that campus is where the School sits.
   - The School's own Contact Us block names the School with a room in ISC. ISC is on that campus.
   - The Nantucket Field Station is "a facility of" the School. The Gloucester and Provincetown centres are affiliated research centres. None is called a campus or home, so the School is not a several-city unit.
3. **umass-boston-physics: accepted.** No UMass Boston page I fetched labels 100 Morrissey Blvd. a mailing address. No page uses "mailing", shipping, delivery, billing or PO box at all. The same street line is the physical address of on-campus offices.
4. **bu-sph-hlpm: accepted, with a correction to the proposer's framing.**
   - The block itself does **not** name the department. It has no name, heading or email.
   - So it is not "the same pattern as" bu-sph-envhealth and bu-sph-epi, whose blocks were headed "Department of … Contact". The nearest precedent is bu-sph-biostatistics.
   - It still qualifies. It is a page-body block on the department's own Faculty & Staff page, with a department wing code and phone that the school footer lacks. SPH's Contact page says each department's contact information is on the department page.

## 1. Method and fetch log

- **Repository.** Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `ea0311861cd9ef659077a9f430f9b8227ac05ec2`, equal to the proposals' `base_commit`. Record and source checks used `git show <base>:<path>`.
  - HEAD moved to `7611a3e` during the review, when another batch was applied (not by me).
  - I re-ran the checks on the working tree there. The six records are still all-null and `not_researched`. None of the six new ids or URLs is in `dataset/sources.json`.
- **Fetching.**
  - Client: `curl -L` GET with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language`. No contact details in any header.
  - Pacing: one request at a time, with a 1.5 s sleep before each.
  - Not used: a browser, sec.gov, or any refused host.
- **Results.** 28 page requests, 2026-12-20 17:29:40 to 17:34:09 UTC: www.bu.edu 15 and www.umb.edu 13.
  - All returned HTTP 200 at the requested URL, with no redirect.
  - None returned a 403, 429, bot check, CAPTCHA or login wall.
  - The UMass Boston Contact page contains a reCAPTCHA-protected contact form on an ordinary page; I did not touch it.
  - The UMass Boston Campus Map page is a JavaScript map shell with no address text. It was read only for the mailing-label check, and it is not evidence.
- **Hashes.** All six cited pages' html sha256 prefixes equal the proposer's.
- **Reading.** I used a stdlib HTMLParser (`python3 -I`) that skips script, style, svg and noscript and marks header, nav, main, aside and footer. I read every address block and location sentence by eye. I checked exact strings against the raw HTML, and grepped every fetched page for mailing, shipping, delivery, billing and PO box (the only match was "care delivery models" in HLPM news text).
- **Geocoder.** None. `extra-evidence.json` is `{}`. Every city line is Boston with a Boston ZIP (02215, 02118, 02125).
- **Scratch.** <scratch>/reviewer-106/ (pages/, tools/, fetchlog.tsv).

| time (UTC) | URL | status | redirect | sha256 prefix |
|---|---|---|---|---|
| 17:29:40 | https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/people/contact/ | 200 | none | 7f952075130d (= proposer) |
| 17:29:41 | https://www.bu.edu/sph/departments/global-health/faculty-staff/ | 200 | none | 8a13b0563334 (= proposer) |
| 17:29:43 | https://www.bu.edu/sph/departments/health-law-policy-and-management/faculty-staff/ | 200 | none | 5aa19008c271 (= proposer) |
| 17:29:45 | https://www.bu.edu/ssw/about/plan-your-visit/ | 200 | none | 5501db58056f (= proposer) |
| 17:29:47 | https://www.umb.edu/science-mathematics/academic-departments/physics/contact/ | 200 | none | 941a826cb7ba (= proposer) |
| 17:29:48 | https://www.umb.edu/environment/ | 200 | none | 68280f117e1e (= proposer) |
| 17:30:22 | https://www.bu.edu/sph/departments/health-law-policy-and-management/ | 200 | none | 2563cf392d30 |
| 17:30:24 | https://www.bu.edu/sph/departments/global-health/ | 200 | none | 67686bad7f54 |
| 17:30:45 | https://www.bu.edu/sph/about/administrative-offices/ | 200 | none | a59c92745165 |
| 17:31:09 | https://www.bu.edu/ssw/about/ | 200 | none | de701ec6921e |
| 17:31:10 | https://www.bu.edu/ssw/about/at-a-glance/ | 200 | none | baac3cbd20a6 |
| 17:31:12 | https://www.bu.edu/ssw/ | 200 | none | 7796f7e0d4df |
| 17:31:57 | https://www.umb.edu/contact/ | 200 | none | f65b75ed5200 |
| 17:32:03 | https://www.umb.edu/map/ | 200 | none | 00c2f2b93c64 |
| 17:32:05 | https://www.umb.edu/transportation/ | 200 | none | 895680bf2001 |
| 17:32:13 | https://www.umb.edu/transportation/visitor-resources/ | 200 | none | 12cf9ef69c29 |
| 17:32:18 | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | none | 9d3182c736a5 |
| 17:32:49 | https://www.umb.edu/environment/institutes-centers--facilities/ | 200 | none | 269dc8923cad |
| 17:32:51 | https://www.umb.edu/environment/faculty-staff/ | 200 | none | 8e6f7c3a71d1 |
| 17:32:52 | https://www.umb.edu/nantucket/ | 200 | none | 2a086e565da5 |
| 17:33:38 | https://www.bu.edu/eng/about-eng/engineering-offices-leadership/ | 200 | none | a2c7b255e543 |
| 17:33:39 | https://www.bu.edu/eng/academics/departments-and-divisions/mechanical-engineering/ | 200 | none | 80d6eeb2c998 |
| 17:33:41 | https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/ | 200 | none | d0455771e007 |
| 17:33:59 | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | none | 94926ec7a1a9 |
| 17:34:03 | https://www.umb.edu/science-mathematics/academic-departments/mathematics/ | 200 | none | db5f1949de5f |
| 17:34:05 | https://www.bu.edu/questrom/about/contact-us/ | 200 | none | 6177b5ce97b8 |
| 17:34:07 | https://www.umb.edu/mccormack/ | 200 | none | b05f1a037da2 |
| 17:34:09 | https://www.umb.edu/science-mathematics/academic-departments/chemistry/ | 200 | none | b12bab416bfb |

**Record checks at the base.** All six records have `headquarters_area` = `{"city": null, "region": null, "country_code": null}`, empty evidence, `review_status` null and `value_status.headquarters_area` "not_researched". Each proposal's `current_value` is that all-null object, copied exactly. The names match the units: Department of Electrical & Computer Engineering, Department of Global Health, Department of Health Law, Policy & Management, School of Social Work, Department of Physics, and School for the Environment. `scripts/check_proposals.py` passes ("6 candidate lines pass format checks").

**Source checks.** These cover the six new sources, ids `unit-page-<record_id>-<page>`.
- No id exists in `dataset/sources.json` at the base.
- No URL is registered there (scheme, `www.` and trailing slash normalised), or in any other batch's `new-sources.json` under review/batches/2026-12-18/.
- No title duplicates an existing title. Titles are accurate and plain.
- The reuse line is the brief's standard one and covers the city and state taken.
- Registered sources for related URLs exist and are not cited, so nothing needs widening: `org-home-bu-ssw` (school homepage), `org-page-bu-sph-globalhealth-home`, `org-page-umass-boston-physics-home` and `org-page-umass-boston-school-for-environment-research`.
- `reused-sources.json` is `{}`, which is correct.

## 2. Per-line findings

**bu-ece: accepted, Boston.**
- **The block.** The department's own Contact Us page gives, under h1 "Contact Us", "8 Saint Mary’s Street" (office number not copied) and "Boston, MA 02215".
  - The section menu above it is headed "Electrical & Computer Engineering", and the canonical URL is in the department's `/people/contact/` path.
  - The directions lead to the Photonics Center at that street, where "The main ECE office" is.
- **Corroboration.** The College of Engineering's Offices & Leadership page names the "Department of Electrical and Computer Engineering" at "8 St. Mary’s St." with the same office number and phone. That confirms the block is the department's, not a college line.
- **Linking.** The page is not linked from the department home page, whose menu is Degrees, Research, News, People, Open Positions and Resources. It was the target's lead URL and sits in the department's own section.
- **Exclusions.** The ENG footer (44 Cummington Mall) is not used. No mailing label, and no second city.

**bu-sph-globalhealth: accepted, Boston.**
- **The block.** It sits under h1 "Faculty & Staff." on the department's own Faculty & Staff page: "801 Massachusetts Avenue", "Crosstown Center" (floor not copied), "Boston, MA 02118". A phone and the department's own email address follow.
- **Tie to the unit.** The page is linked under "In this section" on the department page, and its Related menu nests it under Academic Departments > Global Health. The street differs from the SPH footer (715 Albany Street).
- **Precedent.** This is the same pattern as batch 95's accepted bu-sph-biostatistics.
- **Not a second home.** The partnerships the department page lists abroad are research partnerships.

**bu-sph-hlpm: accepted, Boston.**
- **The block.** It sits under h1 "Faculty & Staff.": "715 Albany Street", "Talbot Building" with a wing code, "Boston, MA 02118", and a phone. **The block does not name the department**, and there is no heading or email in it.
- **Ties to the unit:**
  - It is page body, not footer, on the department's own Faculty & Staff page. That page is linked under "In this section" on the department home page, and its Related menu nests it under Health Law, Policy & Management.
  - It has a wing code and phone that the school footer ("Boston University School of Public Health, 715 Albany Street, Boston, MA 02118") lacks. That is a department room in the block (proposer brief rule 2).
  - SPH's "Contact Information for SPH" page says "contact information for each academic department can be found on the department page". The HLPM home page has no other contact block.
  - The block is set per department: Global Health's page, in the same template, gives a different street.
- **Street check.** 715 Albany St. is the Talbot Building's own street. SPH's Contact page lists offices as "Talbot Building, <room>, 715 Albany St., Boston, MA 02118" with no mailing label anywhere.
- **Correction to the proposer's notes.** This is not the envhealth/epi pattern; those blocks were headed with the department name. It is weaker than bu-sph-biostatistics (no email, and the same street as the footer), but the wing code and SPH's statement carry it. The value would be Boston in any case.

**bu-ssw: accepted, Boston (locator override).**
- **For Boston as the unit's home (rule 7):**
  - (a) The location sentence's subject is the School: "BU School of Social Work is centrally located in a historic limestone building within the heart of BU’s Charles River Campus in Boston." It sits under "Boston Campus - Charles River" with "264 Bay State Road, Boston, MA 02215". Each other site is introduced as a BUSSW campus "located at" a host college (Holy Cross, Worcester; Middlesex CC, Bedford; Cape Cod CC, West Barnstable; Bristol CC, Fall River).
  - (b) The same page's Student Services list labels the Boston programme "On-Campus (Boston -Charles River) Program" and the rest "Off-Campus & Worcester Hybrid Program".
  - (c) At a Glance calls the Fall River, Cape Cod and Bedford sites the "Off-Campus MSW Program". It calls the Worcester Hybrid an "off-campus/online part-time format based at the College of the Holy Cross".
  - (d) The administrative offices' main phone equals the Boston campus number. The School's own footer gives only the Boston address.
- **Against:**
  - About says "programs across two campuses and online".
  - The sidebar on the home page and this page says "Visit our Boston campus on the Charles River or our Worcester Hybrid campus".
  - These describe where programmes run. They do not give the School a second home.
- **Why the sentence is about the unit.** It places the School itself in Boston, not "BU's main campus". So it is not the forbidden case of the university's main campus standing in for the unit's.
- **Batch 95's hold.** That hold rested on the website_url alone, and this pass's extra pages settle it.

**umass-boston-physics: accepted, Boston.**
- **The block.** The department's own Contact page has a "Contact Information" block: "Department of Physics", a room code (not copied), "University of Massachusetts Boston", "100 Morrissey Blvd." and "Boston, MA 02125 -3393". It names the unit.
- **Linking.** The page is linked as "Contact" in the Physics section menu. The department home page's own block still gives only the Wheatley Building, which was batch 95's reason to hold.
- **Mailing-label check:**
  - No UMass Boston page I fetched labels the line "mailing", or uses mailing, shipping, delivery, billing or PO box. That covers 13 umb.edu pages: Physics Contact and home, university Contact, Campus Map, Transportation, Visitor Resources, the four School for the Environment and Nantucket pages, Mathematics, Chemistry and McCormack.
  - The same street line is the physical address of on-campus offices: Transportation Services gives a building and floor at "100 Morrissey Blvd., Boston, MA 02125".
  - This differs from BC's 140 Commonwealth Avenue, which sibling pages labelled "Mailing Address", where the buildings had other streets and the postal locality straddled Boston and Newton. UMass Boston's single campus at Columbia Point lies wholly in Boston.

**umass-boston-school-for-environment: accepted, Boston (weakest line).**
- **The sentence.** It sits under h3 "Why Choose the School for the Environment?": "Our campus is a living laboratory, within the major city of Boston and surrounded by coastal resources and watersheds."
- **Unit or university?** The page speaks in the School's voice ("our programs", "our students and faculty"), and the heading names the unit, so "our campus" is the School's campus. On single-campus UMass Boston that is also the university campus. That is consistent with rule 4 ("in Boston, on Northeastern's campus").
  - The School's own Contact Us block (on its Institutes, Centers & Facilities and Faculty & Staff pages) gives "School for the Environment" and a room in ISC, with no street or city.
  - UMass Boston's Visitor Resources page puts a campus ride-share point "in front of the Integrated Sciences Complex (ISC)".
- **Several-city check:**
  - The Nantucket page calls the Nantucket Field Station "a facility of UMass Boston's School for the Environment" and "a field facility for education and research, managed by the School". It is listed under "Facilities".
  - The Large Pelagics Research Center ("Based in Gloucester MA") and the Center for Coastal Studies ("Based in Provincetown MA") are listed as centres.
  - None is called a campus or home of the School. As with batch 95's northeastern-cos, research sites don't make a second home when the unit's own statement gives one city.
- **If the owner wants stricter evidence:** the alternative would be to hold until a page states "The School for the Environment is located in …" with a city. The value would not change.

## 3. Held lines: spot-check (5 lines, plus 2 confirmed on the same page)

I agree with every hold I checked.

| record | pages read | result |
|---|---|---|
| bu-me | website_url; ENG Offices & Leadership | The department menu has no Contact page. The ENG page names the "Department of Mechanical Engineering" with "110 Cummington St." and a room, but no city line. The only city line is the College of Engineering footer (44 Cummington Mall, Boston). Hold right under the street-without-city rule. Boston is near-certain; the proposer's suggested owner decision (a parent page naming the unit with a street, city only in the same page's college footer) would settle it. Note: the same ENG page writes the other 110 building as "110 Cummington Mall", so "Cummington St." is an older street name for the same line. |
| bu-mse, bu-se | ENG Offices & Leadership (same fetch) | Both named with "15 St. Mary’s St." and a room, no city line. Holds right for the same reason. |
| bu-questrom-is | website_url; Questrom Contact US | The department page has a mission, research interests, chair and faculty lists only, and no contact or location. The footer is the school's (the building named there, 595 Commonwealth Avenue, Boston). Questrom Contact US gives the school address and a "By Department" phone list of administrative offices only. Hold right. |
| umass-boston-mathematics | website_url | The Contact block gives "Department of Mathematics", a building, floor and suite, and no street or city. The history section's Park Square campus "in downtown Boston" (1965) and the 1971–1976 "Move to Columbia Point" are past and university-level. The section menu (Faculty & Staff, Math Tutoring & Advising, Research & Impact, Student Resources) has no Contact page, unlike Physics. Hold right (rules 4 and 8). |
| umass-boston-chemistry | website_url | The Contact block gives "Chemistry Department" and "Location:" a building and room, with no street or city. The section menu (Facilities, Faculty & Staff, Research & Impact, Student Resources) has no Contact page. Hold right. |
| umass-boston-mccormack | website_url | No contact block and no location sentence. The section links only Academics, Research and two department sites. Hold right. |

## Locator overrides

The other five lines keep the proposer's locator, which matches the page.

```json
{
 "bu-ssw": "page body: \"Locations and Directions\" section, first collapsible item \"Boston Campus - Charles River\": address line \"264 Bay State Road, Boston, MA 02215\" (phone omitted) and the sentence \"BU School of Social Work is centrally located in a historic limestone building within the heart of BU’s Charles River Campus in Boston.\"; the later items introduce the BUSSW Worcester, Bedford, Cape Cod and Fall River campuses as located at host colleges; and, in the \"Offices\" section's \"Departments\" list under \"Student Services\", the labels \"On-Campus (Boston -Charles River) Program\" and \"Off-Campus & Worcester Hybrid Program\" (email addresses omitted)"
}
```

## Source corrections

```json
{}
```

## Reused-source reuse replacements

```json
{}
```

## Extra-evidence corrections

```json
{}
```
