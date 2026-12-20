# Batch 101: lab headquarters_area, second pass (proposer notes)

**5 proposals and 57 holds, covering all 62 targets** (the Northeastern, Boston University and single-domain lab records that batch 58 held). Base `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c`; HEAD was unchanged at the start and the end of the run. Every proposed record has `headquarters_area` = all-null value, empty evidence and `review_status` null (not researched) at that base; `current_value` copies that all-null object.

Proposed values: Boston 4, Brookline 1 (all region "Massachusetts", country_code "US"). One line used the Census Geocoder (Allegretti Lab, Chestnut Hill → Brookline).

Look first at: points 1 to 4 under "Points for the reviewer".

## Rules applied

- This pass read up to five more pages per lab beyond the home page, all linked from the lab site's own navigation or footer, of the types Contact, About, People/Team, Join/Positions, Location, Visit/Directions. Where `website_url` was a host page linking to "the lab's website" (Fetterman → sites.bu.edu/icamplab; PFAS Project Lab → pfasproject.com) that site was read as the lab's own.
- Participant pages labelled "Participate" were not read (not one of the page types). Participant pages whose navigation label or heading uses "Join" were read as Join pages (DEMR "We are recruiting!" / "Join Our Research"; QLAB "Join a study!").
- Evidence had to be an address block or location sentence on the lab's own site tied to the lab, or a host page naming the lab with its location. Host boilerplate footers (Khoury College footer with switchboard and TTY; Bouvé College footer with the dean's office) were not used.
- No mailing, clinic-appointment or lab-head CV/biography addresses (CORE, Brenhouse: "Mailing Address"; Chitnis: "Make a Clinical Appointment"; Williams, Kar, Beroukhim: lab head's office lines). No places from news, talks or training history.
- Institution, campus or building without a city: held (NEIDL "BioSquare", Kimbro "Marine Science Center", PABB "ISEC building ... 805 Columbus Ave.", NEURAI "Silicon Valley", Ott, NET Lab, Lee group).
- Two institutions in different cities with none marked main: held (Beroukhim: Dana-Farber and Broad; Bo Xia: Broad and MGH).
- Past-dated relocation with no current statement: held (Kar).
- State derived from the host institution's dataset record where the page names the city and the institution but no state (DEMR → boston-university; Reality Design → northeastern-university; both records give Boston, Massachusetts).
- Locators quote institutional street and city lines only; rooms, suites, floors, phones, emails and people's names are left out (the Silver Lab building name, a person's full name, is left out too).

## Fetch log

- `curl -L` GET, generic desktop Chrome User-Agent plus Accept and Accept-Language headers; no contact details in any header. One request at a time with at least 1.2 s between requests. No browser. Not fetched: sec.gov, www.broadinstitute.org, aizenberglab.seas.harvard.edu, shakhnovich.faculty.chemistry.harvard.edu (none was linked from these targets anyway).
- 181 page requests, 2026-12-20 03:05:26 to 03:18:00 UTC (2026-12-19 US Eastern; `accessed_on` is 2026-12-19 as the brief sets). At most 5 requests for any lab.
- Statuses: 178 × HTTP 200; 1 × HTTP 502 (sites.bu.edu/eatingresearch/364-2/, retried once after 10 s → 200); 2 × TLS failure (kevinweilab.com, curl exit 35, initial and one retry after 10 s → mass-general-brigham-the-wei-lab held).
- **No refusals**: no 403, 429, challenge page, CAPTCHA or login wall on any host.
- Redirects (all same-site): trailing-slash additions; http→https for sites.bu.edu/icamplab; web.northeastern.edu/berentlab/ → berentlab.sites.northeastern.edu/; tanujachitnis-tnrc.org/people → /tanuja-chitnis. None of the cited pages redirected.
- Scratch copies: <scratch>/prop-101/pages/ with <scratch>/prop-101/fetchlog.tsv (UTC time, URL, status, final URL, sha256 prefix).
- Reading: stdlib HTMLParser under `python3 -I` (skipping script/style/svg, marking nav/header/main/aside/footer), a regex pass for city, state, ZIP, street and campus words, then every candidate block read by eye.

## Geocoder log

`https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json`. Response in <scratch>/prop-101/geo/ (log <scratch>/prop-101/geolog.tsv).

| query | time (UTC) | sha256 prefix | result |
|---|---|---|---|
| 850 Boylston Street, Chestnut Hill, MA 02467 | 2026-12-20T03:15:15Z | 8147872e95a2 | one match '850 BOYLSTON ST, CHESTNUT HILL, MA, 02467'; County Subdivision 'Brookline town' (2502109175); no incorporated place; CDP 'Brookline CDP' (2509210); Norfolk County; Massachusetts |

## Per-line address block used

