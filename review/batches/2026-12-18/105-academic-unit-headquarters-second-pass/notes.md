# Batch 105: academic-unit headquarters_area, second pass (proposer notes)

**1 proposal and 13 holds, covering all 14 targets** (12 Boston College units, 2 Dana-Farber Cancer Institute departments, all held in batch 95). Base `ea0311861cd9ef659077a9f430f9b8227ac05ec2` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, unchanged from start to end of this run). The one proposed record (dana-farber-data-science) has `headquarters_area` all null with no evidence and `value_status.headquarters_area` "not_researched" at that base. All 14 targets are all null and not_researched there.

- Proposed: **Boston 1** (dana-farber-data-science). Region "Massachusetts", country_code "US".
- Held: all 12 Boston College units and dana-farber-cancer-biology.
- Geocoder: 2 queries (bc-chemistry, both no match). Neither supports a proposal, so `extra-evidence.json` is `{}`.
- `scripts/check_proposals.py` passes: 1 candidate line.
- `current_value` is the record's all-null object `{"city": null, "region": null, "country_code": null}`, as this pass's brief asks. Batch 95 wrote `null`.

## Read this first

1. **dana-farber-data-science → Boston.** The record's website_url page links "Visit our website…" to the department's own site, http://ds.dfci.harvard.edu/ (redirects to https). That site's navigation links "Contact & Directions" at https://ds.dfci.harvard.edu/about-us/contact/.
   - The page says the department is located in Boston's Longwood Medical Area.
   - It lists two "Physical Location" lines, both "Boston, MA 02215": 3 Blackfan Circle (Center for Life Sciences) and 360 Longwood Avenue (Longwood Center).
   - The separate "Mailing Address" lines (450 Brookline Ave) were not used.
   - The page says the offices are in three buildings but names only two. The location sentence covers the whole department, so the value is one city.
2. **bc-chemistry: the address is now labelled mailing.** Batch 95 held this line on the geocoder alone. Today the department's Contact page (fetched 17:18:25Z, sha256 prefix d1f4b137a534) puts the 2609 Beacon Street block under "Mailing & Shipping address:". So rule 3 bars it whatever the geocoder says.
   - As the coordinator expected, I ran the original spelling and one alternative. Both returned no match. They are logged below but cited nowhere.
3. **Owner-decision candidates on Boston College (held, not proposed).** The coordinator's host note says a BC value needs a department-specific street address that is not labelled mailing, plus a single geocoder match. None of the 12 units has one. Two patterns come close:
   - **bc-carroll.** The school's own Visit page (https://www.bc.edu/content/bc-web/schools/carroll-school/about/visit.html) calls Fulton Hall the school's home and places it "in the heart of Boston College's Chestnut Hill campus". Its GPS note says "Boston College is located in the Chestnut Hill neighborhood of Newton, Massachusetts".
     - That sentence names the university, not the school.
     - The same page gives the Beacon Street Garage a "Brighton, MA 02135" (Boston) address, and batch 95's reviewer placed 2609 Beacon Street and 2150 Commonwealth Ave in Boston city. So "Chestnut Hill campus" does not settle the municipality.
   - **bc-economics and bc-math.** The unit's own Contact page puts the department in Maloney Hall "on Boston College's main campus". The BC Maps & Directions page linked from it says the main campus is "located in the picturesque Chestnut Hill neighborhood of Newton".
     - That parent page does not name the department (rule 2).
     - The main campus straddles the Boston line, as above.
   - If the owner wants building-level evidence, the official BC campus map is an ArcGIS Experience app. It is linked from https://www.bc.edu/content/bc-web/about/maps-and-directions.html as "Chestnut Hill Campus", on experience.arcgis.com. It is JavaScript-only and was not fetched. It would place buildings, not departments, so it falls under the pending building-directory decision.
4. **Rideshare and garage addresses are not unit addresses.** Physics' "Rideshare Address" (231 Beacon St.) and Carroll's rideshare drop-off (140 Beacon Street, for two buildings) are drop-off points, so I did not use them. The same goes for the garage addresses on the Carroll Visit and BC Maps pages (1103 House Road, Chestnut Hill; Beacon St at Chestnut Hill Drive, Brighton).

## Rules applied

- The value is the physical municipality, with the state written out.
- Never used: blocks labelled mailing or shipping. That includes an unlabelled copy of BC's 140 Commonwealth Avenue line. On 2026-12-20 I refetched three sibling pages that label it: Physics Contact ("Mailing Address"), Biology About ("Mailing Address") and Psychology and Neuroscience Contact ("Department Mailing Address").
- A building, room or campus with no street and no city is held.
- A parent page counts only if it names the unit and gives its location. University-wide "BC is in Newton" sentences were not used for any department.
- Several buildings in one city are fine. Longwood counts as Boston.
- The locator keeps street and city lines only. No floors, rooms, phones, emails or people's names were copied.

