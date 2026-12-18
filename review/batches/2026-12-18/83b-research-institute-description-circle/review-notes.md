# Review notes: batch 83b, research institute `description` (CIRCLE)

Reviewed 2026-12-18 by the same independent reviewer as batch 83; I did not write the proposal. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Accepted:** `A nonpartisan research organization that studies civic engagement among young people in the United States.`

This is exactly the replacement from the batch 83 review (`../83-research-institute-description-own-site/review-notes.md`), with the same source and locator.

## Checks

1. **Page.** I fetched `https://circle.tufts.edu/` with curl at 10:27:17 UTC (HTTP 200, no redirect). I used a generic Chrome User-Agent with no contact details, and saved the page in the new folder `<scratch>/reviewer-83b/dl/`.
   - `name="description"`, `og:description` and `twitter:description` are identical, and unchanged since batch 83.
   - All three call CIRCLE a non-partisan, independent research organization focused on youth civic engagement in the United States.
   - The page has no challenge or CAPTCHA markers.
2. **Value.**
   - It is faithful and adds no claim.
   - It drops only "independent", which could be read as contradicting the record's host link (`tufts-university`).
   - The longest copied run is 4 words ("in the United States").
3. **Field state.** At HEAD `34be71d`, the proposal's base, `description.value` is null with empty evidence, and `value_status.description` is `not_researched`. The record file is unchanged since that commit and has no uncommitted edits.
4. **Source.** The URL matches one registered source, `org-id-check-tufts-circle`. Its current reuse line covers name, website and location only, so widen it at apply time, as planned, to:

   "Official organization or campus name, website, main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text."
5. **Shape.** `scripts/check_proposals.py` passes. The value, with this source and locator, validates against `dataset/record.schema.json` in an in-memory simulation. Nothing was written.

## For the applier

- Apply with `--mode set` and widen the reuse line above in the same commit. No new sources or locator override are needed.
