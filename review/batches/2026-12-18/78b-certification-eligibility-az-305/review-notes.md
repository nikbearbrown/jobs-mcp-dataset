# AZ-305 prerequisite eligibility item review notes (batch 78b), 2026-12-18

## Summary

I accepted the line, with a locator override. It appends one `facts.eligibility` item to `microsoft-certified-azure-solutions-architect-expert`, pointing at the Azure Administrator Associate record.

- **`eligibility` is the right strength.**
- **The registered source's reuse line covers the prerequisite.**
- **The locator should not quote the page's whole sentence,** so an override restates it briefly.

Apply after batch 78. I am a separate reviewer. I wrote only `verdicts.jsonl` and this note.

## Checks

- **Fetch.** https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/ returned HTTP 200 at 09:51:58 UTC, with sha256 `f7bc041f…`, the same as the proposal.
  - The static HTML has "Prerequisites: 1 certification" and "Required exams: AZ-305" in the summary.
  - Under "Certification prerequisites" it says the Azure Administrator Associate certification must be earned to become an Azure Solutions Architect Expert, and it names that certification.
- **The item.**
  - `target_id` is the batch 78 record. The apply script's `_references` check refuses an unknown target, so 78 must come first.
  - `authority` "Microsoft" is right.
  - `jurisdiction` null fits a credential that is not tied to a jurisdiction.
  - The page states no dates, so `effective_from` and `effective_to` are null.
- **Strength: `eligibility` is right.** This is the issuer's own condition for earning the credential.
  - `legally_required` needs a law or regulation.
  - `employer_required` needs an employer's hiring rule.
  - `preferred` and `typical` are too weak for "must earn".
- **Field state.** `facts.eligibility` is `[]` and `not_researched` at HEAD `2ac5e75`, and the record is unchanged since base `5a18526`. No record in the dataset has eligibility items yet, so this is the first.
- **Reuse.** `lex-verified-microsoft-certified-azure-solutions-architect-expert` allows an "Independent short factual summary and link; no third-party source prose copied."
  - A structured prerequisite link is a short factual summary and a link, so the fact is covered.
  - The proposal's locator, though, quotes the page's whole prerequisite sentence, about 25 words. That is page prose and sits uneasily with the "no … prose copied" clause.

## Locator override (recommended)

`"Certification prerequisites" section: the Microsoft Certified: Azure Administrator Associate certification must be earned to become a Microsoft Certified: Azure Solutions Architect Expert; summary line "Prerequisites: 1 certification"`
