# Review notes: batch 53, healthcare headquarters_area

Reviewer: independent reviewer, 2026-12-18 (UTC). I did not open the proposer's work folders. All facts below come from pages I fetched myself with curl, using a generic desktop-browser User-Agent. No browser, forms or cookie banners were involved.

## Summary

**All 7 accepted.** Each line sets Boston, Massachusetts, US:

- beth-israel-deaconess-medical-center
- boston-childrens-hospital
- dana-farber-cancer-institute
- hebrew-seniorlife
- brigham-and-womens-hospital
- massachusetts-general-hospital
- mass-eye-and-ear

Each cited page shows the quoted text and belongs to that organization. Each record's own ROR ID independently gives Boston, Massachusetts, US.

**The two holds can both be resolved now, with sources I found:**

- **Joslin: Boston is supported.** The shared 330 Brookline Avenue address is real, not a template error: Joslin's own location page says it is located inside BIDMC.
- **Mass General Brigham: Somerville, not Boston.** MGB's own contact page names its corporate headquarters in Somerville, MA. Holding it was right, because "Boston" would have been wrong. ROR says Boston for MGB, so ROR conflicts with the organization's own page here.

**For the applier:** the street addresses quoted in the MGH and MEE locators contradict the "no street address" reuse line in new-sources.json. Fix one or the other; details in section 5.

## 1. What I fetched

Files are in `<scratch>/reviewer-53/`.

### Cited and related pages (all HTTP 200)

| Time (UTC) | URL | Final URL / note |
|---|---|---|
| 06:47:44 | https://www.bidmc.org/ | https://bidmc.org/ |
| 06:47:46 | https://www.childrenshospital.org/ | same |
| 06:47:47 | https://www.dana-farber.org/ | same |
| 06:47:48 | https://www.hebrewseniorlife.org/ | same |
| 06:47:49 | https://www.massgeneralbrigham.org/en/about/brigham-and-womens-hospital | same |
| 06:47:50 | https://www.massgeneralbrigham.org/en/locations/boston-ma/massachusetts-general-hospital-loc0000246778 | same |
| 06:47:51 | https://www.massgeneralbrigham.org/en/locations/boston-ma/mass-eye-and-ear-loc0000247014 | same |
| 06:47:52 | https://www.massgeneralbrigham.org/en/about/massachusetts-general-hospital | same |
| 06:47:54 | https://www.massgeneralbrigham.org/en/about/mass-eye-and-ear | same |
| 06:47:55 | https://www.joslin.org/ | https://joslin.org/ |
| 06:48:32 | https://joslin.org/patients-visitors/location-directions | same |
| 06:48:33 | https://joslin.org/contact | same |
| 06:48:35 | https://joslin.org/about | same |
| 06:48:36 | https://bidmc.org/about | same |
| 06:48:46 | https://www.massgeneralbrigham.org/ | same |
| 06:48:47 | https://www.massgeneralbrigham.org/en/about | same |
| 06:48:48 | https://www.massgeneralbrigham.org/en/about/contact-us | same |
| 06:49:24 | https://www.boston.gov/neighborhood/roslindale | same |
| 06:49:25 | https://www.boston.gov/neighborhoods | same |
| 06:50:16 | https://www.massgeneralbrigham.org/en/locations/boston-ma/brigham-and-womens-hospital-loc0000246983 | same |

The MGB pages are server-rendered: curl got the same text the proposer read in the browser's rendered DOM.

### Redirect checks (06:48:24 UTC)

- https://www.brighamandwomens.org/ → 301 → https://www.massgeneralbrigham.org/en/about/brigham-and-womens-hospital → 200
- https://www.massgeneral.org/ → 301 → https://www.massgeneralbrigham.org/en/about/massachusetts-general-hospital → 200
- https://www.masseyeandear.org/ → 301 → https://www.massgeneralbrigham.org/en/about/mass-eye-and-ear → 200

Each about page's "Visit the hospital" link goes to the hospital's location page under `/en/locations/boston-ma/`. For MGH and MEE these are the cited pages; for BWH it is `...brigham-and-womens-hospital-loc0000246983`.

### ROR cross-check

`https://api.ror.org/v2/organizations/<id>`, 06:49:09–06:49:16 UTC, all 200, queried with each record's own ROR ID:

| Record | ROR | ROR name | ROR city | ROR website |
|---|---|---|---|---|
| beth-israel-deaconess-medical-center | 04drvxt59 | Beth Israel Deaconess Medical Center | Boston, Massachusetts, US | bidmc.org |
| boston-childrens-hospital | 00dvg7y05 | Boston Children's Hospital | Boston, Massachusetts, US | childrenshospital.org |
| dana-farber-cancer-institute | 02jzgtq86 | Dana-Farber Cancer Institute | Boston, Massachusetts, US | dana-farber.org |
| hebrew-seniorlife | 02vptss42 | Hebrew SeniorLife | Boston, Massachusetts, US | hebrewseniorlife.org |
| brigham-and-womens-hospital | 04b6nzv94 | Brigham and Women's Hospital (parent: Mass General Brigham) | Boston, Massachusetts, US | brighamandwomens.org |
| massachusetts-general-hospital | 002pd6e78 | Massachusetts General Hospital (parent: Mass General Brigham) | Boston, Massachusetts, US | massgeneral.org |
| mass-eye-and-ear | 04g3dn724 | Massachusetts Eye and Ear Infirmary | Boston, Massachusetts, US | masseyeandear.org |
| joslin-diabetes-center (held) | 0280a3n32 | Joslin Diabetes Center | Boston, Massachusetts, US | joslin.org |
| mass-general-brigham (held) | 04py2rh25 | Mass General Brigham | **Boston**, Massachusetts, US | massgeneralbrigham.org |

