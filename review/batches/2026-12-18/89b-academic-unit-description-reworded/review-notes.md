# Review notes: batch 89b, academic-unit `description` (reworded)

Independent reviewer, 2026-12-18.

## Result

All 5 lines are accepted. Each value is the exact replacement I gave in batch 89, and each keeps batch 89's URL and locator.

## Checks

- **HEAD and base.** HEAD is `f2d9eba`, which is also the proposals' base. The branch is `overnight/2026-12-18-dataset-batches`.
- **`scripts/check_proposals.py`.** It reports "5 candidate lines pass format checks".
- **Field state.** At HEAD all five records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **Schema.** Each record, with the value and evidence written in, validates against `dataset/record.schema.json` in memory.
- **New sources.**
  - The three entries (`org-home-bc-engineering`, `org-home-tufts-immunology`, `org-home-tufts-vet-idgh`) are identical to the batch 89 entries.
  - Neither their IDs nor their URLs are registered yet.
  - Their reuse line, "Name, link and a short paraphrased self-description (page meta description) only; no other page text.", is right.
- **Reused sources.** `org-page-brandeis-psychology-home` and `org-page-harvard-hsph-hpm-home` still have the narrow city-and-state reuse line. Widen both at apply with the batch 89 text: "Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details."
- **Refetch.** I fetched the five pages again with curl at 10:59:34–35 UTC, using a generic User-Agent and a new, empty scratch folder.
  - All five returned HTTP 200 with no redirect.
  - None was a challenge page.
  - Each `name="description"` tag is identical to the batch 89 fetch.

## Lines

| Record | Still fits the tag | Longest shared run |
|---|---|---|
| bc-engineering | Names the Human-Centered Engineering program as the department's offering. Keeps the program's grounding in the liberal arts, its engineering fundamentals, project-based learning and service experiences. | the program's name only |
| brandeis-psychology | Keeps the focus on basic scientific research, and that majors cover both basic and applied areas. Small classes are no longer mixed into that. | "on basic scientific research" (4) |
| harvard-hsph-hpm | Keeps the aim of safer, more efficient and more equitable health care systems, now worded as nouns. | the school's name; otherwise "health care systems" (3) |
| tufts-immunology | Keeps basic and translational research relevant to human disease, and the aims: a center for research on inflammation, and new therapies to treat and prevent immune-mediated diseases. | "relevant to human disease" (4) |
| tufts-vet-idgh | Keeps the multidisciplinary approach to the health of animals, people and the ecosystem, and the four areas of expertise. Leaves out the 2013 founding year, which is queued as a `founded_on` lead. | "a multidisciplinary approach to", "of animals, people and" (4 each) |

`checked_locator` is the proposal's locator in every line.
