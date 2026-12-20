# Batch 103 review notes: academic-unit headquarters_area, second pass (Tufts University), 2026-12-20

I reviewed this batch independently. I refetched every cited page and the pages the two rule-7 decisions rest on, and I reran the held line's geocoder queries. I did not open the proposer's scratch folder. In the repository I wrote only `verdicts.jsonl` and this file, and I ran no git command that changes state.

## Summary

**9 accepted, 0 rejected, 0 needs_more_evidence, 0 conflict** (9 lines). All values have region "Massachusetts" and country_code "US".

| city | lines | units |
|---|---|---|
| Medford | 7 | tufts-bme, tufts-cbe, tufts-cee, tufts-cs, tufts-ece, tufts-me, tufts-engineering |
| Boston | 2 | tufts-medicine, tufts-immunology |

- **tufts-engineering (rule 7): accepted, with a wider locator.** I count the Atlanta "campus" as a second site of the school. But the school's own About page gives one location, "Location: Medford, Massachusetts", and the same page's footer puts the School of Engineering Dean's Office (the school's administrative office) at 200 College Avenue, Medford. That marks Medford as the school's home and administrative location. The locator now also cites the Dean's Office block.
- **tufts-medicine (rule 7): accepted.** The school does run in several cities (DPT campuses in Atlanta, Phoenix and Seattle, plus a Maine Track MD). Its own Contact Us page labels 145 Harrison Avenue, Boston its "Main Physical Address", under a heading that names the School of Medicine. That marks the school's main location.
- **Source fix:** `org-home-tufts-immunology` needs its reuse line widened to cover city and state. The exact old and new text is under "Reused-source reuse replacements" at the end. The 8 new sources need no changes.
- **Held lines:** I checked all 6, and every hold is right.

## 1. Method and fetch log

- **Base.** The proposals' `base_commit` is ea0311861cd9ef659077a9f430f9b8227ac05ec2, which equals HEAD of `dataset/2026-12-18-reviewed-batches-2`. I read records and `dataset/sources.json` from that commit with `git show`.
  - The working tree's `dataset/sources.json` changed during my review: another process applied batch 105, adding one entry, `unit-page-dana-farber-data-science-contact`.
  - I rechecked against the changed file. None of this batch's ids or URLs collides with it.
- **Fetching.**
  - Method: `curl -L` GET with a generic desktop Chrome User-Agent, `Accept` and `Accept-Language`. No contact details were sent in any header. No browser was used.
  - Requests went one at a time, at least 1.5 s apart. 24 page requests, 17:27:52 to 17:30:21 UTC. All returned HTTP 200, with no 403, 429, bot check, CAPTCHA or login wall.
  - One request had a same-site redirect: the dental-bcts website_url, to /academics/departments/basic-clinical-translational-sciences.
- **Reading.** A stdlib HTMLParser (`python3 -I`) that skips script, style and SVG and marks header, nav, main, aside and footer.
  - On each page I read every block with a street or a "City, ST" line, and grepped for city, campus, "located", "mailing" and "shipping".
  - I checked the h1, h2 and h3 headings named in the locators.
- **Scratch:** <scratch>/reviewer-103/ (pages/, txt/, geo/, fetchlog.tsv, geolog.tsv, tools/).

