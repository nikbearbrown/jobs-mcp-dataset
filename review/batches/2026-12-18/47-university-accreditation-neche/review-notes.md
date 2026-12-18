# Review notes: batch 47, university accreditation (NECHE)

Reviewer: independent reviewer, 2026-12-18 (UTC). I did not open the proposer's work folders. Every fact below comes from pages and API responses I fetched myself.

## Summary

**All 8 accepted.** For each university the NECHE directory page is the right institution and shows it as currently accredited ("Status: Member", most recent action "Continued in Accreditation"). The US Department of Education's accreditation database (DAPIP) agrees independently for all 8: each record's own IPEDS UNITID maps to a DAPIP institution with an active, fully accredited record from agency 2, "New England Commission of Higher Education". The proposed string is NECHE's correct name.

Before applying:

1. **Write down the scope convention** (section 4). The field holds the institutional accreditor only. That is acceptable, but the field name doesn't say so, and Boston College has a borderline case in DAPIP.
2. **Treat the HTML sha256 in `release_or_version` as a receipt, not a fingerprint** (section 6). The page HTML changes on every request, so nobody can reproduce that hash. The visible content is stable.
3. Optional wording fixes (section 7). None of them change the value.

## 1. What I fetched

All requests were plain GETs through curl with a generic desktop-browser User-Agent and no contact details. Files are in `<scratch>/reviewer-47/`.

### NECHE institution pages (the cited sources)

| Time (UTC) | URL | HTTP | Bytes |
|---|---|---|---|
| 06:37:16 | https://www.neche.org/institutions/boston-college/ | 200 | 171,746 |
| 06:37:17 | https://www.neche.org/institutions/boston-university/ | 200 | 172,447 |
| 06:37:19 | https://www.neche.org/institutions/brandeis-university/ | 200 | 172,142 |
| 06:37:20 | https://www.neche.org/institutions/harvard-university/ | 200 | 170,683 |
| 06:37:21 | https://www.neche.org/institutions/massachusetts-institute-of-technology/ | 200 | 170,952 |
| 06:37:22 | https://www.neche.org/institutions/northeastern-university/ | 200 | 171,777 |
| 06:37:23 | https://www.neche.org/institutions/tufts-university/ | 200 | 173,058 |
| 06:37:24 | https://www.neche.org/institutions/university-of-massachusetts-boston/ | 200 | 171,573 |
| 06:45:02 | https://www.neche.org/institutions/boston-college/ (refetch, to test hash stability) | 200 | 171,746 |

### Other NECHE pages

| Time (UTC) | URL | HTTP |
|---|---|---|
| 06:44:24 | https://www.neche.org/institutions-on-warning-probation-or-show-cause/ | 200 |
| 06:44:25 | https://www.neche.org/neche-membership-at-a-glance/ | 200 |
| 06:44:26 | https://www.neche.org/about/ | 200 |

### US Department of Education cross-check

- **DAPIP:** https://ope.ed.gov/dapip/ returned 200 at 06:38:02. It is a single-page app, and its name search is a POST form, which I did not use. To get each institution's DAPIP ID without searching, I fetched College Navigator, which is keyed by IPEDS UNITID.
- **College Navigator:** https://nces.ed.gov/collegenavigator/?id=<UNITID> for the 8 UNITIDs in the records, 06:38:51–06:43:51, all 200.
  - Brandeis and Northeastern first returned NCES's 531-byte "experiencing high traffic loads" notice. Retries succeeded: Brandeis at 06:40:45, Northeastern on the third retry at 06:43:51.
  - Each page's accreditation section links `ope.ed.gov/dapip/#/institution-profile/<DAPIP id>`.
- **DAPIP read-only JSON API, GETs only (06:42:34–06:43:57, all 200):**
  - `https://ope.ed.gov/dapip/api/institutions/<id>/ipeds` confirms the DAPIP-to-IPEDS mapping.
  - `https://ope.ed.gov/dapip/api/records/institutional/<id>` returns the institutional accreditation records.
  - `https://ope.ed.gov/dapip/api/agencies/2` and `/agencies/43` give the agency names.

