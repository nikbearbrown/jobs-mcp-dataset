# Review notes: batch 74b, nonprofit `legal_name` (Project Management Institute)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. The shared fetch log, the IRS check and the dry run are in `../74-nonprofit-new-record-pmi/review-notes.md`. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `Project Management Institute, Inc.`

PMI states this name for itself in its own Terms of Use. The IRS row agrees apart from IRS styling. PMI publishes no EIN on the pages I read, so the IRS row is a cross-check, not evidence. That follows the batch 64 convention for organizations without a published EIN, as with Draper in batch 64b.

## Checks

1. **Page and host.** I read https://www.pmi.org/terms in my own built-in-browser tab, read only, at about 09:49 UTC. No challenge was shown; curl gets a Cloudflare-served 403 "Error | PMI" page. The page title is "Terms of Use | PMI" and the H1 is "Terms of Use". pmi.org is the host of the new record's website_url.
2. **Exact quote.** Definition 2.8 reads, character for character: `2.8 The term "Site" refers to the website www.pmi.org, which is owned and operated by Project Management Institute, Inc.` The page uses straight double quotes, as the proposal's escaped locator does.
3. **Other statements on the same page:**
   - 2.11: the Mobile App is "owned and operated by Project Management Institute, Inc."
   - 2.5: `The term "PMI" refers to PROJECT MANAGEMENT INSTITUTE, INC.`
   - The preamble: the agreement is "by and between the Project Management Institute ("we", "us", "our" or "PMI") and you".
   - 14.1: the agreement is governed by the laws of the Commonwealth of Pennsylvania.

   So the defined term "PMI" and the organization's own name both resolve to Project Management Institute, Inc. The value follows the mixed-case form in 2.8 and 2.11, with the comma and "Inc.". The capitals in 2.5 are a defined-term style.
4. **Cross-checks.**
   - The privacy notice (https://www.pmi.org/privacy, read 09:52 UTC) gives a postal address for "Project Management Institute, Inc." in Newtown Square, PA.
   - The footer of the 403 error page reads "© Project Management Institute, Inc.".
   - IRS eo_pa.csv EIN 231887442 has NAME `PROJECT MANAGEMENT INSTITUTE INC`. That is the same name in IRS styling, with no comma or period.
5. **Identity.**
   - The record is the organization that runs pmi.org, and 2.8 names exactly that entity.
   - No parent or sibling competes for the name. The PMI Educational Foundation (EIN 232630701) is a separate 501(c)(3) entity with a different name. The other IRS rows called "Project Management Institute" are chapters: subordinates in group 3735 that PMI Inc. heads, or independent chapter corporations.
   - The record's display_name is "Project Management Institute", and 2.5 and the preamble tie "PMI" and "the Project Management Institute" to the Inc.
6. **Target state.** The record does not exist at HEAD (6a6b58c or 5a18526). After batch 74, legal_name comes from the nonprofit template as null and `not_researched`, matching the proposal's `current_status`.
7. **Registry.**
   - Neither `https://www.pmi.org/terms` nor the ID `org-page-pmi-terms-of-use` is in `dataset/sources.json`.
   - The reuse line, "Legal entity name only; no other terms text.", is narrow and fits. The locator quotes only the one defining sentence that carries the name.
8. **Shape.** `scripts/check_proposals.py` passes. The dry run applied the line and the dataset check passed (see the batch 74 notes).

## For the applier

- Apply after batch 74.
- `as_of` defaults to 2026-12-18. The Terms give no last-updated date, only that changes take effect on posting, so that is right.
- Optional locator override (this verdict's `checked_locator`), which adds definition 2.5: `Terms of Use, definition 2.8: "The term \"Site\" refers to the website www.pmi.org, which is owned and operated by Project Management Institute, Inc."; definition 2.5: "The term \"PMI\" refers to PROJECT MANAGEMENT INSTITUTE, INC."`
- Keep the IRS row in the receipt only, not as an evidence item.
