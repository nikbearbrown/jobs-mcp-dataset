# Arista website re-cite review notes (batch 70c), 2026-12-18

## Summary

I accepted the single line. It sets `sec-1596532` (Arista Networks, Inc.) `website_url` to https://www.arista.com/.

- The footer names the company, and no bot check appeared.
- The value is the right root.
- The Wikidata join holds.
- The field is still empty.
- Nothing is already registered.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state. I did not fetch sec.gov. I used one new tab of my own and closed it. I did not touch the `seed` tab.

| Lines | Accepted | Needs more evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 |

## Checks

1. **The footer text is on the page.**
   - At 09:44:59 UTC, https://www.arista.com/ landed on https://www.arista.com/en/, titled "Data-Driven Cloud Networking - Arista".
   - The `<footer>` element holds "© 2026 Arista Networks, Inc. All rights reserved.", the record's own name and the locator's quote exactly.
   - No CAPTCHA, Turnstile or "verify you are human" check appeared. The HTML has no challenge markers.
   - I made no clicks, logins, forms or banner answers. I only scrolled to the bottom.
2. **The value is the root of the final host.** In batch 70, curl saw `/` answer 301 to `/en/` before the 406. The final host is www.arista.com, and the value is its https root with a trailing slash, as for the other company sites.
3. **The Wikidata join holds.**
   - Batch 70's saved `wikidata-result.json` hashes to `0c04b2dd…`, the same as my re-run there.
   - Q2861324 ("Arista Networks") is the only item with CIK 0001596532, also counting unpadded and deprecated statements.
   - Its sole P856 is https://www.arista.com/, at normal rank.
   - Batch 72 already put Q2861324 on this record.
4. **The field is empty at HEAD `6a6b58c`, which is the base.** `website_url` is null with empty evidence and null review status. `value_status.website_url` is `not_researched`. The working tree matches HEAD for this record.
5. **The URL and ID are unregistered.** No `sources.json` entry is on arista.com, and `org-site-sec-1596532` is unused. The new entry's reuse line, "footer, title or structured data", fits this footer quote.

The locator is accurate, and `checked_locator` equals it. Apply the line with `new-sources.json` as it is.
