# Review notes: batch 50, university `legal_name` (IRS exempt-organization file)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working folders or copies. I fetched every source again, wrote my own checking code in my own folder, and ran it with `python3 -I`. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order. This review changed no dataset records, sources, receipts, scripts or git state, and wrote nothing on the cluster.

## Result

| Verdict | Count |
|---|---|
| accepted | 7 |
| needs_more_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

All 7 values are right. The EIN chain holds for every line, and each value is also stated by the institution itself or by its self-reported federal research profile. Boston College needs a locator change before applying (see "For the applier"). The UMass Boston hold is correct.

| Record | IPEDS UNITID → EIN | IRS NAME for that EIN | Value | Second leg (institution's own statement) |
|---|---|---|---|---|
| boston-college | 164924 → 042103545 | BOSTON COLLEGE TRUSTEES | Trustees of Boston College | BC research institutional profile: Legal Name "Trustees of Boston College", EIN 04-2103545; footer; FDP |
| boston-university | 164988 → 042103547 | TRUSTEES OF BOSTON UNIVERSITY | Trustees of Boston University | BU research "institutional numbers and rates": legal name "Trustees of Boston University", EIN 04-2103547; footer; FDP |
| brandeis-university | 165015 → 042103552 | BRANDEIS UNIVERSITY | Brandeis University | FDP legal entity name; footer |
| harvard-university | 166027 → 042103580 | PRESIDENT AND FELLOWS OF HARVARD COLLEGE | President and Fellows of Harvard College | FDP (Harvard University entry) legal entity name; HMS research admin "Legal name: President & Fellows of Harvard College" |
| mit | 166683 → 042103594 | MASSACHUSETTS INSTITUTE OF TECHNOLOGY | Massachusetts Institute of Technology | FDP legal entity name (homepage has no copyright line) |
| northeastern-university | 167358 → 041679980 | NORTHEASTERN UNIVERSITY | Northeastern University | FDP legal entity name; footer |
| tufts-university | 168148 → 042103634 | TRUSTEES OF TUFTS COLLEGE | Trustees of Tufts College | Tufts bylaws, Article I s.1.1 (legal corporate name); FDP |

## What I fetched

All times UTC on 2026-12-18. Downloads went to `<scratch>/reviewer-5051/`. I used a generic browser User-Agent with no contact details.

| Source | Status | Time | Notes |
|---|---|---|---|
| https://www.irs.gov/pub/irs-soi/eo_ma.csv | 200 | 06:44:01 | 7,837,724 bytes; Last-Modified Mon, 07 Dec 2026 05:12:24 GMT; sha256 `0770e34095a966258ed27c1b29baf863c203e64d3182802a1e4f73112e43d135`. This matches the prefix in the proposals. UTF-8, 44,498 rows. |
| https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip | 200 | 06:44:02 | 1,088,372 bytes; Last-Modified Sun, 21 Sep 2025; sha256 `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345`. This is the same hash as the cluster copy `<research-cluster>/jobs/academic-jobs/data-sets/ipeds/raw/2024/HD2024.zip` (read from its SHA256SUMS). Member `HD2024.csv` sha256 `d7b20e136fd971d7dce8ad6ec9b7002f0f281f133959f2c3a6c089a5a4610fe5`: UTF-8 with BOM, 6,072 rows. |
| Homepages: bc.edu, bu.edu, brandeis.edu, harvard.edu, mit.edu, northeastern.edu, tufts.edu, umb.edu | 200 each | 06:46:27–06:46:36 | I read the copyright and footer lines with curl. All match the proposals' evidence summaries. |
| https://www.bc.edu/bc-web/research/sites/vice-provost-for-research/research-administration/institutional-profile.html | 200 | 06:49:55 | sha256 `5b98619242d8e0f9c137cd703d570a3c1f11d9260774f9a49343642362775cb6`. Gives Legal Name "Trustees of Boston College" and EIN 04-2103545. |
| https://www.bu.edu/research/information-for/tools-resources/institutional-numbers-and-rates/ | 200 | 06:49:58 | Redirects to `.../funding-grants/grant-management-tools-resources/institutional-numbers-and-rates/`. sha256 `b041ce91b12b6d65c08ac5d1ec23365240502b3f579c67224d74a2224fdd886c`. Gives the Charles River Campus legal name "Trustees of Boston University" and EIN 04-2103547. |
| https://osp.finance.harvard.edu/institutional-fact-sheet | 403 | 06:49:57 | Not read; it also returned 403 through WebFetch. The oc.finance.harvard.edu EIN FAQ also returned 403. |
| https://researchadmin.hms.harvard.edu/about-us/institutional-information | 200 | 06:50:45 | sha256 `e1c5f11b8a737640546e10bcc07cfbb624ec01365c01424f93a2d3382a8125a8`. Gives "Legal name: President & Fellows of Harvard College" (no leading "The"). |
| https://trustees.tufts.edu/wp-content/uploads/2023_11_bylaws_2025_12-15.pdf | 200 | 06:50:23 | 419,711 bytes; sha256 `d685e92bdd23b8a4d2530b3276b5cd0a5944c897ed0a2d4dbb16cd5e2cd37984`. Text extracted with PDFKit. Title: "Bylaws of Trustees of Tufts College", amended by the Board of Trustees on November 4, 2023. Article I s.1.1 says the legal corporate name is TRUSTEES OF TUFTS COLLEGE, and that the name Tufts University is used for the institution as a whole. |
| FDP Expanded Clearinghouse: https://fdpclearinghouse.org/organizations (list) and organization pages 271, 242, 139, 88, 147, 269, 97, 96, 395 | 200 each | 06:51:03–06:51:28 | Institutions self-report these profiles. I took only the Legal Entity Name and EIN; the pages also show staff contacts, which I did not copy. Results: 271 Trustees of Boston College / 04-2103545; 242 Trustees of Boston University / 04-2103547; 139 Brandeis University / 04-2103552; 88 President and Fellows of Harvard College / 04-2103580; 147 Massachusetts Institute of Technology / 04-2103594; 269 Northeastern University / 04-1679980; 97 and 96 Trustees of Tufts College Inc / 04-2103634; 395 University of Massachusetts Boston / 04-3167352. |
| https://corp.sec.state.ma.us/CorpWeb/CorpSearch/CorpSearch.aspx | 302 loop | 06:51:59 | The Massachusetts corporations search redirected in a loop without a browser session. It is an ASP.NET postback form in any case, so I did not use it. No form was submitted. |

From the IRS file I read only the EIN and NAME columns. These notes contain no other IRS field.

## Checks

1. **EIN chain.** For each record I took the `ipeds` identifier from the record itself, not from the locator, and looked it up in HD2024.csv. All 8 UNITIDs match the locators.
   - The HD2024 `EIN` matches the locator EIN for all 7 lines.
   - `eo_ma.csv` has exactly one row for each of those EINs, and its NAME equals the NAME in the locator, character for character.
   - Harvard, BC, BU, Brandeis, MIT and Tufts each have an EIN that no other IPEDS unit shares.
   - Northeastern's EIN is also reported by UNITIDs 118888 (Northeastern University Oakland) and 482705 (Northeastern University Professional Programs). That is one legal entity with several IPEDS units, and it is consistent with the value.
2. **Other IRS rows by name** (EIN and NAME only). These rows show that the chain picks the institution and not an affiliate:
   - Boston College: the other rows are Boston College High School (a separate school) and alumni or publication entities.
   - Tufts: the other row is the Tufts College Alumni Association.
   - MIT: the other row is a welfare benefit plan trust.
   - Harvard, BU, Brandeis and Northeastern: no other rows with these names.
3. **Casing, word order and "The".** The dataset's existing legal names follow the organization's own rendering, for example "WiBotic Inc." and "FORAY bioscience, Inc.", not the registry's capitals. The proposed values follow the institutions' own renderings:
   - **Boston College:** "BOSTON COLLEGE TRUSTEES" is the IRS's own word order. The college's research-administration profile states the legal name as "Trustees of Boston College", and so do its copyright line and its FDP entry. The value is right.
   - **Harvard:** "The President and Fellows of Harvard College" in the footer uses a running-text article. Harvard's legal-name statements (the FDP entry for Harvard University and the HMS institutional information page) and the IRS have no "The". The value without "The" is right.
   - **Tufts:** the bylaws settle it. The legal corporate name is Trustees of Tufts College, and Tufts University is the name used for the institution. The FDP entry adds "Inc", but neither the bylaws nor the IRS does, so the value without "Inc" is right.
4. **Target state.** I checked at the proposals' `base_commit` `cf0604e`, and again at HEAD.
   - HEAD moved during my review: `9f6cc3c` → `b540bc0` (batch 47 accreditation, which touched these university records) → `6551f8b` at my last check.
   - At every point all 8 university records had `legal_name.value` null, empty evidence, and `value_status.legal_name` = `not_researched`.
   - `git diff cf0604e HEAD` on these records changes only `subtype_details.accreditation`. None of the 7 target files had uncommitted edits at my last check.
5. **Source registry.**
   - `https://www.irs.gov/pub/irs-soi/eo_ma.csv` is not in `dataset/sources.json`; I checked both the working tree and HEAD `6551f8b`, which has 495 entries.
   - The id `irs-eo-bmf-ma` is free. No other irs.gov URL is registered.
   - The new-sources entry is well formed.
6. **Shape.** `scripts/check_proposals.py` passes on the batch. I simulated the applier's `set` mode in memory with source `irs-eo-bmf-ma`, and all 7 resulting records validate against `dataset/record.schema.json`. Nothing was written.

## UMass Boston hold

I agree with the hold.
- HD2024 gives UNITID 166638 (CONTROL 1, public; system "University of Massachusetts") the EIN 043167352.
- The same EIN is reported by UMass Amherst, Lowell, Dartmouth, Chan Medical School and the Central Office.
- `eo_ma.csv` has no row for that EIN. Rows named "UNIVERSITY OF MASSACHUSETTS…" in the file are under other EINs and are not tied to this UNITID.
- FDP entry 395 self-reports "University of Massachusetts Boston" with EIN 04-3167352. That is a campus name sitting on a system-wide EIN, so it does not settle which legal entity owns the name.

A value needs a state source and a decision on system versus campus. The Massachusetts General Laws chapter for the University of Massachusetts (c. 75) is the likely lead; I did not check it. The hold reason is accurate as written.

## For the applier

1. **Locators: drop the IRS fields outside the reuse line.** All 7 proposal locators include `CITY`, `SUBSECTION` and `STATUS` from the IRS row. The new source's reuse line, and this review's brief, allow EIN and organization name only. The applier writes the proposal locator into the record unless it is overridden, so pass a locator override for all 7. Suggested text, with the same pattern for each line:
   - `eo_ma.csv row EIN 042103545 | NAME BOSTON COLLEGE TRUSTEES (IRS word order); EIN from IPEDS HD2024.csv UNITID 164924 (INSTNM Boston College), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 042103547 | NAME TRUSTEES OF BOSTON UNIVERSITY; EIN from IPEDS HD2024.csv UNITID 164988 (INSTNM Boston University), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 042103552 | NAME BRANDEIS UNIVERSITY; EIN from IPEDS HD2024.csv UNITID 165015 (INSTNM Brandeis University), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 042103580 | NAME PRESIDENT AND FELLOWS OF HARVARD COLLEGE; EIN from IPEDS HD2024.csv UNITID 166027 (INSTNM Harvard University), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 042103594 | NAME MASSACHUSETTS INSTITUTE OF TECHNOLOGY; EIN from IPEDS HD2024.csv UNITID 166683 (INSTNM Massachusetts Institute of Technology), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 041679980 | NAME NORTHEASTERN UNIVERSITY; EIN from IPEDS HD2024.csv UNITID 167358 (INSTNM Northeastern University), the UNITID in this record's external_ids`
   - `eo_ma.csv row EIN 042103634 | NAME TRUSTEES OF TUFTS COLLEGE; EIN from IPEDS HD2024.csv UNITID 168148 (INSTNM Tufts University), the UNITID in this record's external_ids`
2. **Boston College evidence.** The IRS row does not literally say "Trustees of Boston College". The dataset's earlier legal-name pass (`dataset/sec-issuer-identity-pass.md`) required the organization's own statement of the full legal name next to the registry row. Choose one:
   - **Preferred:** register BC's research institutional profile page (URL above; reuse "legal name and EIN only") as a source, and give the BC line a second evidence item citing it. The current `apply_reviewed_batch.py` attaches only one source per line, so this needs a manual edit or a separate run.
   - **Minimum:** keep the IRS-only evidence with the "(IRS word order)" locator above, so no reader thinks the IRS row reads the way the value does.
3. **Optional second leg for all 7.** If the maintainers want every legal name to carry the institution's own statement, as the SEC pass did, there are two candidates:
   - the FDP Expanded Clearinghouse organization pages listed above, with a reuse line such as "Legal entity name and EIN only; no contact names, emails, phone numbers or audit documents";
   - for Tufts, the bylaws PDF (reuse: "legal corporate name clause only").
   Neither is required for these verdicts.
4. **IPEDS reuse line.** `ipeds-hd2024` says "UNITID, reviewed name and website used". This batch also uses the HD2024 `EIN` column as a join key, and publishes it in the locator. Consider adding EIN to that reuse line.
5. **Versioned copy.** The project rule is that every download gets a versioned copy under `<research-cluster>` with a README giving URL, date, sha256 and licence. I found no copy of `eo_ma.csv` under `<research-cluster>/jobs/academic-jobs/data-sets/` or `<research-cluster>/jobs/data-sets/`; this was a read-only check. If none exists elsewhere, add one for the 2026-12-07 file (sha256 above). The IPEDS HD2024 copy already exists with the matching hash.
6. **`as_of`.** In `set` mode the applier uses `effective_date` 2026-12-07, the IRS file's Last-Modified date. That is appropriate.
