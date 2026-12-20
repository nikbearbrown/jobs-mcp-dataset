# Batch 105 review notes: academic-unit headquarters_area, second pass (Boston College and Dana-Farber), 2026-12-20

Reviewer: independent reviewer. I refetched every cited page and the link path to it, and reran the geocoder queries the held lines rely on. I did not open the proposer's scratch folder or any other reviewer's folder. I wrote only `verdicts.jsonl` and this file. I changed no records, sources, scripts or git state.

## Summary

**1 accepted, 0 rejected, 0 needs_more_evidence, 0 conflict** (1 proposal line).

- **Accepted: dana-farber-data-science → Boston, Massachusetts, US.** The department's own Contact & Directions page places it in Boston's Longwood Medical Area. It gives two "Physical Location" lines, both "Boston, MA 02215", kept apart from its "Mailing Address" lines.
- **Held lines: 6 spot-checked, and I agree with every hold.** The six are bc-carroll, bc-economics, bc-math, bc-chemistry, dana-farber-cancer-biology, plus bc-physics, read to check the sibling mailing label that the 140 Commonwealth Avenue holds rest on.
- **Source fixes: none.** The one new source's id, URL and title are unused at the base. Its title is accurate and its reuse line covers city and state. Nothing is reused, and there is no extra evidence.
- **For the owner (bc-carroll):** both access addresses that the Carroll School's own Visit page gives for reaching Fulton Hall geocode to Newton. Those are the "Main Gate" at 140 Commonwealth Avenue (Newton in batch 95's geocode) and the rideshare drop-off at 140 Beacon Street ("Newton city" today). Under the current rules neither is the school's address, so the hold stands. If the owner decides building-access addresses may count, this is the strongest BC case. See the bc-carroll finding below.

## 1. Method

- **Repository:** HEAD `ea0311861cd9ef659077a9f430f9b8227ac05ec2` on `dataset/2026-12-18-reviewed-batches-2`, equal to the proposal's `base_commit`. The working tree has only the untracked batch folders 103 to 107. I made no git state changes; I read the base with `git show` only.
- **Fetching:** `curl -L` GET with a generic desktop Chrome User-Agent, `Accept` and `Accept-Language`, and no contact details in any header.
  - Requests went one at a time, at least 1.5 s apart.
  - No browser was used. sec.gov and the refused MIT/Harvard hosts were not touched.
  - **14 page requests**, 2026-12-20 17:27:12 to 17:29:00 UTC. All returned HTTP 200, with no 403, 429, bot check, CAPTCHA or login wall.
  - Hosts: www.bc.edu (9), www.dana-farber.org (2), ds.dfci.harvard.edu (3).
- **Geocoder:** 5 Census Geocoder queries, all `geographies/onelineaddress`, `benchmark=Public_AR_Current`, `vintage=Current_Current`, `format=json`. All are context or verification only; `extra-evidence.json` is `{}` and stays so.
- **Parsing:** pages were parsed with a stdlib HTMLParser (`python3 -I`) that skips script, style, svg and noscript and marks header, nav, footer and main. Each block was then read by eye.
- **Scratch copies:** pages and logs are in <scratch>/reviewer-105/pages/ (log <scratch>/reviewer-105/fetchlog.tsv). Geocoder responses are in <scratch>/reviewer-105/geo/ (log <scratch>/reviewer-105/geolog.tsv).

### Fetch log

