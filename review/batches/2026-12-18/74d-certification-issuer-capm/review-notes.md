# Review notes: batch 74d, certification `facts.issuer_organization_id` (CAPM)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. The shared fetch log and the dry run are in `../74-nonprofit-new-record-pmi/review-notes.md`. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `project-management-institute`. **One change is required before apply:** a locator override, because the breadcrumb quote has one word too many. Apply after batch 74.

## Checks

1. **Page.** I read https://www.pmi.org/certifications/certified-associate-capm in my own built-in-browser tab, read only, at about 09:49 UTC. No challenge was shown; curl gets a Cloudflare-served 403 "Error | PMI" page.
   - The canonical URL is the same as the cited URL.
   - The title is "Certified Associate in Project Management (CAPM)® Certification", and the H1 is "Certified Associate in Project Management (CAPM)®".
2. **Breadcrumb.** The nav with aria-label "Breadcrumb" reads `Home / Certifications / Certified Associate in Project Management (CAPM)®`.
   - The proposal quotes it with a trailing " Certification". That word is in the page title, not the breadcrumb.
   - The applier writes the proposal locator into the record unless overridden, so pass the override below.
3. **Footer.** "© 2026 Project Management Institute", as quoted.
4. **Issuer.** The page does not literally say "issued by", and it has no JSON-LD, so there is no `issuedBy`. Several things still make the issuer clear:
   - The credential is in the Certifications section of pmi.org.
   - The page speaks of "PMI certification holders" and a "PMI on-demand CAPM Exam Prep Course".
   - PMI's Terms say the site is owned and operated by Project Management Institute, Inc. (2.8).
   - The record's `facts.issuer_name` is already "Project Management Institute" (source_checked) from this same source.

   The link resolves that name to the new record. Batches 39 and 46 linked their issuers with similar evidence.
5. **Target state.** At 6a6b58c and at 5a18526, `facts.issuer_organization_id` is null with empty evidence, and `value_status` is `not_researched`. The record has no uncommitted edits.
6. **Registry and reuse.**
   - The URL matches exactly one registry entry, `lex-verified-certified-associate-in-project-management`, with reuse "Independent short factual summary and link; no third-party source prose copied."
   - That line is enough for an issuer link, and it does not need widening. An organization ID is a short factual statement, and the same source already supports `issuer_name`, `cost`, `renewal` and `official_url` in this record.
   - The locator quotes only a breadcrumb and a copyright line, as other locators for this source quote short labels such as the price block.
   - Batch 38 reused `ma-pe-board` ("Paraphrased factual summary only…") for a regulator link the same way.
7. **Reference.** The applier checks that `project-management-institute` exists, so batch 74 must be applied first. In the dry run, applied after 74, 74b, 74c and 74e, the line applied and the dataset check passed.

## For the applier

- **Required locator override** (`--locator-override` with `{record_id: locator}`):
  `{"certified-associate-in-project-management": "CAPM page on pmi.org: breadcrumb \"Home / Certifications / Certified Associate in Project Management (CAPM)®\"; footer \"© 2026 Project Management Institute\""}`
- **Suggested `--authority` and `--method`:** "Issuing organization's official certification page (see evidence)" / "Credential page in the issuer's own Certifications section, on the site its Terms of Use say Project Management Institute, Inc. owns; matches the record's issuer_name; reopened by a separate reviewer".
