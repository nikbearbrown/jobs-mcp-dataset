# Review notes: batch 48, company headquarters_area from Form D

**Summary.** Of the 16 lines, I accepted 13 and marked 3 as conflict. None were rejected, needs_more_evidence or duplicate. The Form D data is right on every line. In each case the cited accession is:

- the latest Form D or D/A row in 2018q1 to 2026q3 for the record's own `sec_cik`;
- a primary-issuer row;
- an exact match for the proposed city and state.

The 3 conflicts fail the currency check. On each, the company's own website now names a different place:

- **Snowflake** (`sec-1640147`): its contact page lists "Menlo Park (HQ)", California. Bozeman is not on the page.
- **Cambridge Terahertz**: its site lists Santa Clara, CA and Cambridge, MA. Sunnyvale is not named.
- **Electrified Thermal Solutions**: its main site is behind a bot challenge. Its official Lever job board puts every role in Charlestown, MA, not Medford.

All 53 hold reasons in `held.json` match the data. Before applying, the applier must widen the `reuse` line on six Form D sources (listed below).

## What was reviewed

| File | sha256 |
|---|---|
| `proposals.jsonl` (16 lines) | `bc983fa63ca896fcbcedc18e8190f71385fa3544b3ccbcb58e83df60dc08a815` |
| `held.json` (53 entries) | `ec9fcff2f5caa84e3f42aff490f3c4d5ccf30c7ff7f4113e9e9b088234d49596` |
| `dataset/sources.json` at review time | `85fc677a844cf0e6d544caddb5f6d541ff5f156c9dc8cf92dfa0b76f95408239` |

Branch `overnight/2026-12-18-dataset-batches`. The proposals' `base_commit` is `2965a5e`. HEAD at review time was `9f6cc3c`, two commits later:

- `cf0604e`: board routes;
- `9f6cc3c`: technology vendors.

`git diff 2965a5e HEAD` touches none of the 16 company record files and none of the `sec-form-d-*` source entries. The 16 companies' lines in `dataset/records.jsonl` still have null `headquarters_area` with `not_researched`. I did not read the proposer's work or Form D copies in the scratchpad.

## Source copy and hashes

- **Origin:** `<research-cluster>/jobs/data-sets/sec-form-d/raw/`, copied read-only with `scp`. I wrote nothing on the cluster, submitted no jobs, and fetched nothing from sec.gov.
- **Copied to:** `<scratch>/reviewer-48/raw/`.
- **Files:** the 35 zips 2018q1 to 2026q3, plus `SHA256SUMS`. I also copied `SOURCE.md` and `README.txt` from the folder above `raw/`.
- **Time:** 2026-12-18, 06:39:06Z to 06:41:18Z.
- **SHA256SUMS:** sha256 `181a046790dca3e7881efa69b8f7ceb9a195ddec619037f2db7ad6f8707ec477`. This is identical to `sha256sum` run on the cluster copy.
- **Check:** `shasum -a 256 -c` gives OK for all 35 zips.

The proposals cite seven zips. Each hash below matches `SHA256SUMS` and the hash written in the proposal:

| Zip | sha256 |
|---|---|
| 2025q1_d.zip | `d98c166e1b7995a2daf0632028825cd3217186299912ae4cdee0e1e3dd7c281c` |
| 2025q2_d.zip | `ea133398badf32d0abf6ecc92bdcd7db4c6daafd901f007b380dc5fccee64ff2` |
| 2025q3_d.zip | `18c57a72d6d19b65b51ad55a43c18bfd78aadf88643437fcfca2a279a9f0a26b` |
| 2025q4_d.zip | `74cd9fc70ef008e5cbd27ffa7fab7c715947d8a712d3a28dcda98790248a0f29` |
| 2026q1_d.zip | `3d2fb8915fd6c22747b7935f05d1cc66523d2bc1134896d1f03c6f1c16fad9d8` |
| 2026q2_d.zip | `e7a08365a5600d1e72357687c76cda20075c00e6817008fcd9fa7064a984592a` |
| 2026q3_d.zip | `03669a23e724645a8bbcad51822cf7f4b27f91c3f2bedac9dcff3c23e68e84bf` |

**Reading:** I wrote my own scripts, kept apart from the data in `<scratch>/reviewer-48/scripts/`, and ran them with `python3 -I`.

- The scripts read only `ISSUERS.tsv` and `FORMDSUBMISSION.tsv` from each zip, through `zipfile`, without extracting anything. The scan logged exactly 70 members read (35 × 2).
- They never opened `RELATEDPERSONS.tsv` or `SIGNATURES.tsv`.
- I kept only the CIK, name, city, state, jurisdiction and submission columns. I did not output street, ZIP or phone.
- I collected every issuer row, primary or not, for the 69 CIKs in this batch: 16 proposed and 53 held. The rows were joined to `FORMDSUBMISSION.tsv` on the full accession number.
- `FILING_DATE` comes in two formats: `DD-MON-YYYY`, and `YYYY-MM-DD hh:mm:ss` in some 2018 to 2019 quarters. The scripts parse both.

