# Batch 95: academic-unit headquarters_area by physical locality (proposer notes)

**24 proposals and 74 holds, covering all 98 targets** (the academic-unit records held or not attempted in batches 84 and 84b). Base `a459deb445daa22387875abfa45d506b52dc1242`. Every proposed record has `headquarters_area` all null, no evidence and `not_researched` at that base.

HEAD moved from `906f903` (the brief's base) to `a459deb` during the run (checkout of `dataset/2026-12-18-reviewed-batches-2` by another session; I did not change git state). The only new commits are 97d02ac and its merge a459deb (Boston College headquarters, batch 96). They add `census-geocoder-2026-12-18` to dataset/sources.json and change no academic-unit record. The proposals use `a459deb` as base, where the geocoder source already exists, so it is listed as reused, not new.

Proposed values: Boston 13, Newton 6, Cambridge 3, Grafton 2 (all region "Massachusetts", country_code "US"). **8 lines used the Census Geocoder** (6 Boston College units in Chestnut Hill → Newton; 2 Tufts Cummings School units in North Grafton → Grafton).

## Rules applied (owner decisions of 2026-12-18)

- City = verified physical municipality. Where the page's postal locality is not a municipality (Chestnut Hill, North Grafton), the street address was run through the Census Geocoder and the County Subdivision is used; the postal locality stays in the locator and in `ambiguity`. For Massachusetts the county subdivision is the municipality; no CDP was needed (Newton is also an Incorporated Place; 200 Westboro Road returns no place).
- No value from a block labelled mailing address, and none from a PO box.
- The block must name the unit or be the unit's own contact block on its own site. School- or university-wide footers that do not name the unit are held.
- Two cities or campuses for the unit: held. Boston neighbourhoods count as Boston.
- Locators quote institutional street and city lines; rooms, floors, phones, emails and people's names are omitted. Two building names that are a person's full name were also left out.
- `current_value` is `null`, copied from batch 84 and 84b proposals (the record itself holds the all-null object; batches 53/57/58 wrote the object form). Change both together if the reviewer prefers the object form.

## Fetch log

- `curl -L` GET, one page at a time with 0.5 s pauses, generic desktop Chrome User-Agent plus Accept and Accept-Language; no contact details in any header. No browser; sec.gov not fetched.
- Main run: the 94 record website_urls not on a host that bot-checked in batch 84, 2026-12-18 17:44:13 to 17:45:28 UTC. All HTTP 200; two same-site redirects (northeastern-pharm-sci, tufts-dental-bcts), both held. harvard-math, mit-be, mit-physics (Cloudflare) and mit-linguistics (nginx 403) were not refetched.
- Follow-up pages, 17:46:01 to 17:48:53 UTC, all HTTP 200: 9 BC department Contact pages and the BC Biology About page (linked from each website_url); and 14 contact/visit/offices pages linked from the website_url pages (Harvard Government, GSD Map & Directions, MIT Global Languages, Northeastern COS/COE/DMSB, BU Physics/BME/MSE/SE, 4 BU SPH departments). Two guessed BU SPH paths (global-health/contact/, health-law-policy-and-management/contact/) redirected to the Biostatistics contact page; not used for those units.
- Per page: html sha256 prefix in each proposal's `release_or_version`. Scratch copies: <scratch>/prop-95/pages/ (fetchlog.tsv beside it).
- Reading: stdlib HTMLParser (`python3 -I`) skipping script/style/svg, marking `<footer>`; regex for "City, ST ZIP" and city or campus words (Seattle, Charlotte, Nahant, Worcester, Atlanta, Allston, Longwood and so on), then reading each cited block by eye.

## Geocoder log

`https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json`, 2026-12-18 UTC. Responses saved in <scratch>/prop-95/geo/ (geolog.tsv beside it).

| query | time (UTC) | sha256 prefix | result |
|---|---|---|---|
| 140 Commonwealth Avenue, Chestnut Hill, MA 02467 | 17:47 | 3a645073957d | one match; County Subdivision 'Newton city'; Incorporated Place 'Newton city'. Same response hash as the accepted boston-college record evidence. |
| 245 Beacon Street, Chestnut Hill, MA 02467 | 17:47 | c2ac0549f9f7 | one match; County Subdivision 'Newton city'; Incorporated Place 'Newton city' |
| 2609 Beacon Street, Chestnut Hill, MA 02467 | 17:47 | 3a835f561687 | no match → bc-chemistry held |
| 200 Westboro Road, North Grafton, MA 01536 | 17:47 | a09e4179f479 | one match; County Subdivision 'Grafton town'; no place |
| 20 Wildlife Drive, North Grafton, MA 01536 | 17:47 | 31aa71bff7b0 | no match → tufts-vet-idgh held |

## Per-line address block used

- **bc-carroll** → Newton. https://www.bc.edu/content/bc-web/schools/carroll-school.html — site footer, location block naming the Carroll School of Management (Fulton Hall, Boston College): street line "140 Commonwealth Avenue", postal city line "Chestnut Hill, MA 02467-3809". Geocoder: yes.
- **bc-engineering** → Newton. https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering.html — page body, contact block just above the site footer naming the Engineering Department (Hayden Hall): street line "245 Beacon St." and postal city line "Chestnut Hill, MA 02467" (room omitted). Geocoder: yes.
- **bc-computer-science** → Newton. https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/contact.html — page body, "Contact" block naming the Computer Science Department, Boston College: street line "245 Beacon Street", postal city line "Chestnut Hill, Mass. 02467-3859". Geocoder: yes.
- **bc-economics** → Newton. https://www.bc.edu/content/bc-web/schools/morrissey/departments/economics/about/contact.html — page body, "Contact" block naming the Economics Department, Boston College (Maloney Hall): street line "140 Commonwealth Avenue", postal city line "Chestnut Hill, Mass. 02467-3859"; the paragraph below says the department is in Maloney Hall on Boston College's main campus. Geocoder: yes.
- **bc-eesc** → Newton. https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about/contact.html — page body, "Contact" block naming the Department of Earth and Environmental Sciences, Boston College (Devlin Hall): street line "140 Commonwealth Avenue", postal city line "Chestnut Hill, Massachusetts 02467" (room omitted). Geocoder: yes.
- **bc-sociology** → Newton. https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about/contact.html — page body, "Contact" block naming the Sociology Department, Boston College (McGuinn Hall): street line "140 Commonwealth Avenue", postal city line "Chestnut Hill, Mass. 02467" (room omitted). Geocoder: yes.
- **tufts-vet** → Grafton. https://vet.tufts.edu/ — site footer, "Contact" block naming Cummings School of Veterinary Medicine at Tufts University: street line "200 Westboro Road", postal city line "North Grafton, MA 01536". Geocoder: yes.
- **tufts-vet-cp** → Grafton. https://vet.tufts.edu/comparative-pathobiology — page body, "Contact Us" block naming the Department of Comparative Pathobiology, Cummings School of Veterinary Medicine at Tufts University: street line "200 Westboro Road", postal city line "North Grafton, MA 01536". Geocoder: yes.
- **bu-cds** → Boston. https://www.bu.edu/cds-faculty/ — site footer, block naming the Faculty of Computing & Data Sciences (Boston University): line "665 Comm Ave., Boston MA 02215".
- **bu-bme** → Boston. https://www.bu.edu/eng/academics/departments-and-divisions/biomedical-engineering/department-resources/contact-us/ — page body, "Contact Us" block naming the Department of Biomedical Engineering, Boston University: street line "44 Cummington Mall", city line "Boston, MA 02215" (room omitted).
- **bu-physics** → Boston. https://www.bu.edu/physics/about/contact/ — page body, "Contact Us" block naming the Department of Physics at Boston University: street line "590 Commonwealth Avenue", city line "Boston, MA 02215".
- **bu-sph-biostatistics** → Boston. https://www.bu.edu/sph/departments/biostatistics/contact/ — page body, "Contact Information" block on the Department of Biostatistics' own contact page (Crosstown Building): street line "801 Massachusetts Avenue", city line "Boston, MA 02118" (floor omitted).
- **bu-sph-chs** → Boston. https://www.bu.edu/sph/departments/community-health-sciences/contact/ — page body, block headed "Contact the Department of Community Health Sciences": street line "801 Massachusetts Avenue", city line "Boston, MA 02118" (building floor omitted).
- **bu-sph-envhealth** → Boston. https://www.bu.edu/sph/departments/environmental-health/contact/ — page body, block headed "Department of Environmental Health Contact" (Talbot Building): street line "715 Albany Street", city line "Boston, MA 02118" (wing omitted).
- **bu-sph-epi** → Boston. https://www.bu.edu/sph/departments/epidemiology/contact/ — page body, block headed "Department of Epidemiology Contact" (Talbot Building): street line "715 Albany Street", city line "Boston, MA 02118" (wings omitted).
- **harvard-government** → Cambridge. https://www.gov.harvard.edu/about/contact/ — page body, contact block naming the Department of Government, Harvard University (CGIS Knafel Building): street line "1737 Cambridge Street", city line "Cambridge, MA 02138".
- **harvard-gsd** → Cambridge. https://www.gsd.harvard.edu/about/visit-the-gsd-2/map-directions/ — page body, "Map & Directions" list of the school's locations, item 1 Gund Hall: street line "48 Quincy Street", city line "Cambridge, MA 02138"; every other listed GSD location also reads "Cambridge, MA 02138".
- **harvard-hms-bcmp** → Boston. https://bcmp.hms.harvard.edu/ — site footer of the department's own site, unlabelled address line: street line "240 Longwood Avenue" (room omitted), city line "Boston MA, 02115".
- **harvard-hms-cellbio** → Boston. https://cellbio.hms.harvard.edu/ — site footer of the department's own site, unlabelled address line: street line "240 Longwood Avenue,", city line "Boston MA, 02115".
- **harvard-hms-microbiology** → Boston. https://micro.hms.harvard.edu/ — site footer, block naming the Department of Microbiology: street line "77 Ave Louis Pasteur" (building and room omitted), city line "Boston MA 02115".
- **harvard-hms-sysbio** → Boston. https://sysbio.med.harvard.edu/ — page body just above the site footer, block naming the Department of Systems Biology: street line "210 Longwood Avenue" (building room omitted), city line "Boston MA, 02115".
- **mit-global-languages** → Cambridge. https://languages.mit.edu/contact-us/ — page body, "Contact Us": sentence giving where Global Languages headquarters is located, in Building 14 "at 160 Memorial Drive, Cambridge, MA." (room and floor omitted).
- **northeastern-cos** → Boston. https://cos.northeastern.edu/about/contact-information/ — page body, first block naming the "College of Science at Northeastern": street line "360 Huntington Avenue" (hall and room omitted), city line "Boston, MA 02115".
- **northeastern-dmsb** → Boston. https://damore-mckim.northeastern.edu/offices-and-locations/ — page body, "Office of the Dean" block (Dodge Hall, Northeastern University): street line "360 Huntington Avenue", city line "Boston, Massachusetts 02115"; every office on the page has the same city line.

## Points for the reviewer

1. **140 Commonwealth Avenue (bc-carroll, bc-economics, bc-eesc, bc-sociology).** This is Boston College's institutional street address, and it is the address behind the accepted Newton value on the boston-college record (same geocoder response). These four blocks do not label it a mailing address. But the Biology About page, the Physics Contact page and the Psychology and Neuroscience Contact page label the same street line "Mailing Address", so those three are held. Please decide whether the unlabelled blocks are acceptable as location evidence. If not, reject these four; the two 245 Beacon Street lines (bc-engineering, bc-computer-science) do not depend on this.
2. **bu-sph-biostatistics:** the block does not repeat the department name. It sits on the department's own /contact/ path with the department's email, and the page's Related menu names Biostatistics. Guessed /contact/ paths for two sibling departments redirect here, which is why those two are held.
3. **northeastern-cos:** the college's own contact block is Boston and every department block on the page is Boston. The college's MES department also works at Nahant (held in batch 84 for that department). I treated that as a department research site, not a second college campus.
4. **harvard-hms-cellbio** and **harvard-hms-bcmp:** unlabelled footer addresses on the units' own sites (batch 84b's HMS pattern). Both are 240 Longwood Avenue; cellbio gives no room.
5. **harvard-gsd:** cites the Map & Directions page, not the building-hours block batch 84b rejected; every GSD location listed there is Cambridge, MA 02138.
6. **bu-cds:** the footer block names the unit; batch 84 missed it because the city line has no comma ("Boston MA 02215").
7. Seven cited URLs are already some record's `website_url` value (the same unit's own record, and tufts-vet's on sibling records). None is in dataset/sources.json.

