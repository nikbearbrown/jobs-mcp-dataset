# Batch 95 review notes: academic-unit headquarters_area by physical locality, 2026-12-18

Reviewer: independent reviewer. I fetched every cited page and reran every geocoder query myself. I did not open the proposer's scratch folder. I wrote only `verdicts.jsonl` and this file. I changed no records, sources, receipts, scripts or git state.

## Summary

**19 accepted, 5 needs_more_evidence, 0 rejected, 0 conflict** (24 lines).

- **Needs more evidence (5):**
  - The four Boston College lines that cite 140 Commonwealth Avenue: bc-carroll, bc-economics, bc-eesc and bc-sociology. That street line is BC's campus-wide mailing address, not the named building's own street.
  - harvard-hms-cellbio. The department's own Contact Us page labels the footer address "Our mailing address".
- **Accepted (19):** every value matches the unit's own address block on the cited page, and every record is all-null and `not_researched` at HEAD a459deb.

Before applying:

1. **Drop the four BC 140 Commonwealth Avenue entries from `extra-evidence.json`** (bc-carroll, bc-economics, bc-eesc, bc-sociology). Their lines are not accepted. Use the replacement locators in section 6 for the other four entries.
2. **Do not widen `org-home-bc-carroll`.** Its line is held. Do widen `org-home-bc-engineering`; the exact text is in section 7.
3. **Avoid double registration with pending batch 94.** Batch 94 (academic-unit descriptions, no verdicts yet) registers the same two URLs as two of this batch's new sources:
   - `https://vet.tufts.edu/comparative-pathobiology`: `org-page-tufts-vet-cp-home` (94) and `org-page-tufts-vet-cp-location` (95).
   - `https://sysbio.med.harvard.edu/`: `org-page-harvard-hms-sysbio-home` (94) and `org-page-harvard-hms-sysbio-location` (95).

   Whichever batch applies second must reuse the id already registered and widen its reuse line, using the merged text in section 7. Don't register the same URL twice.
4. **`current_value`** is `null` while the record holds the all-null object. This matches the batch 84 and 84b proposals; leave it unless the apply script rejects it.

## 1. Method

- **Repository:** branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `a459deb445daa22387875abfa45d506b52dc1242`. This equals the proposals' `base_commit`. HEAD moved to `891cbfd` at the end of the review (1a278d2 and merge 891cbfd, batch 91 lab descriptions). I re-ran the checks there: none of the 24 records changed, none of the 22 new ids or URLs is now in dataset/sources.json, and the three reused reuse lines are unchanged.
- **Fetching:** `curl -L` GET with a generic desktop Chrome User-Agent, `Accept` and `Accept-Language`, and no contact details in any header. Pages were fetched one at a time, about 0.6 s apart. No browser was used, and sec.gov was not fetched.
- **Main run:** the 24 cited URLs, 2026-12-18 17:54:20 to 17:54:40 UTC.
  - All returned HTTP 200 at the cited URL itself, with no redirect and no bot check.
  - 16 html hashes are byte-identical to the proposer's prefixes. Eight differ: harvard-government, the three HMS Drupal sites (bcmp, cellbio, microbiology), mit-global-languages, northeastern-cos and northeastern-dmsb. These pages carry dynamic tokens; the address blocks read the same as the proposer's locators.
- **Reviewer-only checks (not cited as evidence),** 17:55 to 18:00 UTC, all HTTP 200:
  - three BC sibling pages: Biology About, Physics Contact, and Psychology and Neuroscience Contact;
  - the Cell Biology Contact Us and About Us pages, the BCMP Directions page and the Systems Biology Contact Us page;
  - the Tufts Cummings Visits & Tours page;
  - six held units' website_urls.
- **Reading:** a stdlib HTMLParser (`python3 -I`) that skips script, style and SVG and marks header, nav and footer regions. On each page I read every block with a street address or "City, ST" by eye, and grepped for "mailing" and for campus or city words.
- **Geocoder:** `https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress`, benchmark `Public_AR_Current`, vintage `Current_Current`.

  | query | time (UTC) | sha256 | result |
  |---|---|---|---|
  | 140 Commonwealth Avenue, Chestnut Hill, MA 02467 | 17:56:39 | 3a645073957dbadc… (= proposer) | Place and County Subdivision 'Newton city' (2545560 / 2501745560), Middlesex County (25017) |
  | 245 Beacon Street, Chestnut Hill, MA 02467 | 17:56:40 | c2ac0549f9f7ddc1… (= proposer) | Place and County Subdivision 'Newton city' (2545560 / 2501745560), Middlesex County (25017) |
  | 200 Westboro Road, North Grafton, MA 01536 | 17:56:42 | a09e4179f4793e8a… (= proposer) | County Subdivision 'Grafton town' (2502726430), no place, Worcester County (25027) |
  | 2150 Commonwealth Avenue, Brighton, MA 02135 (boundary check) | 17:57–17:58 | 2acf0e863a1c9c79… | 'Boston city' |
  | 2609 Beacon Street, Boston, MA 02467 (boundary check) | 17:57–17:58 | fb831fd8a85930fb… | one match '2609 BEACON ST, BOSTON, MA, 02135', 'Boston city' |

