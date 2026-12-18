# Review notes: batch 83e, research institute `description`, reworded

Independent review, 2026-12-18, at HEAD `1661c08`.

## Summary

All 8 lines are accepted, with no locator overrides. Model agreement is not validation: every line was checked against my own fresh fetch of the page.

## Checks

1. **Values.** Each `proposed_value` is character for character the exact replacement in my 83d verdicts.
2. **Unchanged from 83d:**
   - Record paths, source URLs, locators, `release_or_version` and `accessed_on` are the same as in the 83d lines.
   - The new-sources entries differ from 83d only in `reuse` and, for mit-cs3, `title`.
3. **Pages still fit.**
   - **Fetch.** I fetched all 8 pages again with curl at 11:06:37 to 11:06:43 UTC. Each request used a generic browser User-Agent; there was no browser use and no sec.gov. All 8 returned HTTP 200 with no redirect and no challenge page.
   - **Support.** The cited paragraph is still on each page and supports every clause of the value.
   - **Copied runs.** The longest run is 4 words or fewer, except two that are proper names:
     - digital-thriving: "Harvard Graduate School of Education".
     - ragon: the institute's own full name.
4. **Field state at 1661c08.** All 8 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
5. **Sources.**
   - None of the 8 source IDs or URLs is registered at HEAD. No `reused-sources.json` is needed.
   - `scripts/check_proposals.py` reports "8 candidate lines pass format checks".
6. **Reuse lines.** All 8 are right:
   - digital-thriving: "About page opening two paragraphs". Both are used: the center type, then the mission, now kept as an aim.
   - lincoln-institute: "About page "Who We Are" and "Mission" paragraphs".
   - mit-cs3: "Our Purpose page opening paragraph", and the title "…: Our Purpose page".
   - bmrb, mass-taxpayers, kostas, ceepr and ragon: the generic "About page opening paragraph". Each value draws only on that paragraph (the Overview, About MTF, opening, History and About paragraphs respectively).

## Not changed

- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-83d/e`.