## Checks per line

1. **Identity.** For all 16 lines:
   - The locator CIK equals the only `sec_cik` in the record's `external_ids`.
   - The cited row has `IS_PRIMARYISSUER_FLAG YES` and `TESTORLIVE LIVE`.
   - `ENTITYNAME` equals the record's legal name, or its display name for the `sec-*` records.
   - The cited accession is the latest filing for that CIK across 2018q1 to 2026q3. There is no same-day tie and no later D or D/A.
   - The proposer's row counts (1 to 9) match mine exactly. So do the "earlier places" notes: Renton for Acumino, Cambridge for Magnendo, Brookline for Pison, Cambridge for Tutor, San Mateo for Snowflake.

   Four accessions carry a filing agent's prefix rather than the issuer's CIK: Kytopen `0000929638`, Nanopath `0002054472`, Intel `0000950172`, Synopsys `0001193125`. That is normal for Form D, and the issuer row's CIK is the right one in every case.

   WiBotic's latest filing is a D/A. Every other latest filing is a D.

   The 2026q4 data set is not on the cluster, so "latest" means latest up to 2026-09-30.
2. **Value.**
   - The city is the Form D `CITY` value, title-cased: Boston, Cambridge, Sunnyvale, Medford, Newton, Santa Clara, Bozeman, Watertown, Seattle.
   - The region is the full state name from `STATEORCOUNTRYDESCRIPTION`: Massachusetts, California, Montana, Washington.
   - The country code is US.
   - `effective_date` equals `FILING_DATE` on every line.

   This is the same convention as the IPEDS-sourced university `headquarters_area` values already in the dataset, for example "Boston" / "Massachusetts" / "US".
3. **Currency.** I checked each company's official website on 2026-12-18 between 06:42Z and 06:46Z:
   - **curl:** generic desktop Chrome User-Agent, no email or contact header.
   - **Built-in browser:** my own tab, for pages that refused curl.
   - **Interaction:** none. No logins, no forms, and I did not click any cookie banner. Electrified Thermal's site served a bot challenge, which I did not try to pass.

   | Record | Page (HTTP status) | Names the Form D city? |
   |---|---|---|
   | acumino | acumino.ai/ and /jobs/ (200) | Yes. Boston, MA address, next to a Mountain View, CA address and offices in Greece and Auckland. No HQ label. |
   | axoft | axoft.us/about (200) | Yes. Every open role is in Cambridge. |
   | cambridge-terahertz | thzcorp.com/, /about/, /contact/, /careers/ (200) | **No.** Lists "Santa Clara, CA" and "Cambridge, MA". Never names Sunnyvale. |
   | code-metal | codemetal.ai/company (200) | Yes. Offices in Boston, San Francisco and Washington, D.C. 30 of 47 roles are at the "Boston Hub". |
   | electrified-thermal-solutions | electrifiedthermal.com: bot challenge (202 to curl; "Robot Challenge Screen" in the browser), not passed. jobs.lever.co/ElectrifiedThermalSolutions (200), the record's own recruiting route | **No.** Every open role is in "Charlestown, MA". Medford is never named. |
   | kytopen | kytopen.com footer (200) | Yes. Cambridge, MA address. |
   | magnendo | magnendo.com/careers (200) | Yes. Every role is "Newton, MA (On-Site)". |
   | nanopath | nanopath.com footer (200) | Yes. Cambridge, MA address. |
   | pison-technology | pison.com and /about-us/ footer (200) | Yes. "Boston, MA." |
   | realtime-robotics | rtr.ai/contact/ (200) | Yes. "Boston HQ" with a Boston, MA address. |
   | sec-1373715 (ServiceNow) | servicenow.com/company/locations.html (curl failed with an HTTP/2 stream error; read in the browser) | Yes. "Company headquarters", Santa Clara, CA. |
   | sec-1640147 (Snowflake) | snowflake.com/en/contact/ (curl 403; read in the browser) | **No.** "Menlo Park (HQ)", California, US. The page never mentions Bozeman. |
   | sec-50863 (Intel) | intel.com refused curl (403). In the browser: intc.com/about-intel/contacts and the intel.com Intel Museum page | Yes. Both give 2200 Mission College Blvd., Santa Clara, CA. Neither uses the word "headquarters". |
   | sec-883241 (Synopsys) | synopsys.com/company/contact-synopsys/office-locations.html (200) | Yes. "Synopsys Corporate Headquarters", Sunnyvale, CA. |
   | tutor-intelligence | tutorintelligence.com/about and /careers (200) | Yes. Says it is headquartered in Watertown, Massachusetts. |
   | wibotic | wibotic.com/contact-us/ (200) | Yes. Office and mailing address in Seattle, WA. |

   Notes on the two flagged lines:
   - **Snowflake.** The ambiguity note said the company has no single headquarters. Its site no longer says that: it now labels Menlo Park as HQ. Bozeman is where its SEC filings place it, and the site does not name Bozeman at all. Publishing "Bozeman, Montana" as a headquarters area would mislead users.
   - **Cambridge Terahertz.** Its only Form D, from 2025, says Sunnyvale. The site now gives Santa Clara and Cambridge and names neither as HQ.

   Both are conflicts. If a value is wanted for either, it needs a new proposal that cites the company page as its source.