- **Scratch:** <scratch>/reviewer-95/ (pages/, extra/, held/, geo/, fetchlog.tsv, tools/).

## 2. Tally

| verdict | lines |
|---|---|
| accepted | 19 |
| needs_more_evidence | 5 |
| rejected | 0 |
| conflict | 0 |

All accepted values have region "Massachusetts" and country_code "US".

| city | accepted | units |
|---|---|---|
| Boston | 12 | bu-cds, bu-bme, bu-physics, bu-sph-biostatistics, bu-sph-chs, bu-sph-envhealth, bu-sph-epi, harvard-hms-bcmp, harvard-hms-microbiology, harvard-hms-sysbio, northeastern-cos, northeastern-dmsb |
| Cambridge | 3 | harvard-government, harvard-gsd, mit-global-languages |
| Newton | 2 | bc-engineering, bc-computer-science |
| Grafton | 2 | tufts-vet, tufts-vet-cp |
| (needs more evidence) | 5 | bc-carroll, bc-economics, bc-eesc, bc-sociology (proposed Newton); harvard-hms-cellbio (proposed Boston) |

## 3. Decisions on the proposer's flagged points

**(1) 140 Commonwealth Avenue (bc-carroll, bc-economics, bc-eesc, bc-sociology): not accepted. Verdict: needs_more_evidence.**

- **BC uses 140 Commonwealth Avenue as its campus postal address.** I checked three BC sibling pages:
  - **Physics Contact:** the page separates a "Campus Address" (Department of Physics, Higgins Hall and a room, with no street) from a "Mailing Address" (Department of Physics, Boston College, 140 Commonwealth Ave, Chestnut Hill).
  - **Biology About:** the same street line is labelled "Mailing Address".
  - **Psychology and Neuroscience Contact:** "McGuinn 300, 140 Commonwealth Ave" is labelled "Department Mailing Address". That is the same building-plus-140 format as the sociology block, and the same building.
