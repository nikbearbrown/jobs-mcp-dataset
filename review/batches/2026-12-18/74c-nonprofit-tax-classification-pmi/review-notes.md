# Review notes: batch 74c, nonprofit `subtype_details.tax_classification` (Project Management Institute)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. The shared fetch log, the full IRS check (including the US-wide pass), the identity discussion and the dry run are in `../74-nonprofit-new-record-pmi/review-notes.md`. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `501(c)(6)`. **One change is required before apply:** the locator quotes STATUS and an IRS documentation label that the new reuse line does not cover. Widen the line (preferred) or override the locator.

## Checks

1. **File.** I downloaded `https://www.irs.gov/pub/irs-soi/eo_pa.csv` at 09:45:33 UTC into a new, empty scratch folder.
   - It has Last-Modified Mon, 07 Dec 2026 05:12:44 GMT, 14,520,162 bytes and sha256 `c0b6625ee4c2f5e397f694541777e9737036aae466c81ded3bbabf5ab6080ddd`, which matches the proposal's `c0b6625e…6080ddd`. It has 82,734 rows.
   - I read only the allowed columns.
2. **Row.** There is exactly one row for EIN 231887442: NAME PROJECT MANAGEMENT INSTITUTE INC, GROUP 3735, SUBSECTION 06, AFFILIATION 6, CLASSIFICATION 2000, ORGANIZATION 1, STATUS 01. Every value in the locator matches.
3. **Code meanings** (https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf, "January 2026", sha256 `1ebe7a27…d3350eeae4`):
   - "Subsection Codes are the codes shown under section 501(c) of the Internal Revenue Code of 1986". So 06 is 501(c)(6).
   - The table gives 06 / 2 = "Business League". CLASSIFICATION is a four-position field that holds one to four codes, so 2000 is the single code 2.
   - Affiliation 6 is a central parent (group ruling), not a church or 501(c)(1) organization; 9 is a subordinate in a group ruling.
   - Organization 1 is a corporation; 5 is an association.
   - Status 01 is an unconditional exemption.

   Every meaning the proposal gives is right.
4. **Identity.** pmi.org publishes no EIN. The proposal's "exact legal name" match is unique only within the Pennsylvania file: across the US, three subordinate chapter rows (OH, TX, KS) also have the NAME PROJECT MANAGEMENT INSTITUTE INC.
   - What ties this row to the record: it is the sole parent of group exemption 3735, which holds 122 subordinate PMI chapters in 43 states. Of the four same-name rows, it is the only corporation and the only one in Pennsylvania. PMI's own Terms choose Pennsylvania law, and its privacy notice gives Project Management Institute, Inc. a Newtown Square, PA address.
   - This value does not depend on the tie in any case: every row in group 3735 is 06/2000, and so are all four same-name rows.
   - The proposal's ambiguity note also leaves out one Pennsylvania row: the PMI Educational Foundation (EIN 232630701, 501(c)(3)). It has a different name and does not compete.
5. **Value format.** `501(c)(6)` is the usual way to write the IRC paragraph, and it follows from the documentation's own definition of SUBSECTION. This is the first populated `tax_classification` in the dataset. Suggested convention: the value is `501(c)(N)` from SUBSECTION, and the classification label and status go in the locator.
6. **Target state.** The record does not exist at HEAD. After batch 74, the field comes from the template as null and `not_researched`.
7. **Registry.** Neither `https://www.irs.gov/pub/irs-soi/eo_pa.csv` nor the ID `irs-eo-bmf-pa` is in `dataset/sources.json`. Only `irs-eo-bmf-ma` (eo_ma.csv) is registered from irs.gov.
8. **Reuse line.** "EIN, organization name, and subsection, classification, affiliation, group and organization codes only; no care-of names, street addresses or financial fields."
   - It is narrow, but the locator also quotes `STATUS 01` and the label "Business League" from a different IRS document (eo-info.pdf).
   - Batch 50 had the same problem: its locators carried IRS fields outside the line, and the reviewer required overrides.
9. **Shape.** `scripts/check_proposals.py` passes. The dry run applied the line and the dataset check passed.

## For the applier

1. **Required, one of two:**
   - **(a) Preferred.** Widen the `reuse` of `irs-eo-bmf-pa` in this folder's `new-sources.json` before applying, to: "EIN, organization name, and subsection, classification, affiliation, group, organization and status codes only, with code meanings from the IRS EO BMF documentation (eo-info.pdf); no care-of names, street addresses, city, ZIP or financial fields." This follows batch 61, which folded dictionary labels into the data source's line.
   - **(b)** Keep the line and override the locator: `eo_pa.csv row EIN 231887442 | NAME PROJECT MANAGEMENT INSTITUTE INC | SUBSECTION 06 | CLASSIFICATION 2000 | AFFILIATION 6 | GROUP 3735 | ORGANIZATION 1`.
2. **`as_of`.** `effective_date` is null, so the default would be 2026-12-18. Batch 50 used the IRS file's Last-Modified date; `--as-of 2026-12-07` keeps the IRS passes consistent.
3. **Suggested `--authority` and `--method`:** "IRS Exempt Organizations Business Master File (Pennsylvania extract)" / "SUBSECTION code read against the IRS EO BMF documentation; row tied to the organization as the sole parent of its chapter group exemption, with the organization's own legal-name statement; reopened by a separate reviewer".
4. **Order.** Apply after 74 and before 74e: 74e has no new-sources file and relies on this batch registering `irs-eo-bmf-pa`.
5. **Versioned copy.** If no versioned copy of this `eo_pa.csv` (2026-12-07, sha256 above) exists under the project's data store, add one. I made no cluster check.