- **boston-university-development-experience-and-motor-recovery-lab** → Boston. https://sites.bu.edu/demrlab/we-are-recruiting-2/ — "We are recruiting!" page (heading "Join Our Research"), "Get involved" section, block labelled "Location" beside the lab's email: "635 Commonwealth Ave, Boston". State derived from boston-university.
- **northeastern-university-ionescu-laboratory** → Boston. https://ionesculab.sites.northeastern.edu/join-us/ — "Join Us" page, "Lab Information" section, block "Visit the Lab:": street line "360 Huntington Ave", city line "Boston, MA 02115" (rooms and building omitted).
- **northeastern-university-reality-design-lab** → Boston. https://realitydesign.sites.northeastern.edu/ — home page opening sentence: "an interdisciplinary XR research group at Northeastern University, Boston campus." State derived from northeastern-university.
- **dana-farber-cancer-institute-pamela-silver-lab** → Boston. https://www.silverlabhms.org/join-us — "JOIN US" page body, the lab's contact block (two lab emails, omitted): "Harvard Medical School", "Department of Systems Biology", "200 Longwood Ave.", "Boston, MA 02115" (building omitted).
- **mass-general-brigham-allegretti-lab** → Brookline. https://www.allegrettilab.com/contact-us — "Contact Us" page body: street line "850 Boylston Street" (suite omitted), postal city line "Chestnut Hill, MA 02467". Geocoder: yes.

## Needs browser rendering

None. Every page fetched returned server-rendered text (WordPress, Squarespace, Wix and Google Sites pages all carried their content in the HTML). The Ott Lab home page is short (a title splash), but its Team page rendered in full, so it is not a JavaScript shell.

## Points for the reviewer

1. **Reality Design (campus named by its city).** The only location is "at Northeastern University, Boston campus". I read "Boston campus" as naming the city (Northeastern has campuses in several cities and this picks Boston). If the reviewer treats it as "a campus without a city" under rule 4, reject it.
2. **Allegretti (unlabelled contact block → Brookline).** The Contact Us page gives a single unlabelled address. Nothing says whether the suite is lab space or a clinical office; the lab calls itself a clinical and translational research lab. The home page's "Brigham & Women's Hospital in Boston" describes the lab head's employer, so I did not treat it as a second lab city. Reject if the block should count as a clinic address.
3. **Silver Lab (unlabelled contact block).** The Join Us block is in the lab's page body with the lab's emails but has no "lab location" label. It is the Harvard Medical School Systems Biology address, not the recorded host (Dana-Farber); the lab's own page says it was at Dana-Farber in the past. Both are Boston.
4. **DEMR (participant page).** The cited page is the navigation item "We are recruiting!" for study families (heading "Join Our Research"), read as a Join page. Its "Location" block is the lab's visit location, next to the lab's email.
5. **Possible host-city mismatches (held, no city written):** NEURAI (Northeastern Silicon Valley), MIG Lab "@SJ" (San Jose campus mentioned in member bios), Generative AI Research Group (lab head based in Seattle), Kimbro and the Socio-ecological Dynamics lab (Marine Science Center), Kar (Burlington move). Each record's host city is Boston, so none of these should get a Boston value by default.
6. **Collaborative Social Systems Lab (held):** the Contact page embeds a map whose embed URL names a Boston street address, with no address text. I held it because rule 2 asks for an address block or location sentence.
7. **PABB (held):** "Our lab is located in the ISEC building on Northeastern's campus at 805 Columbus Ave." is a clear lab location sentence missing only the city.
8. For PABB, one page read ("Images of the Lab Over the Years") is a photo page, not one of the listed types; nothing from it was used.

## Sources

**new-sources.json:** 4 entries `lab-page-<record_id>-<page>` (DEMR recruiting page, Ionescu Join Us, Silver Lab Join Us, Allegretti Contact Us), source_type `official_organization_page`, checked_on 2026-12-19, reuse line as the brief gives. No id or title collides with dataset/sources.json. No URL is registered there or in another 2026-12-18 batch's new-sources.json (scheme, `www.` and trailing slash normalised; batches 99 and 100, in progress, not checked).

**reused-sources.json:** 2 entries.
- `census-geocoder-2026-12-18` (reuse line already covers the returned place names).
- `org-page-northeastern-university-reality-design-lab-home` (https://realitydesign.sites.northeastern.edu/). **Its reuse line does not cover a city or state and needs widening before the Reality Design line is applied.** Current text: "Name, link and a short paraphrased self-description (Home page paragraph and research-focus list named in the locator, read in a browser) only; no other page text." Suggested addition: "; lab location city and state from the location sentence named in the locator (no street, room or phone)."

**extra-evidence.json:** 1 geocoder line (mass-general-brigham-allegretti-lab).
