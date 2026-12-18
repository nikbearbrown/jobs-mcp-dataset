# Review notes: batch 87p, lab `description` (reworded)

Independent reviewer, 2026-12-18. HEAD `0020214`, which is also the base. I did not write this line or the 87l original.

## Result

**dana-farber-cancer-institute-kathleen-burns-lab is accepted.** Its `checked_locator` is the proposal's locator.

## Checks

- **Fetch.** I refetched https://labs.dana-farber.org/burnslab with curl at 11:53:57 UTC, using a generic User-Agent, into a new, empty scratch folder.
  - It returned HTTP 200 after 2 redirects, ending at `/burnslab/` on the same host.
  - There was no challenge page.
- **Paragraph.** The opening paragraph of body text begins "Much of our", under the h1 naming the lab. It says the lab studies how repetitive sequences from transposable elements are controlled, and how their expression "can damage DNA" and affect cancer cell biology.
- **Value.** It is the 87l reviewer's replacement, word for word.
  - "May harm DNA and influence cancer cell biology" keeps the possible effect possible, because "may" governs both verbs.
  - The diagnosis and treatment clause is not used, and nothing is added.
- **Copied runs.** I checked against the whole page text. The longest shared run is "cancer cell biology" (3 words).
- **Other rules.** The value has no people's names, years, host or promotion.
- **Field state.** At HEAD the field is null, with empty evidence and `not_researched`. With the value inserted, the record validates against the schema in memory, and `check_proposals.py` passes.
- **Reuse line.** The proposed text for `lab-loc-dana-farber-cancer-institute-kathleen-burns-lab` is right. It keeps the lab location city and state and every exclusion of the current line: no street address, room, phone or other page text. It adds only a short paraphrased self-description from the homepage opening paragraph of body text.