## Fetch log

- `curl -L` GET with a generic desktop Chrome User-Agent, Accept and Accept-Language. No contact details in any header.
- One request at a time, with at least 1.2 s before each. No browser. sec.gov and the bot-checked MIT/Harvard hosts were not touched.
- **40 page requests**, 2026-12-20 17:18:19 to 17:22:42 UTC. All returned HTTP 200 with no 403, 429, bot check, CAPTCHA or login wall.
  - Hosts: www.bc.edu (33), www.dana-farber.org (5), ds.dfci.harvard.edu (2).
  - Three redirects: Morrissey "Visit" to BC Admission's Visit page; BC "Maps & Directions" (maps-directions-r) to about/maps-and-directions; http://ds.dfci.harvard.edu/ to https.
- Pages per unit (limit 6):
  - 1 page: bc-carroll-mo.
  - 2 pages: bc-physics, bc-carroll-bls.
  - 3 pages: bc-chemistry, bc-biology, bc-psychology-neuroscience, bc-sociology, bc-eesc, bc-math, bc-political-science, bc-carroll, dana-farber-data-science.
  - 4 pages: bc-economics, dana-farber-cancer-biology.
  - The Carroll School Contact and Visit copies fetched for bc-carroll were also read for bc-carroll-bls and bc-carroll-mo, without refetching.
- Byte-identical to batch 95's hashes: the BC Economics, EESC and Sociology Contact pages and the Carroll School home page.
- Scratch copies are in <scratch>/prop-105/pages/, with <scratch>/prop-105/fetchlog.tsv.
- Pages were read with a stdlib HTMLParser (`python3 -I`) that skips script, style, svg and noscript and marks header, nav, footer and main. Each block was then read by eye.

| UTC | URL | HTTP | redirect | sha256 prefix |
|---|---|---|---|---|
| 17:18:19 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | 200 | none | 3abec40a3539 |
| 17:18:25 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about/contact.html | 200 | none | d1f4b137a534 |
| 17:18:36 | https://www.bc.edu/bc-web/about/maps-and-directions.html | 200 | none | e467f6e30a90 |
| 17:18:52 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology.html | 200 | none | 6cc77acb5179 |
| 17:18:56 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology/about.html | 200 | none | 71733986af29 |
| 17:19:01 | https://www.bc.edu/content/bc-web/schools/morrissey/sites/visit.html | 200 | to https://www.bc.edu/content/bc-web/admission/visit.html.html | 775e3d524065 |
| 17:19:06 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html | 200 | none | c5689a55ad00 |
| 17:19:09 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics/about/contact.html | 200 | none | 9a6cbcb39a5a |
| 17:19:16 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience.html | 200 | none | bcb9e6309a10 |
| 17:19:20 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience/about/contact.html | 200 | none | 3157c02a0123 |
| 17:19:26 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience/about.html | 200 | none | b90d9f3003b6 |
| 17:19:30 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology.html | 200 | none | 4f4c14b51766 |
| 17:19:35 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about/contact.html | 200 | none | 3f36e5b818d6 |
| 17:19:39 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about.html | 200 | none | f86304f340f2 |
| 17:19:43 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/economics.html | 200 | none | 804d6024a908 |
| 17:19:47 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/economics/about/contact.html | 200 | none | 990c394e315f |
| 17:20:05 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/economics/about.html | 200 | none | 3b2471ecb4b5 |
| 17:20:06 | https://www.bc.edu/content/bc-web/about/maps-and-directions.html | 200 | none | e467f6e30a90 |
| 17:20:12 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc.html | 200 | none | 6443c1c30d5a |
| 17:20:16 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about/contact.html | 200 | none | 4716200f70d3 |
| 17:20:21 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about.html | 200 | none | cd7abc60eac6 |
| 17:20:25 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | 200 | none | 61c1e60f142e |
| 17:20:29 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about/contact.html | 200 | none | 6acf001ec4a7 |
| 17:20:34 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about.html | 200 | none | 0fe8e23592b4 |
| 17:20:38 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/political-science.html | 200 | none | 4e2f05a8c1bb |
| 17:20:43 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/political-science/about/contact.html | 200 | none | 007f722a6f8b |
| 17:20:45 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/political-science/about.html | 200 | none | d54f1b260879 |
| 17:20:49 | https://www.bc.edu/content/bc-web/schools/carroll-school.html | 200 | none | 7bb280c7025b |
| 17:20:53 | https://www.bc.edu/content/bc-web/schools/carroll-school/about/contact.html | 200 | none | 64d33646f478 |
| 17:20:58 | https://www.bc.edu/content/bc-web/schools/carroll-school/about/visit.html | 200 | none | 904d9387cf4e |
| 17:21:19 | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 200 | none | 50e21df193ac |
| 17:21:30 | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 200 | none | 47048a727ff5 |
| 17:21:36 | https://www.bc.edu/content/bc-web/resources/maps-directions-r.html | 200 | to https://www.bc.edu/content/bc-web/about/maps-and-directions.html | e467f6e30a90 |
| 17:21:48 | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | none | 80f5ba0ae87d |
| 17:22:09 | https://www.dana-farber.org/research/departments-centers | 200 | none | 7894a22838c6 |
| 17:22:14 | https://www.dana-farber.org/research/departments-centers/data-science | 200 | none | cd7c6ecf28bb |
| 17:22:19 | http://ds.dfci.harvard.edu/ | 200 | to https://ds.dfci.harvard.edu/ | 05ce4a30be79 |
| 17:22:23 | https://ds.dfci.harvard.edu/about-us/contact/ | 200 | none | c3ab7250d599 |
| 17:22:37 | https://www.dana-farber.org/research/departments-centers/cancer-biology/faculty | 200 | none | 0707e33ef105 |
| 17:22:42 | https://www.dana-farber.org/contact | 200 | none | 9daa9096cb86 |

