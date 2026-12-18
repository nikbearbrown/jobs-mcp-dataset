# Review notes: batch 67, certification scope from exam domains

**Summary.** Both lines are accepted. All seven checks pass, and the CAPM hold is right.

- **Domain names.** Each value lists the issuer's own exam domain names, word for word and in the issuer's order. Numbering and weightings are dropped.
- **Exam codes.** The exam code on each page matches the record's `facts.exam_code`.
- **Pages.** Both are the issuer's own pages and both are current.
- **Field state.** The field is null and `not_researched` at HEAD f68dddc.
- **Sources.** Neither URL is registered yet. Register the Microsoft study guide as a new source. For AWS, update the existing `aws-cloud-exam` source in place rather than adding a second entry; see check 6.

I am an independent reviewer and did not write the proposals; I reviewed them on 2026-12-18. I fetched each page with curl, using a generic browser User-Agent that contains no email address. I did not read the coordinator's `certscope/` folder. The only files I wrote are `verdicts.jsonl` and this note.

| Line | record_id | Verdict |
|---|---|---|
| 1 | aws-certified-cloud-practitioner | accepted |
| 2 | microsoft-certified-azure-solutions-architect-expert | accepted |

## The seven checks

1. **Names appear exactly on the page.**
   - **AWS.** I fetched https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html (HTTP 200). Its html sha256 is `1744ce41cf09d4cfd5e3b11cc30d680f0bcf2bc3009ca59426ba523d082073db`, which matches the line. Its Content Outline lists "Content Domain 1: Cloud Concepts (24% of scored content)" through "Content Domain 4: Billing, Pricing, and Support (12% …)". All four names match exactly, and the weightings in the locator are right.
   - **Microsoft.** I fetched https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 (HTTP 200). Its html sha256 is `172702ee423e40ae9e32f8af0dd57e6c06cdb42f03000b87314264ce88c49b3c`, which matches the line. Under "Skills at a glance" it lists the four skill areas, with weightings of 25–30%, 20–25%, 15–20% and 30–35%. All four names match exactly.
2. **Exam code.** CLF-C02 matches the AWS record's `facts.exam_code`, and AZ-305 matches the Microsoft record's.
3. **Issuer's own page, and current.**
   - **AWS.** The page is on docs.aws.amazon.com. Its Revisions page lists guide versions 1.0 (June 24, 2026), 1.1 (August 28, 2026), 1.2 (September 24, 2026) and 1.3 (October 29, 2026). The AWS certification page still names CLF-C02 and announces no successor exam. Its only notice is that the Italian and German exam languages retire after December 31, 2026.
   - **Microsoft.** The page is on learn.microsoft.com. It says "Skills measured as of April 17, 2026" and "Last updated on 2026-10-30", and its change log compares the outline before and after April 17, 2026. It announces no upcoming update.
4. **Is a domain list a fair value for scope?** Yes. The issuer defines what a certification exam covers through these domains, so the list is accurate and not misleading. It is short (four items each) and contains names only, so the reuse is minimal. The value is a single string, as `record.schema.json` requires for `facts.scope.value`.

   There is one difference from the knowledge records. Those use a short list of areas, paraphrased in lowercase and joined by commas; for example, software-engineering has "Requirements, design, construction, testing, and maintenance" (SWEBOK knowledge areas). For certifications I recommend keeping the issuer's names verbatim, because the official names are the authority. They should be joined by "; ", because names such as "Billing, Pricing, and Support" contain commas. Suggested convention line:

   > **Certification `facts.scope`:** the issuer's own top-level exam domain or skill-area names for the record's current `exam_code`, verbatim and in the issuer's order, joined by "; ", without numbers or weightings. Cite the issuer-hosted exam guide, and set `as_of` to the date the outline takes effect, or to the date checked if the issuer gives none. If more than one exam is required, prefix each exam's list with its code. If no issuer-hosted outline can be read, hold the line.
5. **Field state at HEAD.** On both records, `facts.scope.value` is null and `value_status["facts.scope"]` is `not_researched`, matching each line's `current_value` and `current_status`.

   The base is 292e1ee and HEAD is now f68dddc. The two commits in between (19a2e7b and f68dddc) do not touch either certification record or these source URLs.
6. **Sources.** Neither URL, nor either proposed id, is in `dataset/sources.json`. The `new-sources.json` entries have the right shape: title, url, source_type, checked_on and reuse.
   - **AWS: replace rather than add.** `aws-cloud-exam` points at the directory URL. Fetched with curl, that URL returns a 2.3 KB shell whose only effect is a meta refresh, with a JavaScript fallback, to `cloud-practitioner-02.html`. The directory URL and the .html page are therefore the same document, so the dataset should not register it twice.

     Update `aws-cloud-exam` in place:
     - Set `url` to the .html page.
     - Set `checked_on` to 2026-12-18.
     - Widen `reuse` from "Paraphrased factual summary only…" to cover verbatim domain names, for example "Exam code and exam domain names only; no other page text". The earlier commit 871f073, which widened the reuse lines of hospital homepage sources, sets the precedent.

     Then cite `aws-cloud-exam` for the scope value and drop `aws-clf-c02-exam-guide`. Only the AWS record cites `aws-cloud-exam`, and its `exam_code` locator "Exam guide heading" still holds on the .html page, whose heading is "AWS Certified Cloud Practitioner (CLF-C02)".
   - **Microsoft: add alongside.** The study guide is a different page from the registered credential page (`lex-verified-microsoft-certified-azure-solutions-architect-expert`), so register `ms-az-305-study-guide` as a new source.
7. **CAPM hold: right.**
   - The record's `facts.exam_code` is null, so check 2 cannot be applied.
   - pmi.org returned HTTP 403 to my curl request. I did not try to get around that.
   - The coordinator reports that the Exam Content Outline is reachable only through a third-party flipbook viewer, which is not the issuer's own page.

   Keep the line held until PMI hosts a readable outline on its own site.

## Suggested `as_of`

- **AWS.** The guide gives no date for the domains themselves. Use 2026-12-18, the date checked, and put "exam guide version 1.3 (2026-10-29)" in the locator.
- **Microsoft.** Use 2026-04-17, the line's `effective_date` and the page's "Skills measured as of" date.

## Limits

- I checked the pages as served on 2026-12-18. Exam outlines change, so re-check them if the exam code changes. AWS publishes guide revisions on its Revisions page, and Microsoft publishes changes in the study guide's change log.
- I copied the fetched pages and my text extractor to `<scratch>/reviewer-3435/fetch67/` and `<scratch>/reviewer-3435/scripts/htmltext.py`.