| UTC (2026-12-20) | URL | HTTP | redirect | sha256 prefix | proposer's prefix |
|---|---|---|---|---|---|
| 17:27:12 | https://ds.dfci.harvard.edu/about-us/contact/ | 200 | none | 4a21828e0517 | c3ab7250d599 (differs; see note) |
| 17:27:23 | https://www.dana-farber.org/research/departments-centers/data-science | 200 | none | cd7c6ecf28bb | same |
| 17:27:31 | http://ds.dfci.harvard.edu/ | 200 | to https://ds.dfci.harvard.edu/ | a386eddf82d4 | 05ce4a30be79 (differs; see note) |
| 17:27:33 | https://ds.dfci.harvard.edu/about-us/about/ | 200 | none | fa45be446887 | not fetched by proposer |
| 17:27:49 | https://www.bc.edu/content/bc-web/schools/carroll-school/about/contact.html | 200 | none | 64d33646f478 | same |
| 17:27:51 | https://www.bc.edu/content/bc-web/schools/carroll-school/about/visit.html | 200 | none | 904d9387cf4e | same |
| 17:27:53 | https://www.bc.edu/content/bc-web/schools/carroll-school.html | 200 | none | 7bb280c7025b | same |
| 17:28:23 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/economics/about/contact.html | 200 | none | 990c394e315f | same |
| 17:28:25 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about/contact.html | 200 | none | 6acf001ec4a7 | same |
| 17:28:26 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | 200 | none | 61c1e60f142e | same |
| 17:28:28 | https://www.bc.edu/content/bc-web/about/maps-and-directions.html | 200 | none | e467f6e30a90 | same |
| 17:28:46 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about/contact.html | 200 | none | d1f4b137a534 | same |
| 17:28:52 | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | none | 80f5ba0ae87d | same |
| 17:29:00 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics/about/contact.html | 200 | none | 9a6cbcb39a5a | same |

**Why the hashes differ:** the two ds.dfci.harvard.edu pages are WordPress pages. Their inline script carries a time-limited `"_nonce"` value, so the bytes change between fetches. Every line the locator quotes is present, word for word, in my copy. The other 11 pages that both of us fetched are byte-identical to the proposer's copies.

### Geocoder log