## Geocoder log

Endpoint: `https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json`. Responses are in <scratch>/prop-105/geo/ (geolog.tsv beside them).

| query | time (UTC) | sha256 prefix | result | used |
|---|---|---|---|---|
| 2609 Beacon Street, Chestnut Hill, MA 02467 | 2026-12-20 17:22:54 | 3a835f561687 | 0 matches (same hash as batch 95's query) | no: bc-chemistry held (the address is labelled mailing and shipping) |
| 2609 Beacon St, Chestnut Hill, MA 02467 | 2026-12-20 17:22:56 | 434600809d70 | 0 matches | no: as above |

## Per-line address block used

- **dana-farber-data-science** → Boston. Source: https://ds.dfci.harvard.edu/about-us/contact/, fetched 17:22:23Z, HTTP 200, no redirect, sha256 prefix c3ab7250d599. Evidence is in the page body of "Contact & Directions":
  - the opening sentence placing the Department of Data Science in Boston's Longwood Medical Area;
  - the "Physical Location" lines for the Center for Life Sciences ("3 Blackfan Circle", "Boston, MA 02215") and the Longwood Center ("360 Longwood Avenue", "Boston, MA 02215").
  - No geocoder: Boston is a municipality and matches ZIP 02215.

## Needs browser rendering

None. Every page fetched was server-rendered HTML. The BC ArcGIS campus map (point 3 above) is a JavaScript app, but it was not fetched and is not a unit page.

## Leads from another run

None of the 14 targets carries `unreviewed_lead_from_another_run`.

## Holds (13; full reasons with URLs in held.json)

- **Street address labelled mailing (or shipping):**
  - bc-biology: About page, "Mailing Address".
  - bc-physics: Contact page, "Mailing Address"; the campus address is a building only.
  - bc-psychology-neuroscience: Contact page, "Department Mailing Address".
  - bc-chemistry: Contact page, "Mailing & Shipping address:"; geocoder also no match.
- **Unlabelled BC 140 Commonwealth Avenue line, the campus mailing line (rule 3):** bc-carroll, bc-economics, bc-eesc, bc-sociology.
- **Building only, no street or city:**
  - bc-math (postal locality but no street);
  - bc-political-science;
  - bc-carroll-bls and bc-carroll-mo (Fulton Hall room; the Carroll School pages name these departments only through people's offices).
- **No department location found:** dana-farber-cancer-biology. Its pages, Dana-Farber's departments directory and its Contact Us page give only the institute-wide address and do not place the department.

## Sources

- **new-sources.json (1):** `unit-page-dana-farber-data-science-contact` for https://ds.dfci.harvard.edu/about-us/contact/.
  - Title: "Dana-Farber Cancer Institute Department of Data Science: Contact & Directions page".
  - Reuse line as in the brief.
  - Checked against dataset/sources.json at the base: the id, title and URL are not there (scheme, `www.` and trailing slash normalised). The URL does not appear in any other folder under review/batches/.
- **reused-sources.json:** `{}`.
  - No cited URL is already registered, and the geocoder supports no proposal.
  - The record's website_url page, `org-page-dana-farber-data-science-home` (https://www.dana-farber.org/research/departments-centers/data-science), is only the link path to the department's own site. It is not cited as location evidence, so its reuse line needs no widening. For reference, its current line: "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text."
- **extra-evidence.json:** `{}`.
