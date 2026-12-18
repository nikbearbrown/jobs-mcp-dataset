# Credentials review notes, 2026-12-18

Independent reviewer pass over batches 04 to 09 (certification and license fields). I did not write these proposals. Every page below was reopened on 2026-12-18 between about 00:20 and 00:40 EST. I wrote only the `verdicts.jsonl` files in each batch folder and this note. I did not edit records, sources or git state.

## Result

| Batch | Lines | Accepted | Needs evidence |
|---|---|---|---|
| 04-certification-renewal | 3 | 3 | 0 |
| 05-certification-cost | 3 | 2 | 1 (source_only, Microsoft) |
| 06-certification-exam-code | 1 | 1 | 0 |
| 07-certification-official-url | 1 | 1 | 0 |
| 08-license-renewal | 1 | 1 | 0 |
| 09-license-official-url | 1 | 1 | 0 |
| **Total** | **10** | **9** | **1** |

No conflicts, rejections or duplicates.

## Baseline checks

- All proposals pin `base_commit` d19d7e80072402741e3608b278d3a279ef557a90, which is HEAD of `overnight/2026-12-18-dataset-batches`. The four target records have no working-tree changes.
- In every target record, `value_status` for the proposed field is `not_researched` and the stored value is null or all-null. That matches each proposal's `current_status`, so nothing would be overwritten.
- Every proposed value fits the working schema (`dataset/record.schema.json`). Renewal units use the `years` enum. Cost currency is a 3-letter code and `as_of` is a date. Both URLs match the `^https?://` pattern.

## URLs opened

| URL | Method | Result |
|---|---|---|
| https://aws.amazon.com/certification/certified-cloud-practitioner/ | curl (browser UA) | 200; title and canonical link match the URL |
| https://aws.amazon.com/certification/policies/before-testing/ | curl | 200; exam price table (cross-check only) |
| https://learn.microsoft.com/en-us/credentials/certifications/renew-your-microsoft-certification | curl | 200; `updated_at` 2025-01-14 |
| https://learn.microsoft.com/en-us/credentials/certifications/renew-your-microsoft-certification-faq | curl | 200; `updated_at` 2025-08-07 (cross-check only) |
| https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/ | curl | 200; `updated_at` 2026-11-05 |
| https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/renew/ | curl | 200; `updated_at` 2024-04-17 (cross-check only) |
| https://learn.microsoft.com/en-us/credentials/certifications/exams/az-305/ | curl | 200; `updated_at` 2026-11-05 (cross-check only) |
| https://www.pmi.org/certifications/certified-associate-capm | curl returned 403, so read in the built-in browser | read in browser; served from PMI's USA store, currency USD |
| https://www.mass.gov/how-to/renew-your-professional-engineer-or-land-surveyor-license | curl returned 403, so read in the built-in browser | read in browser |
| https://www.mass.gov/how-to/apply-for-a-professional-engineer-or-professional-land-surveyor-license | curl returned 403, so read in the built-in browser | read in browser |

In the browser I only read pages. I did not log in, click Apply or Buy, or accept any banner. On the PMI page I ran one read-only script to find the page's currency. The price block shows only "$". The page's embedded store settings say country USA and currency USD.

## Per-line findings

**04 renewal.** All three accepted.
- **AWS Certified Cloud Practitioner.** The FAQ on the AWS page states the certification is valid for 3 years, which supports `{3, years}`. The page's recertification text also mentions a Cloud Quest option whose free beta "concludes the end of July 2025". That text is out of date, but it does not affect the validity period.
- **CAPM.** The PMI page asks for 15 PDUs in each 3-year cycle, so `{3, years}` describes the maintenance cycle.
- **Azure Solutions Architect Expert.** The cited page is a general program page, not one for this credential. It does name the tier: it asks about renewing an associate, expert, or specialty certification, and says passing extends the certification one year from its expiry date. This credential is an Expert certification. Its own page says role-based certifications expire unless renewed and links to a renewal page for this exact credential (`.../azure-solutions-architect/renew/`). The FAQ, not cited in the proposal, also says role-based certifications expire after one year. The proposer's ambiguity note understates the support, because the cited page names the expert tier. Suggestion: when applying, add the credential-specific renewal page as a second evidence locator so the record names this exact credential.

**05 cost.**
- **AWS: accepted.** The certification page shows Cost 100 USD. The linked pricing page shows Foundational $100, with separate EUR, AUD, JPY, KRW, CNY and INR prices. It also says prices are for one exam attempt and taxes may apply. "Exam fee" is accurate. "Exam fee per attempt" would be more precise, but "Exam fee" is not overclaiming.
- **CAPM: accepted.** The page shows member price $225 and full price $300. The fee is due only after the application is accepted. Two cautions:
  - The page was served from the USA store. The page text has no "USD", so the currency comes from the store settings described above.
  - Other PMI country stores may show different prices. The basis text does not say "US store". If the applier can annotate, add that.
- **Azure Solutions Architect Expert: needs_evidence.** This line is `source_only`. Both the certification page and the AZ-305 exam page say the price depends on the country or region where the exam is proctored. Neither page's HTML contains an amount. Next step: a dated price for one stated country, read from Microsoft's exam page with that country selected.

**06 exam code: accepted.** The page lists AZ-305 as the single required exam: "AZ-305: Designing Microsoft Azure Infrastructure Solutions". The Azure Administrator Associate is a prerequisite certification, not a second exam code for this record. The page notes the English exam was updated on April 17, 2026.

**07 AWS official_url: accepted.** The URL is AWS's own page for exactly this credential. Its embedded links point to CLF-C02 exam prep, which matches the record's existing `exam_code`.

**08 MA PE renewal: accepted.** The page is offered by the Division of Occupational Licensure and the Board of Registration of Professional Engineers and Land Surveyors. It says licenses expire every two years on June 30 of even years. The fee table says the $150 renewal fee covers all engineer types and licenses, so the rule covers the PE license.

**09 MA PE official_url: accepted.** The URL is the regulator's application page. One caution: it is a joint page for professional engineer and professional land surveyor licenses. It is the same URL as the record's existing `ma-pe-license` source. The board's organisation page (https://www.mass.gov/orgs/board-of-registration-of-professional-engineers-and-land-surveyors, already source `ma-pe-board`) is an alternative. I did not reopen that page today.

## Source registry (`new-sources-credentials.json`)

- The three new IDs (`aws-ccp-page`, `ms-cert-renewal`, `ma-pe-renewal`) do not clash with any existing ID or URL in `dataset/sources.json`. Their `source_type` values are already used in the registry, and their reuse notes are limited to short factual restatements. Fine.
- Three proposals cite URLs that already have source IDs:
  - The CAPM lines use the URL of `lex-verified-certified-associate-in-project-management`.
  - Batches 05 (Microsoft line) and 06 use the URL of `lex-verified-microsoft-certified-azure-solutions-architect-expert`.
  - Batch 09 uses the URL of `ma-pe-license`.

  The applier should cite those existing IDs and update `checked_on` to 2026-12-18. Adding duplicate entries would be wrong.
- If the suggested second locator for the Microsoft renewal is used, the credential-specific renewal page (https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/renew/) would need its own source entry.

## Leads seen but not reviewed (not verdicts)

- **Massachusetts PE license cost.** The application page lists an Application Fee of $82 and a License Fee of $150. The renewal page lists a $150 renewal fee and a $57 late fee. This is a possible future `facts.cost` batch. It needs its own proposal, and a decision on which fee the `basis` should describe.
- **AWS exam languages.** The AWS page says the Italian and German versions of the exam retire after December 31, 2026. No current field holds this.
