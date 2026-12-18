# Review notes: batch 74e, nonprofit `subtype_details.registration_id` (Project Management Institute)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. The shared fetch log, the full IRS check (including the US-wide pass), the identity discussion and the dry run are in `../74-nonprofit-new-record-pmi/review-notes.md`. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `231887442`, the EIN as the IRS file gives it. **Required before apply:** the same reuse-line widening as 74c, because this locator also quotes STATUS. Apply after 74c.

This is the line where the identity tie matters most, because a wrong match would publish another organization's EIN. I judge the tie strong enough, for the reasons below. If the maintainers want an EIN only when the organization publishes it, this is the line to hold; nothing else depends on it.

## Checks

1. **Row.** This line uses the same `eo_pa.csv` file as 74c (Last-Modified 2026-12-07, sha256 `c0b6625e…6080ddd`, re-downloaded 09:45:33 UTC). It has exactly one row for EIN 231887442, and the locator's values match it.
2. **Identity.** pmi.org publishes no EIN on the pages I read: the homepage, terms, CAPM page, purchasing terms, contact page and privacy notice. The tie rests on four things:
   - **Own legal name.** PMI's Terms say the site and app are "owned and operated by Project Management Institute, Inc." (2.8, 2.11), and that "PMI" means PROJECT MANAGEMENT INSTITUTE, INC. (2.5). The row's NAME is PROJECT MANAGEMENT INSTITUTE INC.
   - **Place.** The Terms (14.1) and the Purchasing Terms choose Pennsylvania law and courts. The privacy notice gives "Project Management Institute, Inc." a postal address in Newtown Square, PA. The row is in the Pennsylvania file, and its CITY is NEWTOWN SQ.
   - **Structure.** The row is ORGANIZATION 1 (corporation) and AFFILIATION 6 (central parent of a group ruling), and it is the only parent of group exemption 3735. I streamed eo1 to eo4 (1,990,059 rows, allowed columns only): group 3735 has 1 parent and 122 subordinate chapter rows in 43 states, nearly all named "PROJECT MANAGEMENT INSTITUTE". PMI's homepage footer links "Local Chapters".
   - **Rivals ruled out.** Across the US, three more rows have the exact NAME PROJECT MANAGEMENT INSTITUTE INC: EINs 311280881 (OH), 300783615 (TX) and 481178075 (KS). All three are AFFILIATION 9 subordinates with ORGANIZATION 5 (association), so they are chapters, not the corporation that owns pmi.org. The PMI Educational Foundation (EIN 232630701, PA) has a different name and is a separate 501(c)(3).

   The proposal says the tie is "by exact legal name and group parentage". That is right in substance, but the name match alone is not unique outside Pennsylvania.
3. **Does a nine-digit EIN belong in registration_id?** Yes.
   - It is the nonprofit family's only identifier slot.
   - The nonprofit `external_ids` enum has no EIN scheme, and its fallback `other` would not name the scheme either.
   - Nine digits with no hyphen match the cited file and keep joins simple; a display can add the hyphen (23-1887442).
   - The field has no scheme of its own, so the evidence must say it is an EIN. The locator does ("row EIN …"), and the applier's `--authority` and `--method` should say so too.
   - Suggested convention: for US exempt organizations, registration_id is the IRS EIN, nine digits with no hyphen, as in the EO BMF.
4. **Target state.** The record does not exist at HEAD. After batch 74, the field comes from the template as null and `not_researched`.
5. **Registry.** There is no `new-sources.json` in this folder. The URL resolves to `irs-eo-bmf-pa` only after 74c registers it; applied first, or with 74c held, the applier stops with "source URL must match exactly one registry entry".
6. **Reuse line.** The locator includes `STATUS 01`, which the `irs-eo-bmf-pa` line (from 74c) does not list. See 74c.
7. **Shape.** `scripts/check_proposals.py` passes. The dry run applied the line after 74c and the dataset check passed.

## For the applier

1. **Order.** Apply after 74 and 74c.
2. **Required, one of two:**
   - widen the `irs-eo-bmf-pa` reuse line as in 74c, or
   - override this locator to drop STATUS, for example `eo_pa.csv row EIN 231887442 | NAME PROJECT MANAGEMENT INSTITUTE INC | GROUP 3735 | AFFILIATION 6 | ORGANIZATION 1 | SUBSECTION 06`.
3. **`as_of`.** `--as-of 2026-12-07` (the file's Last-Modified date), as for 74c.
4. **Suggested `--authority` and `--method`:** "IRS Exempt Organizations Business Master File (Pennsylvania extract)" / "EIN of the sole parent row of the organization's chapter group exemption, tied by the organization's own legal-name statement and Pennsylvania address; stored as nine digits as in the file; reopened by a separate reviewer".