| Record | IPEDS UNITID (record) | DAPIP id | DAPIP institutional record |
|---|---|---|---|
| boston-college | 164924 | 120786 | agency 2, flag A, since 1935-12-01, review 12/31/2027 (also agency 43, flag PA; see section 4) |
| boston-university | 164988 | 120801 | agency 2, flag A, since 1929-12-01, review 06/30/2030 |
| brandeis-university | 165015 | 120810 | agency 2, flag A, since 1953-12-01, review 06/30/2027 |
| harvard-university | 166027 | 121150 | agency 2, flag A, since 1929-12-01, review 06/30/2028 |
| mit | 166683 | 121415 | agency 2, flag A, since 1929-12-01, review 06/30/2030 |
| northeastern-university | 167358 | 121716 | agency 2, flag A, since 1940-12-01, review 06/30/2029 |
| tufts-university | 168148 | 121956 | agency 2, flag A, since 1929-12-01, review 12/31/2033 |
| umass-boston | 166638 | 121363 | agency 2, flag A, since 1972-05-01, review 12/31/2035 |

- DAPIP agency 2 is "New England Commission of Higher Education": AgencyType I (institutional), Title IV gatekeeper, active.
- Every initial-accreditation year on NECHE matches DAPIP's accreditation date.

## 2. Identity (check 1)

- **Name and website:** each NECHE H1 matches the record's display_name. The exception is UMass Boston, where the record uses the short form "UMass Boston" and NECHE uses "University of Massachusetts Boston". Each page's "VISIT INSTITUTION WEBSITE" button links the same host as the record's website_url: bc.edu, bu.edu, brandeis.edu, harvard.edu, web.mit.edu, northeastern.edu, tufts.edu, umb.edu.
- **IPEDS link:** the strongest check. DAPIP maps each record's own IPEDS UNITID to the DAPIP profile whose institutional record is NECHE.
- **Campus:** NECHE's main-campus city matches the record's headquarters_area city for 7 records (Boston, Waltham, Cambridge, Cambridge, Boston, Medford, Boston). Boston College's headquarters_area is null because batch 02 held it over the Chestnut Hill postal-city question. NECHE lists Chestnut Hill, and identity rests on the name, the website and the IPEDS-DAPIP link, which is enough.
- **System vs campus:** UMass Boston is the campus, not the system. The NECHE entry is the Boston campus (100 Morrissey Boulevard; umb.edu; CEO title "Chancellor"), and DAPIP maps it to the campus UNITID 166638. NECHE accredits each UMass campus separately.

## 3. Accreditation status and locators (check 2)

- **Status:** every page shows "Status: Member" and "Action on Institutional Status: <Month Year> Continued in Accreditation". The dates match the proposals: BC Nov 2017, BU Mar 2020, Brandeis Mar 2019, Harvard Apr 2018, MIT Apr 2020, NU Mar 2019, Tufts Nov 2023, UMB Nov 2025.
- **Probation list:** none of the 8 is named on NECHE's Warning/Probation/Show Cause page. That page lists Bennington, Montserrat, New York College of Health Professions, Saint Joseph's (Maine) and Saint Michael's.
- **Locators:** all accurate. The only difference is that the proposals write "November 2017, Continued in Accreditation" with a comma; the page shows the date and the action as adjacent text with no comma. This is cosmetic, but the applier can drop the comma if the locator is meant to be quoted text. verdicts.jsonl `checked_locator` has the exact text I saw.

## 4. Accreditor name (check 3)

"New England Commission of Higher Education" (with "of") is how NECHE names itself:

- schema.org `Organization` and `WebSite` name on every directory page
- logo caption
- visible footer "©2023 New England Commission of Higher Education. All Rights Reserved."
- About page body text and bylaws title
- DAPIP agency 2

The HTML `<title>` and `og:site_name` read "New England Commission Higher Education". That is the WordPress site-title setting dropping "of", not the organization's name. Do not use it.

## 5. Scope convention (check 4): acceptable, but document it

**Judgement: acceptable, not misleading, as long as the convention is written down.**

- **For:**
  - "A university's accreditation" in the US normally means its institutional accreditor, the one that gates Title IV eligibility.
  - The Department of Education's own College Navigator and DAPIP split "Institutional Accreditation" from "Programmatic Accreditation".
  - The dataset already has a separate place for programmatic accreditation: `facts.accreditation` on degree-program and degree records, for example `dataset/records/degree-programs/mit-computer-science-and-engineering/record.json`.
  - For these 8 the institutional list is complete: DAPIP shows exactly one fully accredited institutional record each, NECHE. So `value_status: populated` is honest for that scope.