## 2. Check 1: quoted text and ownership

**All 7 locators match the page text.** Line breaks on the page are rendered as spaces in the locators.

- **BIDMC:** footer "330 Brookline Avenue" / "Boston, MA 02215" / "© 2026 Beth Israel Deaconess Medical Center".
- **Boston Children's:** footer "300 Longwood Ave" / "Boston, MA 02115" / "© 2005 - 2026 Boston Children’s Hospital. All rights reserved."
- **Dana-Farber:** footer "450 Brookline Avenue, Boston, MA 02215" followed on the same line by a phone number, which the proposal correctly leaves out; then "Copyright © 2026 Dana-Farber Cancer Institute, Inc. All Rights Reserved."
- **Hebrew SeniorLife:** footer "© 2026 Hebrew SeniorLife" / "1200 Centre Street" / "Boston, MA 02131".
- **BWH:** about page sentence "Brigham and Women’s Hospital is a world-class academic medical center based in Boston and serves patients from New England, …". The BWH location page agrees: "Location Type" "Hospital", "75 Francis Street", "Boston, MA 02115".
- **MGH:** location page "Massachusetts General Hospital", "Location Type" "Hospital", "55 Fruit Street", "Boston, MA 02114".
- **MEE:** location page "Mass Eye and Ear", "Location Type" "Hospital", "243 Charles Street", "Boston, MA 02114". The page also gives the main entrance as 35 Fruit Street, also Boston.

**Ownership:** the four homepages are the records' own `website_url`s, with the organization's own copyright line.

**Is a parent-system (MGB) page acceptable evidence for BWH, MGH and MEE? Yes.**

- The hospitals' own domains, which are the records' `website_url`s, now 301 to these MGB pages. They are therefore the hospitals' current official web presence, not a third party describing them.
- The location pages are typed "Location Type: Hospital" for that hospital and are linked from its about page as "Visit the hospital".
- The claim is only the city of the hospital's main campus, which the operating system's own site is authoritative for, and ROR agrees.

The one limit: an MGB page is good evidence for its member hospitals' locations, but it does not tell you where a hospital's corporate office is if that differs from the campus. At city level that doesn't matter for these three.

## 3. Check 2: is "main campus city" a fair reading of headquarters_area?

**Yes for a single hospital or specialty provider, at city granularity.** For these organizations the administrative offices sit at or beside the main campus, and every value agrees with ROR.

**It is not a safe reading for a health system or a multi-campus operator.** MGB is the proof: its flagship hospitals are in Boston, but its own corporate headquarters is in Somerville (section 6).

**Suggested convention** for the maintainer: "headquarters_area = the city of the organization's principal or corporate office as the organization states it. For a single hospital whose site names no separate corporate office, the main-campus city may stand in for it."

The `evidence_summary` wording "gives its main campus in Boston" is fine for these 7. Don't reuse it for systems.

## 4. Check 3: Hebrew SeniorLife, Roslindale vs Boston

**Boston is right.**

- HSL itself writes "1200 Centre Street, Boston, MA 02131" in its footer.
- Roslindale is a neighborhood of the City of Boston. boston.gov lists it among the City's neighborhoods, at https://www.boston.gov/neighborhood/roslindale.
- **This is not the batch 02 Chestnut Hill problem.** Chestnut Hill is a postal name that spans Newton, Brookline and Boston. Roslindale lies entirely inside one municipality, so the postal-city and municipality readings both give Boston.
- The homepage's locations carousel labels the same campus "Roslindale, MA" ("Hebrew Rehabilitation Center-Boston"), so the proposal's ambiguity note is accurate and worth keeping.
- **Caveat:** HSL runs several campuses (Brookline, Canton, Dedham and others). The footer address is the organization's own address, which is the right thing for headquarters.

## 5. Checks 4 and 5: target state and sources

### Target state

HEAD is now 39d4280; the proposals' base is 9f6cc3c. `git diff 9f6cc3c HEAD` touches no healthcare record; only `dataset/sources.json` changed, from batches 47 and 48. For all 7 targets, and both held records:

- `headquarters_area.value` is `{city: null, region: null, country_code: null}`
- `evidence` is empty
- `value_status.headquarters_area` is `not_researched`

There are no conflicts.

### Existing sources

The proposal URLs resolve to these existing IDs, exactly one each:

| Record | Existing source |
|---|---|
| BIDMC | org-home-beth-israel-deaconess-medical-center |
| Boston Children's | org-home-boston-childrens-hospital |
| Dana-Farber | org-home-dana-farber-cancer-institute |
| Hebrew SeniorLife | org-home-hebrew-seniorlife |
| BWH | org-home-brigham-and-womens-hospital (its URL is already the MGB about page) |

Each is already the record's `display_name` and `website_url` evidence. There are no duplicate entries for these URLs.

### New sources

- **`org-page-massachusetts-general-hospital-location` and `org-page-mass-eye-and-ear-location`:** neither the IDs nor the URLs are in `sources.json`, re-checked at HEAD 39d4280.
- **Not duplicates:** the existing `org-home-massachusetts-general-hospital` and `org-home-mass-eye-and-ear` point to the about pages, which say only "Greater Boston", so they cannot carry the city.
- **Source type:** `official_organization_page` fits.
- **ID prefix:** `org-page-` is new; no existing source uses it. It is harmless, but the maintainer may want it noted as a pattern.

### Fix before applying

The new sources' `reuse` line says "City and state of the main campus only; **no street address**, phone or other page text". But the MGH and MEE locators, which go into the record's evidence, quote "55 Fruit Street Boston, MA 02114" and "243 Charles Street Boston, MA 02114". The four homepage locators also quote street addresses.

These are institutional addresses, not personal data, so this is a consistency problem, not a privacy one. Do one of:

- (a) trim the locators to the city line, for example `location page "Massachusetts General Hospital", Location Type "Hospital", "Boston, MA 02114"`; or
- (b) change the reuse line to "City and state taken; street address quoted in the locator for identity only".

My `checked_locator`s quote the full text I saw, for audit; the applier can trim them the same way.

### Other

- **Personal data:** no phone numbers or emails appear in `proposals.jsonl`, `new-sources.json` or `held.json`; checked by script. Joslin's contact page lists a staff member's email, which I have not copied anywhere.
- **Boilerplate:** BWH's `evidence_summary` says "the street address is quoted in the locator", but its locator has no street address. Harmless.

## 6. Checks 6 and 7: the holds

### Joslin Diabetes Center: hold can be lifted; propose Boston, Massachusetts, US

**What Joslin's site says:**

- Location & Directions page (https://joslin.org/patients-visitors/location-directions): "Joslin Diabetes Center is located at the Carl J. Shapiro Clinical Center within Beth Israel Deaconess Medical Center … We are located in Boston’s Longwood Medical and Academic Area." It gives 330 Brookline Avenue, Boston, MA 02215.
- Contact page: Joslin "is located in the heart of Boston's Longwood Medical Area", with a satellite clinic at BIDMC's Needham campus.
- About page: Joslin "is part of Beth Israel Lahey Health".

**Conclusion:** the BIDMC address in the footer is Joslin's real current location, not a template mistake. "One Joslin Place" does not appear on any joslin.org page I fetched: homepage, location, contact and about. ROR also gives Boston.

**Suggested follow-up line:**
- Value: Boston, Massachusetts, US
- Sources: the existing `org-home-joslin-diabetes-center` (footer "330 Brookline Avenue" / "Boston, MA 02215" / "© 2026 Joslin Diabetes Center"), plus the location page as a new source (the URL is not yet registered) to explain the shared address.
- Do not copy the contact page's staff email.

### Mass General Brigham: hold was right; now resolvable as Somerville, Massachusetts, US

**What MGB's site says:**

- The contact page (https://www.massgeneralbrigham.org/en/about/contact-us) has an FAQ "What is the Mass General Brigham main corporate office address and phone number?" answered with "Mass General Brigham Corporate Headquarters: 399 Revolution Drive, Somerville, MA 02145", followed by a phone number.
- The homepage, the /en/about page and the hospital about pages give no headquarters city, which matches the proposer's note.

**The ROR conflict:** ROR 04py2rh25 says Boston. ROR's location is a coarse place assignment, and the organization's own explicit "Corporate Headquarters" statement should win. The follow-up line's `ambiguity` should record the ROR disagreement.

**Suggested follow-up line:**
- Value: `{city: "Somerville", region: "Massachusetts", country_code: "US"}`
- Source: the contact page as a new `official_organization_page`; the URL is not yet registered.
- Locator: `FAQ "What is the Mass General Brigham main corporate office address and phone number?": "Mass General Brigham Corporate Headquarters:" … "Somerville, MA 02145"`

**Do not** fill MGB with Boston by analogy with its hospitals.

The proposer's legal-name lead ("Mass General Brigham Incorporated" in the footer) was not in the server HTML I fetched; that footer text is likely added by script. I didn't pursue it.

## 7. Files written

- `review/batches/2026-12-18/53-healthcare-headquarters-area/verdicts.jsonl`: 7 lines in proposal order, all `accepted`.
- `review/batches/2026-12-18/53-healthcare-headquarters-area/review-notes.md`: this file.

I changed no records, sources, receipts, scripts or git state.