4. **Is "headquarters_area" a fair reading of Form D's "principal place of business"?** Mostly yes, with two caveats.

   Form D item 2 asks for the street address of the issuer's principal place of business. In practice that is where the company is run from. For the small private companies that make up most of this batch, that is what a job-seeker means by HQ, and the dataset's city-level `headquarters_area` is coarse enough to fit.

   - **Caveat 1: it goes stale.** It is a snapshot the issuer reports at filing time. Electrified Thermal and Cambridge Terahertz show how quickly it can go out of date, so a website check, or the mid-2024 hold rule, should go with it.
   - **Caveat 2: some issuers don't mean HQ.** For distributed or no-HQ companies (Snowflake), Form D gives a legal or filing address, not a self-described headquarters.

   My recommendation: use Form D for `headquarters_area` only when the company's own site still names the same city. Otherwise hold the line.

   The field has no `as_of` or `verification` block. The filing date should therefore stay in the evidence locator, as the proposals already do.
5. **Target field and sources.**
   - **Target field:** on all 16 records, `headquarters_area.value` is `{city: null, region: null, country_code: null}`, `evidence` is `[]`, `review_status` is null, and `value_status.headquarters_area` is `not_researched`.
   - **Source entries:** every source cited is already in `dataset/sources.json`: `sec-form-d-2025q1-d`, `-2025q2-d`, `-2025q3-d`, `-2025q4-d`, `-2026q1-d`, `-2026q2-d` and `-2026q3-d`. Each registered URL matches the proposal URL exactly, including the `datastandardsinnovation` path for 2026q2 and 2026q3.
   - **Reuse lines:** all seven still say legal name, CIK and jurisdiction of incorporation only. **The applier must widen them.**

   The accepted lines cite six of these: 2025q1, 2025q2, 2025q3, 2025q4, 2026q2 and 2026q3. A suggested reuse line: "Issuer legal name, CIK, jurisdiction of incorporation, and principal-place-of-business city and state only. No street, ZIP, phone, contacts, people or funding data."

   `sec-form-d-2026q1-d` is cited only by the Snowflake conflict, so it needs no change unless that line is later accepted.

   The proposals carry `source.url` rather than `source_id`. The applier should write the evidence as `{source_id: "sec-form-d-<quarter>-d", locator: <proposal locator>}`. The locators contain no street, ZIP or phone.
6. **Held entries.** I checked all 53, not only five, against my own rows. Every reason is accurate:
   - **28 entries:** no Form D row for the CIK in 2018q1 to 2026q3.
   - **25 entries:** the latest filing date and city are exactly as stated, and every latest filing is before 2024-07-01.

   Five spot-checks in detail:
   - **sec-1318605, Tesla.** A single row, `0001288257-18-000026`, 2018-11-20, PALO ALTO, CA. The hold is right: Tesla has since moved its headquarters to Texas.
   - **sec-769397, Autodesk.** A single row, `0001140361-18-032720`, 2018-07-17, SAN RAFAEL, CA. The hold is right: the data is old.
   - **sec-789019, Microsoft.** Two rows. The latest is `0001137638-20-000002`, 2020-07-24, REDMOND, WA. Held only for age. Redmond is probably still correct, but it needs a current source.
   - **volta-labs.** Three rows. The latest is a D/A, `0001914755-24-000003`, 2024-03-22, BOSTON, MA. That is before the cutoff, so the hold is correct.
   - **sec-320193, Apple.** No row in any of the 35 quarters, as stated.

   Two entries sit close to the cutoff: foray-bioscience (2024-03-14) and sec-1713683, Zscaler (2024-04-24). Both are correctly before July 2024.

## For the applier

- Apply the 13 accepted lines. Before doing so, widen the `reuse` line on `sec-form-d-2025q1-d`, `-2025q2-d`, `-2025q3-d`, `-2025q4-d`, `-2026q2-d` and `-2026q3-d` to cover city and state, as in point 5.
- Do not apply the 3 conflicts:
  - **sec-1640147, Snowflake.** Bozeman conflicts with the site's "Menlo Park (HQ)".
  - **cambridge-terahertz.** Sunnyvale conflicts with the site's Santa Clara and Cambridge.
  - **electrified-thermal-solutions.** Medford conflicts with the job board, which puts every role in Charlestown, MA.

  Leave these three fields null and `not_researched`. A later batch can propose values from the companies' own pages, as new sources.
- Consider recording the website currency check in the evidence. For example, add a second evidence entry that cites the company site, where one is already registered: `startup-site-<id>` exists for the startups. That shows the Form D place was confirmed as still current on 2026-12-18.