## Sources

**new-sources.json:** 22 entries keyed `org-page-<record_id>-location`, source_type `official_organization_page`, checked_on 2026-12-18. Reuse line: "Name, link, and the unit's city and state from the address block named in the locator (street address kept only as location evidence); no other page text." No id collides with dataset/sources.json, and no URL is registered there or in another 2026-12-18 batch's new-sources (scheme, www and trailing slash normalised).

**reused-sources.json:** 3 ids already in dataset/sources.json.

- `census-geocoder-2026-12-18` (added by commit 97d02ac for the boston-college record). It is not added again. Current reuse line: "Matched address and the state, county, county subdivision and incorporated or census-designated place names and GEOIDs returned for the institutional address named in the locator only; no other returned geographies used. U.S. government public data." It already covers this use, so it needs no widening. The 8 geocoder entries are in extra-evidence.json.
- `org-home-bc-carroll` (https://www.bc.edu/content/bc-web/schools/carroll-school.html)
  - current: "Name, link and a short paraphrased self-description (page meta description) only; no other page text."
  - widened: "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state (and street address as location evidence) only; no other page text."
- `org-home-bc-engineering` (https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering.html)
  - current: "Name, link and a short paraphrased self-description (page meta description) only; no other page text."
  - widened: "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state (and street address as location evidence) only; no other page text."

## Holds (74; reasons in held.json)

- Mailing-labelled or street-less BC blocks: bc-biology, bc-physics, bc-psychology-neuroscience, bc-math, bc-political-science, bc-carroll-bls, bc-carroll-mo. No geocoder match: bc-chemistry, tufts-vet-idgh.
- Two cities or campuses: 8 SEAS, harvard-scrb, mit-hst, bu-ssw, northeastern-bouve, -csd, -nursing, -khoury, -mes, -coe, tufts-engineering, tufts-medicine.
- Parent-wide footer only, with no unit block found: BU ENG (ece, me, mse, se), BU SPH (globalhealth, hlpm), 5 Questrom, 2 Dana-Farber, 5 MIT Sloan groups, mit-dusp, 6 Tufts engineering, 5 Tufts medicine, tufts-dental-bcts, 8 UMass Boston (their unit blocks give a building only), harvard-hsph-iid, harvard-hsph-molecular-metabolism (Location block has no city line), northeastern-pharm-sci (school mailing address).
- Bot-checked hosts from batch 84, not retried: harvard-math, mit-be, mit-physics, mit-linguistics.
- Next leads: Tufts engineering and medicine departments' own contact pages; BU ECE/ME department pages; MIT DUSP contact; the BC Chemistry address with an alternate geocoder form (Merkert Center).
