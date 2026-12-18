# Review notes: batch 85b, government agency `description` (Massachusetts PE and land surveyor board)

Reviewed 2026-12-18 by the same independent reviewer as batch 85; I did not write the proposal. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `A Massachusetts state licensing board that sets and enforces standards for professional engineers and land surveyors.`

The locator is `page introduction and meta description (the board's own summary of its role)`. Both the value and the locator are exactly the replacement from the batch 85 review (`../85-government-agency-description-ma-pe-board/review-notes.md`).

## Checks

1. **Page.** This line rests on my own read of the page at about 10:14 UTC, in my own built-in-browser tab, read only. curl gets a plain mass.gov 403 "Not allowed" page with no challenge markers; the browser showed no challenge. The details are in the batch 85 notes.
   - The intro, the meta description and the og:description all say the board establishes and enforces the standards for engineers and land surveyors.
   - The intro also lists the disciplines the board licenses, and says the board acts on license applications.
2. **Value.**
   - It is faithful and adds no claim.
   - The clause about the Division of Occupational Licensure, which rested only on the breadcrumb, is gone.
   - The longest run of words shared with the page text is 4 ("engineers and land surveyors").
3. **Field state.** At HEAD `aee2e88`, `description.value` is null with empty evidence and `value_status.description` is `not_researched`. The record file has no uncommitted edits.
4. **Source and reuse.** The URL matches one registered source, `ma-pe-board`. Its reuse line, "Paraphrased factual summary only; no original page text or media.", covers this.
5. **Shape.** `scripts/check_proposals.py` passes. The value, with this source and locator, validates against `dataset/record.schema.json` in an in-memory simulation. Nothing was written.

## For the applier

- Apply with `--mode set`. No new sources or locator override are needed.
