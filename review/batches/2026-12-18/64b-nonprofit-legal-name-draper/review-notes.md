# Review notes: batch 64b, nonprofit `legal_name` (Draper)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. I did not open the proposer's scratch folder. I fetched every page and the IRS file again myself, wrote my own checking code in my own folder, and ran it with `python3 -I`. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state. The same review covered batch 64; its notes (`../64-healthcare-nonprofit-legal-name/review-notes.md`) hold the full fetch table and the suggested legal-name convention.

## Result

| Verdict | Count |
|---|---|
| accepted | 1 |

`The Charles Stark Draper Laboratory, Inc.` is right. Draper states this name for itself on its own site and defines it as “Draper”, which is the record's display name. There is no EIN chain, because Draper publishes no EIN. The value therefore rests on Draper's own statements, and the IRS row found by name is context only.

## How I fetched

- **Tools.** I used `curl` with a generic desktop Chrome User-Agent and no contact details, following redirects.
- **Where things went.** Files are in `<scratch>/reviewer-64/dl/`.
- **Text checks.** I parsed HTML to text with my own stdlib parser and checked the quoted locator as an exact substring, including the curly quotes.
- **IRS file.** I read only the `EIN` and `NAME` columns.

All times are UTC on 2026-12-18.

| Source | Status | Time | Notes |
|---|---|---|---|
| https://www.draper.com/privacy-policy | 200 | 09:17:39 | sha256 `e38c0b1ef79cc2124df2138ba8ae602da7b1f05f74437f7bcc07fbc14638db01`, which matches the proposer's prefix. Heading "The Charles Stark Draper Laboratory, Inc.", "Last updated: August 27, 2024", and the quoted sentence. |
| https://www.draper.com/ | 200 | 09:17:40 | Footer "©2026" only. Describes itself as "A Nonprofit Engineering Innovation Company". |
| https://www.draper.com/about | 200 | 09:19:31 | Running text: "Since the beginning, The Charles Stark Draper Laboratory Inc. has been…" (no comma). |
| https://www.draper.com/about/history | 200 | 09:19:38 | Timeline, 1973: "We officially became an independent, not-for-profit corporation. The corporation was introduced as The Charles Stark Draper Laboratory, Inc." |
| https://www.draper.com/careers | 200 | 09:19:39 | "…the Charles Stark Draper Laboratory, Inc. Welfare Benefit Plan…" |
| https://www.draper.com/disclaimer ; /accessibility-statement ; /sitemap.xml | 200 | 09:19:32–09:19:39 | No EIN, and no other corporate name. The sitemap (446 URLs) has no giving, tax, legal-entity or supplier page. |
| https://www.irs.gov/pub/irs-soi/eo_ma.csv | 200 | 09:17:18 | **Last-Modified: Mon, 07 Dec 2026 05:12:24 GMT.** sha256 `0770e34095a966258ed27c1b29baf863c203e64d3182802a1e4f73112e43d135`. |

## Checks

1. **Page and host.** The quote is on `draper.com/privacy-policy`. The record's `website_url` is `https://www.draper.com`, so this is Draper's own site.
2. **Exact value.** The privacy policy's heading and first sentence both give "The Charles Stark Draper Laboratory, Inc.", and the history page's 1973 entry repeats it exactly.
   - The about page's "The Charles Stark Draper Laboratory Inc." (no comma) and the careers page's plan name without "The" are running-text or compound uses.
   - The value follows the two formal statements: "The", then the comma, then "Inc.".
3. **EIN.** No Draper page I read states an EIN, so the EIN chain does not apply.
   - An IRS name search finds one Draper Laboratory row: EIN 042505372, NAME `CHARLES STARK DRAPER LABORATORY INC`. It agrees with the value apart from IRS styling (no "The", no comma), and no other MA-file row competes.
   - Because it is matched by name and not by an EIN Draper states, it should not be attached as evidence.
4. **Identity.** I looked at this one closely, as asked. The privacy policy defines the corporation as “Draper”, the record's display name. Draper has no parent: the history page records the 1973 split from MIT into an independent not-for-profit corporation. I saw no subsidiary or affiliate corporate name on the pages I read. The record is in the `nonprofit` family, which fits the self-description and the IRS exempt-organization row.
5. **Target state.** At HEAD `legal_name.value` is null with empty evidence, and `value_status.legal_name` is `not_researched`. HEAD moved 8ec7e4e → 9e844ff → 5da8f13 during the review (CPDD commits only). The record is unchanged since the proposal's `base_commit` 5c1927f, with no uncommitted edits.
6. **Source registry.**
   - The cited URL `https://www.draper.com/privacy-policy` appears exactly once: in `new-sources.json` as `org-page-draper-privacy-policy`. It is not in `dataset/sources.json`, which had 617 entries at 5da8f13, and the id is free.
   - Every new-sources entry is cited.
   - Unrelated to this batch: `sources.json` already registers `https://www.draper.com/about` twice, as `draper-official-about` and `org-id-check-draper`.
7. **Shape.** `scripts/check_proposals.py` passes ("1 candidate lines pass format checks"). I simulated the applier's `set` mode in memory, and the resulting record validates against `dataset/record.schema.json`. Nothing was written.

## For the applier

- By default `as_of` would be 2024-08-27, the privacy policy's last-updated date. The same name is on the live history and careers pages read 2026-12-18, so either date is accurate.
- Keep the IRS name-match in the receipt only, not as an evidence item.
- The history page (`https://www.draper.com/about/history`) would be a good second evidence item if the applier wants one. It would have to be registered as a new source, because no proposal cites it.

## Convention

See "Suggested convention for organization legal names" in `../64-healthcare-nonprofit-legal-name/review-notes.md`. In short, for organizations that publish no EIN: accept an unambiguous own-site legal-name statement when the defined term matches the record and no parent or sibling competes, and mention a name-matched IRS row in the receipt only.
