# Review notes: batch 86c, company `description` (reworded)

Independent reviewer, 2026-12-18.

## Result

All 6 lines are accepted. Each value is the exact replacement I gave in batch 86, with the same source and locator.

## Checks

- **HEAD and base.** HEAD is `0175718`, which is also the proposals' base. The branch is `overnight/2026-12-18-dataset-batches`.
- **`scripts/check_proposals.py`.** It reports: "6 candidate lines pass format checks".
- **Field state.** At HEAD all six records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **Sources.** Each record's `startup-site-<id>` source has the proposal URL, which is also the record's `website_url`. The six reuse lines are still unwidened, as expected.
- **Reuse widening at apply.** Use "Company operating name, public homepage URL, and a short paraphrased self-description (page meta description) only; no other source prose." For `startup-site-sublime-systems`, use "(page og:description tag)" instead.
- **Schema.** Each record validates against `dataset/record.schema.json` in memory, with the value and a `startup-site-<id>` evidence entry written in.
- **Refetch.**
  - I fetched the six pages again with curl between 10:47:26 and 10:47:28 UTC, using a generic User-Agent and a new, empty scratch folder.
  - All six returned HTTP 200 with no redirect.
  - None was a challenge page: no SiteGround CAPTCHA, no "Just a moment". The only CAPTCHAs are reCAPTCHA in forms on able-innovations and sublime-systems.
  - Every tag's text is identical to the batch 86 fetch.

## Lines

| Record | Locator | What the value keeps or drops | Longest shared run |
|---|---|---|---|
| emvolon | name="description" | Keeps stranded methane from waste gas turned into methanol by modular units. Drops "green". | "from waste gas" (3) |
| modalai | name="description" | Keeps Blue UAS aircraft and autopilots, on-board AI, and the open SDK spelled out. Drops "US company". | "on-board AI and" (4) |
| skyline-therapeutics | name="description" | Keeps the aim as an aim: "focused on" stands in for "dedicated to". | "gene therapy company" (3) |
| sublime-systems | og:description | Keeps a replacement for portland cement made by its own manufacturing process, using complete sentences only. Drops the carbon claim. | 2 words |
| ras-labs | name="description" | Keeps tactile fingertip sensors for robotic grippers. Drops the "human-like touch" comparison. | "fingertip sensors for" (3) |
| able-innovations | name="description" | Keeps the ALTA Platform as a robotic system for lateral patient transfer and transport. Drops the claimed effect. | the name plus "a robotic system" (3) |

Each value is faithful to its tag and adds nothing. `checked_locator` is the proposal's locator in every line.