| UTC (2026-12-20) | address queried | HTTP | sha256 prefix | result | purpose |
|---|---|---|---|---|---|
| 17:29:09 | 2609 Beacon Street, Chestnut Hill, MA 02467 | 200 | 3a835f561687 | 0 matches (same hash as the proposer's) | verify bc-chemistry hold |
| 17:29:11 | 2609 Beacon St, Chestnut Hill, MA 02467 | 200 | 434600809d70 | 0 matches (same hash as the proposer's) | verify bc-chemistry hold |
| 17:29:12 | 140 Beacon Street, Chestnut Hill, MA 02467 | 200 | 6ec7eb28d6f7 | 1 match '140 BEACON ST, CHESTNUT HILL, MA, 02467'; Incorporated Place 'Newton city'; County Subdivision 'Newton city' (2501745560); Middlesex County | context for bc-carroll (rideshare drop-off line); not evidence |
| 17:29:29 | 3 Blackfan Circle, Boston, MA 02215 | 200 | 81f6c8036321 | 1 match '3 BLACKFAN ST, BOSTON, MA, 02115' (fuzzy street match); 'Boston city' (2502507000); Suffolk County | sanity check only |
| 17:29:31 | 360 Longwood Avenue, Boston, MA 02215 | 200 | 91dd01d9ecdd | 1 match '360 LONGWOOD AVE, BOSTON, MA, 02215'; 'Boston city' (2502507000); Suffolk County | sanity check only |

The Data Science line needs no geocoder line. Boston is a municipality, and the city line agrees with ZIP 02215. The two sanity checks are not to be registered.

## 2. Proposal line

### dana-farber-data-science: accepted, Boston

**Link path.**
- The record's `website_url` page (https://www.dana-farber.org/research/departments-centers/data-science) has a body link "Visit our website to learn more about our team, research, events and careers." It points to http://ds.dfci.harvard.edu/, which redirects to https.
- That site's main navigation links "Contact & Directions" at https://ds.dfci.harvard.edu/about-us/contact/.
- So the page is the unit's own site, reached through links only.

**Block (main body of the Contact & Directions page).**
- Opening sentence: "The Department of Data Science is located in Boston’s Longwood Medical Area." It goes on to say the offices are in three buildings, all within a 10-minute walk of Dana-Farber's main entrance at 450 Brookline Ave.
- Under "Address & Directions", each building has its own pair of lines:
  - **Center for Life Sciences:** the "Mailing Address" is Dana-Farber, 450 Brookline Ave, with a room code, Boston, MA 02215. The "Physical Location" is "3 Blackfan Circle", a floor, "Boston, MA 02215".
  - **Longwood Center:** the "Mailing Address" is Dana-Farber, 450 Brookline Ave, with room codes, Boston, MA 02215. The "Physical Location" is "360 Longwood Avenue", a floor, "Boston, MA 02215".
- The proposal uses only the location sentence and the "Physical Location" lines. Those are explicitly physical, not mailing.

**Checks.**
- **Tie to the unit:** the department is named in the sentence, on its own site's Contact page.
- **City:** Boston is a municipality, agrees with ZIP 02215, and Longwood is a Boston neighbourhood. Both sanity geocodes return Boston city.
- **Second city or campus:**
  - The page names three buildings but lists only two. The location sentence covers all of them ("located in Boston’s Longwood Medical Area"), so they are all in one city.
  - The department's About page (https://ds.dfci.harvard.edu/about-us/about/) and home page give no other city, campus or move statement.
  - The Dana-Farber footer's "Locations" list (Longwood, Chestnut Hill, Brighton, Attleboro, and others) is institute-wide clinical sites, not this department's.
- **Record at the base:** `headquarters_area` is `{"city": null, "region": null, "country_code": null}`, evidence `[]`, `value_status.headquarters_area` "not_researched". `current_value` is copied exactly, in the same key order. `scripts/check_proposals.py` passes (1 candidate line).
- **New source `unit-page-dana-farber-data-science-contact`:**
  - The id is unused in `dataset/sources.json` at the base (1,683 entries).
  - The URL, normalised for scheme, `www.` and trailing slash, is not registered. It also appears in no other batch folder.
  - The title "Dana-Farber Cancer Institute Department of Data Science: Contact & Directions page" is unused, accurate (the page title is "Dana Farber Data Science | Contact & Directions") and plain.
  - The reuse line covers name, link, city and state.
- **Reused sources:** none. The website_url page (`org-page-dana-farber-data-science-home`) is only on the link path and is not cited as evidence, so its reuse line needs no change.
- **Locator:** a third person can find the sentence and both "Physical Location" pairs from it.
  - It omits floors and says the mailing lines are not used.
  - It carries no rooms, phones, emails or person's names. "Center for Life Sciences" and "Longwood Center" are not people's names.
  - The proposer's locator is kept.
- **reuse_basis and release_or_version:** both are fine. The sha256 prefix in release_or_version is the proposer's fetch; mine differs only because of the WordPress nonce (see the fetch-log note).

## 3. Held lines: spot-check (6 lines)

I agree with all six holds.

| record | pages I read | what I found | hold |
|---|---|---|---|
| bc-carroll | Carroll School home, Contact, Visit | See below. | Right (owner-decision candidate) |
| bc-economics | Economics Contact; BC Maps & Directions | See below. | Right (owner-decision candidate) |
| bc-math | Math home; Math Contact | See below. | Right |
| bc-chemistry | Chemistry Contact; geocoder | See below. | Right |
| dana-farber-cancer-biology | Cancer Biology department page | See below. | Right |
| bc-physics | Physics Contact | The "Campus Address" is a building and room with no street. "140 Commonwealth Ave, Chestnut Hill, Mass. 02467-3804" is under "Mailing Address", which confirms the sibling mailing label behind the 140 Commonwealth holds. The "Rideshare Address" (231 Beacon St.) is a drop-off point with an accessible route to Higgins Hall, not the department's address. | Right |

**bc-carroll.**
- **Contact page.** The block "Contact the Carroll School" gives the school name, Fulton Hall, "140 Commonwealth Avenue", "Chestnut Hill, MA 02467". The footer is the same with ZIP+4 02467-3809. Physics labels that street line "Mailing Address", so rule 3 bars this unlabelled copy.
- **Visit page.**
  - **Home sentence:** "Our Home: Fulton Hall", "located on the south side of Gasson Quad in the heart of Boston College's Chestnut Hill campus". This gives a campus but no city.
  - **GPS note:** "Boston College is located in the Chestnut Hill neighborhood of Newton, Massachusetts". The sentence is about the university, not the school.
  - **Garage address:** the same page gives the Beacon Street Garage as "Beacon and Chestnut Hill Drive, Brighton, MA 02135", which is Boston. So "Chestnut Hill campus" does not settle the municipality by itself.
- **Owner context (not evidence under the current rules).** The Visit page ties two addresses to reaching Fulton Hall, and both geocode to Newton:
  - "Main Gate: Use 140 Commonwealth Avenue, Chestnut Hill, MA". The walking directions run from the Main Gate down Linden Lane, past Gasson Hall, through the Quad to Fulton Hall. Batch 95's geocode of 140 Commonwealth Avenue returned Newton city.
  - The rideshare drop-off, "140 Beacon Street, Chestnut Hill, MA 02467 for drop off at either Cushing or Fulton Halls". My geocode today returns one match in Newton city.
  - These are an entrance and a drop-off point shared by two buildings, not the school's address, so the proposer was right not to use them.
  - The proposer's note mentions the drop-off but not that the same page gives 140 Commonwealth Avenue as the Main Gate. The owner may want that detail when deciding whether such addresses can count.

**bc-economics.**
- **Contact block:** "Economics Department", "Boston College", "Maloney Hall", "140 Commonwealth Avenue", "Chestnut Hill, Mass. 02467-3859". This is BC's mailing format, building plus 140 Commonwealth plus a department ZIP+4, and siblings label it mailing.
- **Location sentence:** the department "is located on the third floor of Maloney Hall on Boston College's main campus". It gives no city.
- **Maps & Directions page:** says the main campus is "located in the picturesque Chestnut Hill neighborhood of Newton". The page does not name the department, so rule 2 rules it out, and the main campus touches the Boston line (garage in Brighton).
- The hold is right; this is the same owner decision as bc-carroll.

**bc-math.**
- **Contact page:** "The Math Department is located on the fifth floor of Maloney Hall on Boston College's main campus." The block reads "Maloney Hall, Fifth Floor / Boston College / Chestnut Hill, Mass. / 02467-3806".
- **Home page unit block:** the same, with "Chestnut Hill, MA 02467-3806".
- There is no street line, so there is nothing to geocode, and Chestnut Hill is not a municipality. The 140 Commonwealth line on the home page is in the Morrissey College footer, which does not name the department.
- The hold is right.

**bc-chemistry.**
- **Contact page:** the department's only street block, "Department of Chemistry / Merkert Center / Boston College / 2609 Beacon Street / Chestnut Hill, MA 02467-3860", sits directly under "Mailing & Shipping address:". It is followed by "(Please specify name and room number on all correspondence and deliveries.)". Rule 3 bars it.
- **Geocoder:** both of the proposer's queries return 0 matches, with response hashes identical to the proposer's.
- The hold is right. Batch 95's lead (2609 Beacon Street with postal city Boston matched Boston city) is moot while the only source line is labelled mailing and shipping.

**dana-farber-cancer-biology.**
- **Department page body:** research areas, faculty links and a "Contact Cancer Biology" note asking readers to email one named person. That is a person's contact, not a location.
- **Footer:** the only address is the institute-wide "450 Brookline Avenue, Boston, MA 02215", which does not name the department. The footer also lists nine institute locations.
- The '| Boston, MA' text is in the subject line of a share-by-email link template, not a department statement. The page links no department website, unlike Data Science.
- The hold is right.

## Locator overrides

```json
{}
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