| UTC | URL | status | redirects | sha256 prefix | proposer's prefix |
|---|---|---|---|---|---|
| 17:27:52 | https://engineering.tufts.edu/bme/about | 200 | 0 | 89f6e0c75f1c | same |
| 17:27:54 | https://engineering.tufts.edu/chbe/about/contact-and-directions | 200 | 0 | b98f530454d2 | same |
| 17:27:56 | https://engineering.tufts.edu/cee/about/contact-and-directions | 200 | 0 | 5cee6e828530 | same |
| 17:27:57 | https://engineering.tufts.edu/cs/about/contact-information | 200 | 0 | 6be08eb70d64 | same |
| 17:27:59 | https://engineering.tufts.edu/ece/about/contact-and-visiting | 200 | 0 | 61e64c4c1896 | same |
| 17:28:00 | https://engineering.tufts.edu/me/about/contact-and-directions | 200 | 0 | 0fd3b635fbff | same |
| 17:28:02 | https://engineering.tufts.edu/about | 200 | 0 | a644c6aa5fc6 | same |
| 17:28:04 | https://engineering.tufts.edu/about/contact | 200 | 0 | 1bf30fea66bd | same |
| 17:28:05 | https://engineering.tufts.edu/graduate/atlanta-campus | 200 | 0 | f2faaa8a89f5 | same |
| 17:28:07 | https://engineering.tufts.edu/ | 200 | 0 | 77b28ec392c4 | — |
| 17:29:25 | https://medicine.tufts.edu/contact-us | 200 | 0 | 40078f0e8a63 | same |
| 17:29:26 | https://medicine.tufts.edu/academics/physical-therapy/campus-locations | 200 | 0 | 58f4a1de4d22 | same |
| 17:29:28 | https://medicine.tufts.edu/ | 200 | 0 | 2b70b877a613 | — |
| 17:29:30 | https://medicine.tufts.edu/directions | 200 | 0 | c803325341c8 | same |
| 17:29:31 | https://medicine.tufts.edu/about/departments-offices/academic-departments/immunology | 200 | 0 | 34497683fafd | same |
| 17:30:08 | https://medicine.tufts.edu/about/departments-offices/academic-departments/developmental-molecular-chemical-biology | 200 | 0 | 38d38eb2291e | held check |
| 17:30:09 | https://medicine.tufts.edu/about/departments-offices/academic-departments/molecular-biology-and-microbiology | 200 | 0 | e38f3ba16419 | held check |
| 17:30:11 | https://medicine.tufts.edu/about/departments-offices/academic-departments/neuroscience | 200 | 0 | 4dc39505b68b | held check |
| 17:30:13 | https://medicine.tufts.edu/about/departments-offices/academic-departments/public-health-community-medicine | 200 | 0 | 8cc98825b50b | held check |
| 17:30:14 | https://medicine.tufts.edu/about/departments-offices/academic-departments | 200 | 0 | 7e3d95f3afd8 | held check |
| 17:30:16 | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences | 200 | 1 (same site) | bed8ef7c69d0 | held check |
| 17:30:18 | https://dental.tufts.edu/about/visit | 200 | 0 | 1d268f310adb | held check |
| 17:30:20 | https://dental.tufts.edu/academics/departments | 200 | 0 | eeedebe6eb1f | held check |
| 17:30:21 | https://vet.tufts.edu/infectious-disease-global-health | 200 | 0 | 458bd98fe7b5 | same as held.json |

**Geocoder.** All four queries used `https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json`, and all returned HTTP 200. `extra-evidence.json` is `{}`, so there was nothing to rerun for the proposals. These queries are checks only.

| UTC | address | response sha256 | matches |
|---|---|---|---|
| 17:30:52 | 20 Wildlife Drive, North Grafton, MA 01536 | 31aa71bff7b00a7e (= proposer, = batch 95) | 0 |
| 17:30:54 | 20 Wildlife Dr, North Grafton, MA 01536 | eaf4ed2db2e8b780 (= proposer) | 0 |
| 17:30:55 | 200 College Avenue, Medford, MA 02155 | 596fe7a695a37ce5 (= proposer) | 0 |
| 17:30:57 | 200 College Ave, Medford, MA 02155 | 1a9fd5ffefac5ac0 | 0 |

200 College Avenue (the CEE and ME street) does not geocode in either form. Rule 6 does not apply to it: Medford is a municipality and agrees with ZIP 02155. CEE's own sentence says "in Medford", and the ME page says "find us on the Medford campus map".

## 2. Per-line findings

**Common to all 9 lines:**
- At ea03118 each record has `headquarters_area.value` {city: null, region: null, country_code: null}, evidence [], and `value_status.headquarters_area` "not_researched".
- `current_value` is copied exactly.
- Every html hash matched the proposer's prefix byte for byte.
- No locator, evidence summary or ambiguity text carries a room, floor, phone, email or person's name. I grepped for room and phone patterns, emails and the person-named buildings.
- Building names that are a person's full name are left out: the CS building, and the complex that houses CEE, ME and the Dean's office. Surname-only hall names (Anderson Hall, Halligan Hall) are kept, under proposer rule 10 and as batch 95 did.

**tufts-bme: accepted, Medford.**
- The department's own About page (title "About | Department of Biomedical Engineering") says in its main content: "the Biomedical Engineering Department is located in the Science and Technology Center (4 Colby Street, Medford, MA)".
- The department footer's "Contact" block names the department, with "4 Colby Street" / "Medford, MA 02155".
- "Biological Shipping" is a nav page title, not an address label.

**tufts-cbe: accepted, Medford.**
- The main content opens: "The Department of Chemical and Biological Engineering main office is located at:" Science and Technology Center / "4 Colby Street, Rm. 148" / "Medford, MA 02155".
- The footer's "Contact" block repeats it under the department's name.

**tufts-cee: accepted, Medford.**
- The Directions paragraph says the department "is housed in Anderson Hall, which is connected to [a complex named for a person] at the intersection of Boston Avenue and College Avenue in Medford."
- The footer's "Contact" block gives the department at "200 College Avenue" / "Medford, MA 02155".
- "Medford/Somerville campus" appears only as the campus name, in the graduate-admissions directions.