- **Risk:** the field is named `accreditation`, with no "institutional". A reader could take ["New England Commission of Higher Education"] as the whole picture, and a later contributor could append ABET, AACSB, ABA or LCME here, mixing levels. College Navigator lists many programmatic accreditations for these schools (ABA law, ACPE pharmacy, CODA dental, APA psychology and others).
- **Boston College edge case:** DAPIP has a second entry in BC's institutional records: agency 43, Accreditation Commission for Midwifery Education.
  - Agency type H, meaning it accredits both institutions and programs.
  - Flag PA: preaccredited since 2025-02-28, review 02/28/2030.
  - College Navigator shows it under "Institutional Accreditation" and also as the programmatic Nurse Midwifery program.
  - It is preaccreditation, not accreditation, and covers one program, so leaving it out is right. A convention that says only "institutional" would still be ambiguous here.

**Recommended convention** for the maintainer, to put in CONTRIBUTING.md, a schema description, or at least each evidence locator:

> `subtype_details.accreditation` on a university lists the institutional accreditors under which the institution currently holds full accreditation (not candidacy or preaccreditation). Programmatic accreditation belongs on degree-program or degree records (`facts.accreditation`).

If the maintainer prefers not to change docs now, the applier could add a short phrase to each evidence locator, such as "institutional accreditor (programmatic not covered)", so the scope travels with the value.

## 6. Target state, sources, personal data (checks 5 and 6)

- **Target state:** HEAD is 2965a5e, matching every proposal's base_commit. In all 8 records `subtype_details.accreditation` is `{"value": [], "evidence": [], "review_status": null, "as_of": null, ...}` and `value_status["subtype_details.accreditation"]` is `not_researched`. There is no conflict, and no other university record exists that could be a duplicate (the universities folder has exactly these 8).
- **Sources:**
  - None of the 8 source IDs (`neche-institution-*`) and none of the 8 URLs exist in `dataset/sources.json`. There are no NECHE sources there at all.
  - `primary_source` fits: the accreditor's own directory is the primary record of its own accreditation decisions, used the same way as the BLS and AWS exam-guide pages registered as primary_source.
  - The `reuse` line matches what is taken: the accreditor's name and status facts plus short field labels in the locator.
- **Personal data:** I checked by script, without printing the values. No CEO name or surname, no phone number (by digits), no street address and no email address from any of the 8 pages appears in `proposals.jsonl` or `new-sources.json`. The proposals give only city-level location in `evidence_summary`.
- **Hash in `release_or_version`:** my sha256 values differ from the proposer's, and my own two fetches of the Boston College page 6 minutes apart also differ (b63de349… vs c6ce85cf…). The only diff is a per-request Cloudflare token in an inline script; the visible institution block is byte-identical. The hash proves a fetch happened but can't be reproduced. If the applier keeps it, it might add "HTML varies per request; visible content stable", or record the date and HTTP status alone.

## 7. Optional wording fixes (no verdict impact)

- **"for New England":** the `evidence_summary` calls NECHE "the institutional accreditor for New England". NECHE's About page says it has moved from a regional to a national accreditor. If that phrase is carried into the record, "an institutional accreditor recognized by the US Department of Education" is safer.
- **Comma in the locators:** see section 3.
- **Suggested `as_of`:** 2026-12-18, with `verification.authority` set to the NECHE directory.
- **Optional second evidence source:** College Navigator (`https://nces.ed.gov/collegenavigator/?id=<UNITID>`, an NCES government page keyed by the record's own UNITID). Not required, since NECHE alone is sufficient. If added, it would be a new `government_dataset`-type source, and its pages also carry campus crime statistics and officer names that must not be copied.

## 8. Files written

- `review/batches/2026-12-18/47-university-accreditation-neche/verdicts.jsonl`: 8 lines, in proposal order, all `accepted`.
- `review/batches/2026-12-18/47-university-accreditation-neche/review-notes.md`: this file.

I changed no records, sources, receipts, scripts or git state.
