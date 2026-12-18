# Review notes: batch 87k, lab `description` (reworded, pass 3)

Independent reviewer, 2026-12-18.

## Result

The line for `mit-media-lab-viral-communications` is accepted. Its value is the exact replacement I gave in 87j, with the same URL and locator.

## Checks

- **Commit and branch.** HEAD is `56035a2`, the same as the proposal's base, on `overnight/2026-12-18-dataset-batches`.
- **Format check.** `scripts/check_proposals.py` reports "1 candidate lines pass format checks".
- **Field state at HEAD.** `description.value` is null, its evidence is empty, and `value_status.description` is `not_researched`.
- **Schema.** With the value and evidence written in, the record validates against `dataset/record.schema.json` in memory.
- **Source.** `new-sources.json` holds only `org-page-mit-media-lab-viral-communications-home`. It is identical to the 87j entry, and neither its ID nor its URL is registered yet. Its reuse line, "Name, link and a short paraphrased self-description (homepage first text paragraph) only; no other page text.", is right.
- **Refetch.** I fetched https://www.media.mit.edu/groups/viral-communications/overview/ again with curl at 11:32:07 UTC, with a generic User-Agent, into a new, empty scratch folder. It returned HTTP 200 with no redirect, and there was no challenge page.
  - The heading is still "People and intelligent machines in a creative loop".
  - The first text paragraph under it, after the image credit lines, is identical to the 87j fetch.

## Fit

- **Content.** The value keeps:
  - the lab's AI interfaces and systems for learning, exploration and speculation;
  - their purpose, now stated as intent ("meant to help", from the page's "intended to … help people create new perspectives and ideas");
  - the emerging focus on giving people control over algorithms and platforms.
- **Left out.** The page's own name for the systems is not used.
- **Copying.** The longest shared run is "giving people control over" (4 words).
- **Other rules.** The value has no people's names, years or promotion.

The `checked_locator` is the proposal's locator.