**tufts-cs: accepted, Medford.**
- The main content "Contact information" block reads "Department of Computer Science" / "School of Engineering | Tufts University" / [room, person-named building] / "177 College Avenue, Medford, MA 02155". The footer repeats it.
- The department's online master's programme is delivery mode, not a site.

**tufts-ece: accepted, Medford.**
- The sidebar callout inside main reads: "The Department of Electrical and Computer Engineering main office is located at:" Halligan Hall / "171 College Avenue" / "Tufts University" / "Medford, MA, 02155".
- The body calls Halligan Hall "home of the ECE department". The footer repeats the street and city.

**tufts-me: accepted, Medford.**
- The main content "Contact" section reads: "The Department of Mechanical Engineering main office is located at:" [person-named complex] / [hall, room] / "200 College Avenue" / "Medford, MA 02155". The footer repeats it.
- No Tufts page I read labels 200 College Avenue a mailing address. The school's Contact Us page gives it, unlabelled, for the Dean's office.

**The six departments and Atlanta.**
- No department page I read mentions Atlanta or any other city.
- The Atlanta Campus page names no department. Its FAQ lists online Computer Science and Data Science master's study, but without immersive experiences.
- The "Atlanta Campus" link is in the school's menu, not in the department sites' own menus.
- So no department has a second site.

**tufts-engineering: accepted, Medford (rule 7 judgement; locator widened).**
- **The Medford evidence.**
  - The About page (h1 "About Tufts School of Engineering") has a fact list: "Founded: 1898" / "Location: Medford, Massachusetts" / the dean. It names no other location.
  - The same page's footer "Contact" block is headed "School of Engineering Dean's Office", with street line "… / 200 College Avenue" and city line "Medford, MA 02155".
  - The school's Contact Us page sends "All other inquiries" to the School of Engineering Dean's office at the same Medford street.
- **The Atlanta evidence.**
  - The Atlanta Campus page is linked from the school menu as "Atlanta Campus" and from a home-page news item.
  - It offers two online, part-time Tufts Gordon Institute master's programmes (MSEM, MSTML), with "optional in-person immersive experiences at our Atlanta campus in Ponce City Market". The banner's alt text calls it the "Tufts Ponce City Market campus".
  - Its FAQ says in-person experiences are not required.
  - It gives no street address. It places no office, department, faculty or staff there.
- **Decision.**
  - Because the school's own pages call it "our Atlanta campus", I count it as a second site (the conservative reading).
  - Rule 7 then needs an official page about this unit that marks one city as the main, home or administrative location. The About page is the school's own statement of where it is, and it gives Medford alone. The page's own Dean's Office block, the school's administrative office, is in Medford.
  - Together these mark Medford as the school's home and administrative location. Accepted.
- **Why this differs from bu-ssw (held in batch 95).** There the unit's own page offered two campuses side by side ("Visit our Boston campus … or our Worcester Hybrid campus") and marked neither.
- **Locator.** I widened it to cite the Dean's Office block on the same page, since the rule-7 decision rests on it. The new source's reuse line ("address block or location sentence named in the locator") already covers this.
- **If the owner reads "marks it as main" strictly** (the word "main", "home" or "headquarters" must appear), this line would be held instead. I don't think that reading is required, because "administrative" is one of rule 7's listed markers and the Dean's office is exactly that.