- **These four blocks are that mailing format.** Each gives building name (and room), then 140 Commonwealth Avenue, then Chestnut Hill. The missing label does not make it a physical street.
- **The geocoder doesn't place the buildings.** It locates the 140 Commonwealth Ave address range (Newton). It says nothing about where Fulton, Maloney, Devlin or McGuinn Hall stand.
- **The city line runs through this area.** ZIP 02467 "Chestnut Hill" spans Boston and Newton here:
  - 2609 Beacon Street (the street address the proposer took from BC Chemistry's contact page) matches in Boston city, about 170 m from the 245 Beacon St match.
  - 2150 Commonwealth Ave matches in Boston city, about 470 m from 140 Commonwealth Ave.
- **What would settle it.** Newton may well be right, but these lines need building-level physical evidence: an official BC page giving each building's own street address or coordinates, then the geocoder (or its coordinates endpoint).
- **Why this differs from the boston-college record.** That record's Newton value rests on IPEDS ADDR for the institution itself. It does not extend to every building.

**The two 245 Beacon Street lines (bc-engineering, bc-computer-science): accepted.**
- 245 Beacon Street is a building's own street. Both blocks name the unit, and the CS contact page lists the department's offices at 245 Beacon Street.
- No BC page I read labels 245 Beacon Street a mailing address.
- 245 is a Newton house number on Beacon Street (Boston's numbering there is in the 2600s), and the geocoder returns Newton city.

**(2) bu-sph-biostatistics: accepted, Boston.**
- The block does not repeat the department name. It is still the unit's own contact block on its own page:
  - the canonical URL is `/sph/departments/biostatistics/contact/`;
  - the "Related to Contact Information" menu sits under Academic Departments > Biostatistics;
  - the block carries the department's own email;
  - its street (Crosstown Building, 801 Massachusetts Avenue) differs from the SPH-wide footer (715 Albany Street).
- This meets the batch 84 rule. The two sibling holds (bu-sph-globalhealth, bu-sph-hlpm) are right, because their guessed /contact/ paths redirect to this page.

**(3) northeastern-cos: accepted, Boston.**
- The first block on the college's own contact page names the College of Science (dean's office, Richards Hall, 360 Huntington Avenue, Boston). All twelve department blocks on the page are Boston.
- The page never mentions Nahant. The Marine Science Center is a department research site: northeastern-mes stays held, since its own page puts its teaching and research at Nahant and elsewhere. The college's own block gives one city.
- "Global Campuses" in the nav and "our campuses" in the admissions note are university-level.
- This differs from the northeastern-coe and northeastern-khoury holds. Those units' own pages say they operate at other campuses.

**(4) harvard-hms-cellbio: needs_more_evidence. harvard-hms-bcmp: accepted.**
- **cellbio.** The home-page footer is unlabelled: "240 Longwood Avenue," / "Boston MA, 02115", with no room or name. But the department's own Contact Us page gives the same address under "Our mailing address" (Department of Cell Biology, Harvard Medical School, 240 Longwood Ave., Boston, MA 02115). Its About Us page gives no physical location.
  - On the unit's own site, then, this is a mailing address, and the owner rule bars a headquarters from it. Boston is very likely, because the HMS Quadrangle is in Boston, but the line needs an official statement of where the department physically sits.
- **bcmp.** Its footer gives a department room (C-213) at 240 Longwood Avenue, not HMS's central address. The department's own Directions page says it is primarily located in Building C on the HMS Quadrangle in the Longwood Medical Area. I found no mailing label.

**(5) harvard-gsd: accepted, Cambridge.**
- The Map & Directions list gives five GSD locations, all "Cambridge, MA 02138". The driving directions call Gund Hall "the GSD".
- The building-hours block that batch 84b rejected (it has a mistyped ZIP, 02318) is elsewhere on the page and is not the evidence.

**(6) bu-cds: accepted, Boston.**
- The footer block names the Faculty of Computing & Data Sciences, with its own building at "665 Comm Ave., Boston MA 02215". That follows the batch 84 BU footer convention.

**Other lines.**
- **tufts-vet and tufts-vet-cp: accepted, Grafton.**
  - The school's own footer Contact block and the department's own Contact Us block give 200 Westboro Road, North Grafton. The school's Visits & Tours page gives the same address under "Coming to Campus", with no mailing label.
  - The footer's clinic list (for example Tufts at Tech) is branch sites, not a second campus or headquarters.
  - The geocoder returns County Subdivision 'Grafton town' with no place, so the value is Grafton, with "North Grafton" kept in the evidence.
- **mit-global-languages: accepted, Cambridge.** The page states where the headquarters is located (160 Memorial Drive, Cambridge, MA) and gives the mailing address separately. The value rests on the headquarters sentence; both are Cambridge.
- **northeastern-dmsb: accepted, Boston.** The school's own Offices & Locations page gives the Office of the Dean in Dodge Hall, Boston, and every office listed is Boston.
- **Privacy:** no line's locator or summary carries a room number, phone number, email address or person's name. Building names that are a person's full name were left out by the proposer and by me.

## 4. Held lines: spot-check (7 lines)

I agree with all seven holds below.

| record | check | result |
|---|---|---|
| bc-physics | Contact page | "Campus Address" is a building only; 140 Commonwealth Ave is labelled "Mailing Address". Hold right. |
| bc-biology | About page | 140 Commonwealth Avenue is labelled "Mailing Address". Hold right. |
| bc-psychology-neuroscience | Contact page | "Department Mailing Address". Hold right. |
| harvard-seas | website_url | The footer gives 150 Western Ave, Allston, MA and 29 Oxford Street, Cambridge, MA, so two cities. Hold right. |
| bu-ssw | website_url | "Visit our Boston campus … or our Worcester Hybrid campus", so two campuses. Hold right. |
| tufts-engineering | website_url | "Atlanta Campus" menu item plus the Medford footer. Hold right. |
| umass-boston-physics | website_url | The unit block gives the Wheatley Building only; the city appears only in the university footer. Hold right under the unit-block rule. |

Also seen: northeastern-mes's page places fieldwork and research at Nahant, MA (and Panama and Washington state), so its hold stays. bc-chemistry's website_url page shows only the BC footer (140 Commonwealth Avenue).

**Lead for the next pass on bc-chemistry.** My boundary geocode of "2609 Beacon Street, Boston, MA 02467" matched '2609 BEACON ST, BOSTON, MA, 02135' in Boston city. The chemistry department may therefore be in Boston, not Newton. The next pass needs an official source tying that street to the department's building and the geocoder rerun with that input. Don't assume Newton for all BC units.

## 5. Locator overrides

The other 22 lines keep the proposer's locator, which matches the page.

```json
{
 "harvard-gsd": "page body, \"Map & Directions\" list of the school's locations, item 1 Gund Hall: street line \"48 Quincy Street\", city line \"Cambridge, MA 02138\"; every other listed GSD location also reads \"Cambridge, MA 02138\", and the driving directions call Gund Hall \"the GSD\"",
 "mit-global-languages": "page body, \"Contact Us\": the sentence giving where Global Languages headquarters is located, \"at 160 Memorial Drive, Cambridge, MA.\" (room and floor omitted; the separate mailing address below it is not used)"
}
```

## 6. Extra-evidence overrides

Apply only these four entries; drop bc-carroll, bc-economics, bc-eesc and bc-sociology. The replacements name the endpoint path, the matched address and the GEOIDs, as the batch 96 review suggested. The proposer's own locators for these four are accurate and also acceptable.

```json
{
 "bc-engineering": {
  "source_id": "census-geocoder-2026-12-18",
  "locator": "geocoder/geographies/onelineaddress, address '245 Beacon Street, Chestnut Hill, MA 02467' (street and postal city from the cited page), benchmark Public_AR_Current, vintage Current_Current, queried 2026-12-18 (response sha256 c2ac0549f9f7ddc1…): one match '245 BEACON ST, CHESTNUT HILL, MA, 02467'; Incorporated Places 'Newton city' (GEOID 2545560); County Subdivisions 'Newton city' (GEOID 2501745560); Counties 'Middlesex County' (GEOID 25017); States 'Massachusetts' (GEOID 25)"
 },
 "bc-computer-science": {
  "source_id": "census-geocoder-2026-12-18",
  "locator": "geocoder/geographies/onelineaddress, address '245 Beacon Street, Chestnut Hill, MA 02467' (street and postal city from the cited page), benchmark Public_AR_Current, vintage Current_Current, queried 2026-12-18 (response sha256 c2ac0549f9f7ddc1…): one match '245 BEACON ST, CHESTNUT HILL, MA, 02467'; Incorporated Places 'Newton city' (GEOID 2545560); County Subdivisions 'Newton city' (GEOID 2501745560); Counties 'Middlesex County' (GEOID 25017); States 'Massachusetts' (GEOID 25)"
 },
 "tufts-vet": {
  "source_id": "census-geocoder-2026-12-18",
  "locator": "geocoder/geographies/onelineaddress, address '200 Westboro Road, North Grafton, MA 01536' (street and postal city from the cited page), benchmark Public_AR_Current, vintage Current_Current, queried 2026-12-18 (response sha256 a09e4179f4793e8a…): one match '200 WESTBORO RD, NORTH GRAFTON, MA, 01536'; no incorporated or census-designated place; County Subdivisions 'Grafton town' (GEOID 2502726430); Counties 'Worcester County' (GEOID 25027); States 'Massachusetts' (GEOID 25)"
 },
 "tufts-vet-cp": {
  "source_id": "census-geocoder-2026-12-18",
  "locator": "geocoder/geographies/onelineaddress, address '200 Westboro Road, North Grafton, MA 01536' (street and postal city from the cited page), benchmark Public_AR_Current, vintage Current_Current, queried 2026-12-18 (response sha256 a09e4179f4793e8a…): one match '200 WESTBORO RD, NORTH GRAFTON, MA, 01536'; no incorporated or census-designated place; County Subdivisions 'Grafton town' (GEOID 2502726430); Counties 'Worcester County' (GEOID 25027); States 'Massachusetts' (GEOID 25)"
 }
}
```

## 7. Sources and exact reuse lines

**New sources (22).**
- None of the 22 URLs is in dataset/sources.json (scheme, `www.` and trailing slash normalised), and no id collides.
- Each is cited by exactly one line. All have source_type `official_organization_page`, checked_on 2026-12-18, and the reuse line "Name, link, and the unit's city and state from the address block named in the locator (street address kept only as location evidence); no other page text." That limits use as required.
- Four entries serve held lines and should not be registered now: org-page-bc-economics-location, org-page-bc-eesc-location, org-page-bc-sociology-location and org-page-harvard-hms-cellbio-location. (bc-carroll uses a reused id; see below.)
- **Collision with pending batch 94:** two URLs, listed in the Summary. Merged reuse line for whichever id survives:

```
Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and the unit's city and state from the address block named in the locator (street address kept only as location evidence); no other page text.
```

**Reused sources (3): exact reuse lines.**

- `census-geocoder-2026-12-18` stays unchanged. It already covers this use:

```
Matched address and the state, county, county subdivision and incorporated or census-designated place names and GEOIDs returned for the institutional address named in the locator only; no other returned geographies used. U.S. government public data.
```

- `org-home-bc-engineering` is widened (needed for the accepted bc-engineering line). I checked the current line in dataset/sources.json; it reads "Name, link and a short paraphrased self-description (page meta description) only; no other page text." Replace it with:

```
Name, link, a short paraphrased self-description (page meta description), and the unit's city and state (and street address as location evidence) only; no other page text.
```

- `org-home-bc-carroll` stays unchanged for now, because its line is held:

```
Name, link and a short paraphrased self-description (page meta description) only; no other page text.
```

## Files

- review/batches/2026-12-18/95-academic-unit-headquarters-physical-locality/verdicts.jsonl: 24 lines, in proposal order.
- review/batches/2026-12-18/95-academic-unit-headquarters-physical-locality/review-notes.md: this file.
