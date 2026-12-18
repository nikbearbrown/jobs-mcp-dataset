# Azure Administrator Associate issuer link review notes (batch 78c), 2026-12-18

## Summary

I accepted the line, with a locator override. It sets `facts.issuer_organization_id` on the new record to `sec-789019` (MICROSOFT CORP), the same issuer link the AZ-305 record has.

The override is needed because batch 39's locator names a header banner link to https://www.microsoft.com, and that link is not in the static HTML; a script builds the header. The override keeps only the parts I could confirm with curl.

Apply after batch 78. I am a separate reviewer. I wrote only `verdicts.jsonl` and this note.

## Checks

- **Fetch.** https://learn.microsoft.com/en-us/credentials/ returned HTTP 200 at 09:51:59 UTC, with sha256 `4ea3fd99e1dcc035…`. The URL is already registered as `org-site-microsoft-learn-credentials`.
- **What is in the static HTML:**
  - the h1 "Microsoft Credentials";
  - the footer line "© Microsoft 2026", with footer links to microsoft.com, such as Trademarks at https://www.microsoft.com/legal/intellectualproperty/Trademarks/.
- **What is not:** the banner link "Microsoft" to https://www.microsoft.com. The header is loaded by script (meta `uhfHeaderId`), and its static `<header>` holds only a skip link and placeholders. Batch 39 likely read a rendered page.
- **The AZ-104 credential page** has the same footer and sits under `/en-us/credentials/certifications/`.
- **The target.** `sec-789019` is MICROSOFT CORP, with `website_url` https://www.microsoft.com/.
- **State.** The field will be null and `not_researched` once batch 78 creates the record, which matches the proposal.

## Locator override (required)

`Heading "Microsoft Credentials"; footer "© Microsoft 2026", with footer links to microsoft.com (Trademarks)`

When applying, use the AZ-305 record's verification values for consistency:
- `--authority "Issuer's own credentials page"`
- `--method "Issuer named on its certification program page"`
