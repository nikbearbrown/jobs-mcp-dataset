# Review notes: batch 87h, lab `description`, reworded (pass 2)

Independent review, 2026-12-18, at HEAD `d6a4f34`.

## Summary

All 3 lines are accepted: Aguirre, Napadow and Manguso. No overrides are needed. Model agreement is not validation: each line was checked against my own fresh fetch of its page.

## Checks

1. **Values.** Each `proposed_value` is character for character the exact replacement in my 87e verdicts.
2. **Unchanged from 87e.** Record paths, source URLs, locators, `release_or_version` and `accessed_on` match the 87e lines. The three new-sources entries are identical to their 87e versions.
3. **Pages still fit.**
   - **Fetch.** I fetched the 3 pages again with curl at 11:19 UTC, with a generic browser User-Agent; there was no browser use and no sec.gov. All three returned HTTP 200 with no redirect and no challenge page.
   - **Support.** Each cited paragraph is still on its page and supports the whole value:
     - Napadow: the value now says only that the lab studies these treatments, not that they work.
     - Manguso: the value names no host, which matches the record's unset `host_organization_id`.
   - **Copied runs.** The only run over 4 words is the Hale Center's proper name, in Aguirre. Napadow's and Manguso's longest runs are 3 words.
4. **Field state at d6a4f34.** All 3 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
5. **Sources.**
   - None of the 3 source IDs or URLs is registered at HEAD.
   - The reuse lines ("Research page opening paragraph") are right.
   - `scripts/check_proposals.py` reports "3 candidate lines pass format checks".

## Not changed

- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-87e/h`.
