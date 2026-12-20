# Batch 100: lab headquarters_area, second pass (proposer notes)

**10 proposals and 53 holds, covering all 63 targets** in `100-lab-hq-targets.json` (Harvard sites, HBS, BIDMC research pages, Dana-Farber lab pages and some single-site lab domains; all held in batch 58).

All 10 proposed values are **Boston, Massachusetts, US**.

Base: `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c` (HEAD of `dataset/2026-12-18-reviewed-batches-2`; HEAD did not move during the run). Checked with `git show <base>:<record_path>`: all 63 target records have `headquarters_area.value` all null and `value_status.headquarters_area` "not_researched" at the base. `current_value` is the object `{"city": null, "region": null, "country_code": null}`, copied from the record (batch 58's form).

**Dates.** Fetch times are real UTC: 2026-12-20T03:05Z to 03:18Z. That is the evening of 2026-12-19 in US Eastern time. As the brief asks, `accessed_on` and `checked_on` are "2026-12-19".

## Rules applied

- The value is where the lab sits. Evidence is either an address block or location sentence on the lab's own site that is visibly tied to the lab, or a host page that names the lab.
- The lab's own site includes a site the `website_url` page links to as the lab's website:
  - Blacklow: the BCMP faculty profile links to "Blacklow lab website".
  - Hwang: the CSB lab page links "Visit Hwang Lab homepage".
  - Kirby: the BIDMC page links to www.kirbylab.org.
  - TDR: the `/research/` page footer links to the lab home page.
- These were not used:
  - host boilerplate footers;
  - host-wide contact pages that do not name the lab (CSB, HBS maps, Harvard Forest);
  - giving routes;
  - job-posting URLs;
  - study-participant visit directions;
  - the lab head's office in a profile or biography;
  - an embedded map's query string.
- An institution without a city is held. Examples: "at Brigham and Women's Hospital", "at the Ragon Institute", "Marine Science Center".
- Where a page names the city but not the state, the state is derived from the dataset record of the institution the page names (rule 4). BIDMC, DFCI and BWH all give Boston, Massachusetts at the base.
- Charlestown is treated as Boston (Nehs).
- The Brookline/02215 mismatch (Baca) went to the Census Geocoder, which matched the address to Boston.
- Street lines appear only in locators. Rooms, floors, phones, emails and people's names are left out everywhere; a script checked proposals.jsonl and held.json. The only person's name quoted is inside a lab's own name, "The Steven Balk Lab".

## Fetch log summary

- **Client.** `curl -L` GET, one request at a time with 1.2 s between requests. Generic desktop Chrome User-Agent plus Accept and Accept-Language headers; no contact details in any header. No browser. HTML was parsed with `python3 -I` and a stdlib HTMLParser.
- **Volume and status.** 168 page requests, 2026-12-20T03:05:14Z to 03:18:18Z. All returned HTTP 200.
- **Four redirects**, none on a cited page:
  - bidmc.org CNBS about-us → bidmc.org/research/search/noninvasive-brain-stimulation
  - sarrah-shahawy/contact-0 → /contact-support
  - aiinstitute.hbs.edu/digital-reskilling → trailing slash
  - harvardforest.fas.harvard.edu/thompson-lab/ → /about/people/thompson-lab/
- **No refusals.** No 403, 429, bot-check, CAPTCHA or login wall. Some pages contain reCAPTCHA or captcha-plugin configuration strings (Weebly, Wix, Squarespace, WordPress), but each served full content.
- **No host was stopped.**
- **Page budget.** At most 6 pages per lab. Hwang Lab used 6: its CSB page, 3 lab-site pages and the 2 shared CSB center pages. The CSB center Contact Us and home pages were fetched once and are shared by the 11 CSB labs.
- **Not fetched:** sec.gov, www.broadinstitute.org, aizenberglab, shakhnovich. The Eric Smith page links to broadinstitute.org; the link was not followed.
- **Requests per host:**

  | host | requests |
  |---|---|
  | research.bidmc.org | 29 |
  | labs.dana-farber.org | 26 |
  | research.gsd.harvard.edu | 16 |
  | csb.mgh.harvard.edu | 13 |
  | aiinstitute.hbs.edu | 6 |
  | each other host | 1 to 4 |

- **Saved files:**
  - pages and `fetchlog.tsv` (UTC time, URL, status, final URL, sha256 prefix, label, file, redirect count): <scratch>/prop-100/pages/ and <scratch>/prop-100/fetchlog.tsv
  - geocoder responses: <scratch>/prop-100/geo/ (geolog.tsv beside them)

## Geocoder log

Query form: `https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress?address=…&benchmark=Public_AR_Current&vintage=Current_Current&format=json`

| record | query | time (UTC) | sha256 prefix | result |
|---|---|---|---|---|
| dana-farber-cancer-institute-sylvan-baca-lab | 375 Longwood Avenue, Brookline, MA 02215 | 2026-12-20T03:09:24Z | 0eda6418890a | one match '375 LONGWOOD AVE, BOSTON, MA, 02215'; County Subdivision 'Boston city' (2502507000); Incorporated Place 'Boston city' (2507000); Suffolk County; Massachusetts |

## Per-line address block used

All 10 lines → Boston, Massachusetts.

**1. beth-israel-deaconess-medical-center-balk-lab**
- URL: https://research.bidmc.org/steven-balk (the website_url, home page)
- Evidence: body sentence "The Steven Balk Lab in Boston, located at Beth Israel Deaconess Medical Center (BIDMC)".
- State: from the BIDMC record.

**2. beth-israel-deaconess-medical-center-banks-lab**
- URL: https://research.bidmc.org/alexander-banks/contact-0 (the lab's nav "Contact" page)
- Evidence: contact block naming Beth Israel Deaconess Medical Center and the Center for Life Sciences, street "330 Brookline Ave", city "Boston, MA 02115".
- The site footer reads "Metabolic Research Laboratory at Beth Israel Deaconess Medical Center, Harvard Medical School."

**3. beth-israel-deaconess-medical-center-hide-lab**
- URL: https://research.bidmc.org/winston-hide/join-us (nav "Join Us")
- Evidence: "Located in the longwood area in Boston, the Hide Lab provides access to … at BIDMC."
- State: from the BIDMC record.

**4. dana-farber-cancer-institute-eric-smith-lab** (flagged)
- URL: https://labs.dana-farber.org/ericsmithlab/ (the website_url)
- Evidence: core-values item "Team Science: as a member of Dana-Farber Cancer Institute … and situated in Boston, the greatest city in the world for academic and biotech innovation".
- State: from the DFCI record.

**5. dana-farber-cancer-institute-sylvan-baca-lab** (geocoder)
- URL: https://labs.dana-farber.org/bacalab/contact
- Evidence: "Contact the Baca Lab": "The Baca Lab is in the Longwood Medical Area at:" street "375 Longwood Avenue", postal city "Brookline, MA 02215".
- The geocoder places the address in Boston.

**6. dana-farber-cancer-institute-stephen-blacklow-lab**
- URL: https://blacklow.hms.harvard.edu/contact (lab website linked from the website_url BCMP profile)
- Evidence: two blocks, both Boston:
  - Harvard Medical School BCMP: "45 Shattuck St.", "Boston, MA 02115"
  - Dana Farber Cancer Institute, Department of Cancer Biology: "360 Longwood Ave.", "Boston, MA 02215"

**7. mass-general-brigham-khurana-lab**
- URL: https://khuranalab.bwh.harvard.edu/ (the website_url)
- Evidence: footer block headed "Khurana Lab": Brigham and Women's Hospital, Building for Transformative Medicine, "60 Fenwood Road", "Boston, 02115".
- State: from the BWH record.

**8. mass-general-brigham-li-tdr-lab-guoping-li-phd**
- URL: https://tdrlab.mgh.harvard.edu/ (home page, linked from the website_url /research/)
- Evidence:
  - "Location": "Massachusetts General Hospital & Harvard Medical School, Boston"
  - "Contact the lab": "60 Blossom St" … "Boston, MA 02114"

**9. mass-general-brigham-nehs-neurometabolism-lab**
- URL: https://nehslab.mgh.harvard.edu/contact-us/
- Evidence: block under "Principal Investigator": Massachusetts General Hospital, "149 13th Street", "Charlestown, MA 02129", with a phone line labelled "Lab:".
- Charlestown → Boston.

**10. massachusetts-general-hospital-hwang-lab**
- URL: https://whwanglab.mgh.harvard.edu/contact-2/ (lab homepage linked from the CSB page)
- Evidence: "Contact Us": Simches Research Center, "185 Cambridge St, Boston, MA 02114".

Every quoted locator phrase was found on its saved page, ignoring whitespace. Two exceptions:
- "Blacklow lab website" is on the website_url page that links to the cited site.
- "Visit Hwang Lab homepage - https://whwanglab.mgh.harvard.edu" is on the website_url page that links to the cited site.

## Needs browser rendering

None. No target page was a near-empty JavaScript shell. The Jacobsen group site is static HTML whose content is images, so it is held for that reason, not listed here.

## For the reviewer to look at first

1. **dana-farber-cancer-institute-eric-smith-lab.** Batch 58 held this same "situated in Boston" clause as too indirect. Under rule 4 it is a clause about the lab naming Dana-Farber and a city. But the same list also names the Broad (Cambridge) and the Wyss as memberships. Reject if it is not a clear enough location statement.
2. **Lab-head contact blocks on the lab's own Contact page:**
   - Banks: one block.
   - Nehs: one block, with a "Lab:" phone line.
   - Blacklow: two Boston blocks.

   This is the pattern accepted in batch 58 (Adamopoulos). These are lab Contact pages, not a CV or biography.
3. **massachusetts-general-hospital-hwang-lab duplicates mass-general-brigham-hwang-lab.** The second record already cites the same contact page (`lab-loc-mass-general-brigham-hwang-lab`, batch 58). The two records may describe one lab; consider merging.
4. **Derived state.** Khurana's footer writes "Boston, 02115" with no state, and the record has no host_organization_id. The state comes from the brigham-and-womens-hospital record, which the footer names. Balk, Hide and Eric Smith also derive the state from their host records (BIDMC, DFCI).
5. **Holds that are probably Boston but were not proposed:**
   - mass-general-brigham-butovsky-lab: only an embedded Google Map query string on the lab's Contact page, not visible text.
   - mass-general-brigham-napadow-lab: the home page names Spaulding Rehabilitation Hospital with no city. The Charlestown addresses are the lab head's office in a profile and study-participant visit directions.
   - The 10 CSB labs other than Hwang: the CSB Contact Us page gives the center's Boston address but does not name the labs.
6. **harvard-university-thompson-lab.** It probably sits at Harvard Forest (Petersham), but only the Harvard Forest site-wide footer gives an address. The record's host is harvard-university (Cambridge).

## Sources

**new-sources.json:** 5 entries, `lab-page-<record_id>-<page>`, source_type `official_organization_page`, checked_on 2026-12-19, using the brief's reuse line.
- Ids: balk-lab-home, banks-lab-contact, hide-lab-join-us, sylvan-baca-lab-contact, stephen-blacklow-lab-contact.
- No id or title collides with dataset/sources.json.
- No URL matches dataset/sources.json or any other batch's new-sources.json under review/batches. URLs were compared after normalising scheme, `www.` and trailing slash.

**reused-sources.json:** 6 ids.
- `census-geocoder-2026-12-18`: its reuse line covers the geocoder use.
- `lab-loc-mass-general-brigham-hwang-lab`: reuse "Lab location city and state only; no street address, room, phone or other page text." This covers the use.
- Four entries whose current reuse lines do **not** cover a city and state. Please widen them, for example by appending "; lab location city and state from the address block or location sentence named in the locator (no street, room or phone)":
  - `org-page-dana-farber-cancer-institute-eric-smith-lab-home` (https://labs.dana-farber.org/ericsmithlab/): "Name, link and a short paraphrased self-description (homepage first paragraph under the heading \"Eric Smith Lab for Synthetic Biology and Cellular Engineering\") only; no other page text."
  - `org-page-mass-general-brigham-khurana-lab-home` (https://khuranalab.bwh.harvard.edu/): "Name, link and a short paraphrased self-description (homepage two list items in the text block under the heading \"Khurana Laboratory\") only; no other page text."
  - `org-page-mass-general-brigham-li-tdr-lab-guoping-li-phd-home` (https://tdrlab.mgh.harvard.edu/): "Name, link and a short paraphrased self-description (homepage first paragraph under the heading \"Transfer RNA-derived small RNAs in health and disease\") only; no other page text."
  - `lab-page-mass-general-brigham-nehs-neurometabolism-lab` (https://nehslab.mgh.harvard.edu/contact-us/): "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text, contact details or media."

**extra-evidence.json:** one geocoder line (Baca).

**Format check:** `python3 scripts/check_proposals.py review/batches/2026-12-18/100-lab-headquarters-second-pass/proposals.jsonl` → "10 candidate lines pass format checks."


## Orchestrator change before review

`massachusetts-general-hospital-hwang-lab` was moved from proposals to held.json: it appears to duplicate `mass-general-brigham-hwang-lab`, which already cites the same lab site for its headquarters. Identity questions stay in review (owner rule of 2026-12-18). Sources cited only by that line were dropped from new-sources.json and reused-sources.json.