**tufts-medicine: accepted, Boston (rule 7 judgement).**
- **The Boston evidence.**
  - The Contact Us page (h1 "Contact Us") opens a section headed "Tufts University School of Medicine". It reads: "Main Physical Address" / "145 Harrison Avenue" / "Boston, MA 02111", then a separate "Main Mailing Address" (136 Harrison Avenue, the site footer's line). The mailing line is not used.
  - The Directions page gives "Tufts University School of Medicine / 145 Harrison Avenue / Boston, MA 02111".
- **The other cities.**
  - The DPT Campus Locations page lists Atlanta, GA; Boston, MA (the DPT-Boston programme "spans the Tufts University Medford and Boston campuses"); Phoenix, AZ; and Seattle, WA. It calls each a "Tufts DPT campus".
  - The home page also links "Maine Track MD" and "Opportunities in Maine".
  - So the school is a multi-city unit.
- **Decision.** The unit's own Contact Us page marks the Boston street as its "Main Physical Address". The label sits under the School of Medicine heading, so it is about this unit, not the university. That is a "main … location" marking under rule 7. Accepted.
- Boston agrees with ZIP 02111.

**tufts-immunology: accepted, Boston.**
- **The page.** The department's own page has h1 "Immunology", and its "Mission" section begins "The Department of Immunology maintains research programs". Under "Research Opportunities" it says: "We are located in Boston on the Health Sciences Campus of Tufts University."
- **Why it counts.** "We" is the department, and a sentence naming the institution and a city counts under rule 4.
- **The footer.** Its 136 Harrison Avenue line is the school's "Main Mailing Address" and is not used.
- **Other cities.** The page names none.
- **The source.** It is already registered as `org-home-tufts-immunology`, with a narrow reuse line. The widening is under "Reused-source reuse replacements" below.

## 3. Sources

**New sources (8).**
- None of the 8 ids is in `dataset/sources.json`, and none of the 8 URLs is either. I compared at the base and in the current working tree, with scheme, `www.` and trailing slash normalised.
- The only other batches that mention any of these URLs or ids are 89 and 89b, both for `org-home-tufts-immunology`. That entry is already registered, with the same text.
- Titles match the pages' own titles and headings. They are plain and unique.
- The reuse line ("Name, link, and the unit's city and state from the address block or location sentence named in the locator (street address kept only as location evidence); no other page text.") covers what each line takes, including the widened engineering locator. No changes.

**Reused sources (1).**
- `org-home-tufts-immunology`: the current text in `dataset/sources.json` (base and working tree) does not cover city and state. The replacement is below.
- The geocoder is not cited by any line, so `census-geocoder-2026-12-18` is correctly not listed.

## 4. Held lines: spot-check (all 6)

I agree with all six holds.

| record | pages I read | result |
|---|---|---|
| tufts-dmcb | website_url; Academic Departments directory | No address, city or location sentence for the department. The only address is the footer's 136 Harrison Avenue (the school's "Main Mailing Address"). The directory lists names only. Main-content links go to news, papers, GSBS programmes and a core facility; there is no department Contact page. Hold right. |
| tufts-mbm | website_url | The only place phrase is "the administrative home of the Molecular Microbiology Graduate program, based at the Graduate School of Biomedical Sciences on our Health Sciences campus". It names a campus, not a city, and it is about the programme. Rule 4 holds it. The footer is the mailing line. Hold right. |
| tufts-neuroscience | website_url | "core research facilities located within departmental space" gives no street or city. The footer is the mailing line, and the page links no department Contact page. Hold right. |
| tufts-phcm | website_url | "collaborations across Tufts, Boston, the United States, and globally" is about collaborations, not where the department sits. The footer is the mailing line, and no Contact page is linked. Hold right. |
| tufts-dental-bcts | website_url (one same-site redirect); Visit; Departments | The department page gives no location; "the 14th floor of our flagship building" is a clinic facility with no street or city. The footer's 1 Kneeland Street, Boston is labelled "Mailing Address" on the Visit page. "Located in the heart of Boston" is about the school. The Departments page lists names only. Hold right. |
| tufts-vet-idgh | website_url; geocoder ×2 | The page-body "Contact Us" block names the department, with "20 Wildlife Drive, Bldg. 20" / "North Grafton, MA 01536". North Grafton is not a municipality, so rule 6 applies. Both geocoder forms return 0 matches (my responses are byte-identical to the proposer's). Hold right. |

**Lead for the owner on tufts-vet-idgh.** The block is on the Cummings School's Grafton campus. The school's own 200 Westboro Road, North Grafton geocodes to County Subdivision 'Grafton town' (batch 95, accepted for tufts-vet and tufts-vet-cp). A campus-level or ZIP-level owner rule would settle this line. No geocodable street for the building itself is on the page.

**Lead for the four medicine departments.** Only the Boston campus map (an iframe application) might list departments by building. This pass did not render it.

## Locator overrides

```json
{
 "tufts-engineering": "page body (main content) of \"About Tufts School of Engineering\", opening fact list: item \"Location: Medford, Massachusetts\" (the list's other items are the founding year and the dean); the same page's footer \"Contact\" block, headed \"School of Engineering Dean's Office\" (the school's administrative office), gives street line \"200 College Avenue\" and city line \"Medford, MA 02155\" (the complex named for a person, the hall, room and phones omitted)"
}
```

## Source corrections

```json
{}
```

## Reused-source reuse replacements

```json
{
 "org-home-tufts-immunology": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state from the location sentence named in the locator; no other page text."
 }
}
```

## Extra-evidence corrections

```json
{}
```

## Files

- review/batches/2026-12-18/103-academic-unit-headquarters-second-pass/verdicts.jsonl: 9 lines, in proposal order.
- review/batches/2026-12-18/103-academic-unit-headquarters-second-pass/review-notes.md: this file.
