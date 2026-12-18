# Review notes: batch 44b, occupation aliases (subset re-proposal)

**Result: all 5 lines accepted.** Each line is exactly the alias that my batch 44 review marked "Fine to apply" in a non-accepted mixed line:

| # | record_id | Alias | Locator | Left out (held in batch 44) |
|---|---|---|---|---|
| 1 | anthropologists-and-archeologists | Anthropologist | Job Titles.txt: 19-3091.00 \| Anthropologist | Archeologist (duplicates role `archaeologist`) |
| 2 | dietitians-and-nutritionists | Nutritionist | Job Titles.txt: 29-1031.00 \| Nutritionist | Dietitian (duplicates role `dietitian`) |
| 3 | low-vision-therapists-orientation-and-mobility-specialists-and-vision-rehabilitation-therapists | Low Vision Therapist | Job Titles.txt: 29-1122.01 \| Low Vision Therapist | Mobility Specialist (misleading) |
| 4 | hairdressers-hairstylists-and-cosmetologists | Hairdresser | Job Titles.txt: 39-5012.00 \| Hairdresser | Hairstylist ("Hair Stylist" under 39-5011.00) |
| 5 | plumbers-pipefitters-and-steamfitters | Plumber | Job Titles.txt: 47-2152.00 \| Plumber | Pipefitter ("Pipe Fitter" under 47-2151.00) |

Reviewed 2026-12-18 by the batch 44 reviewer, who did not write the proposals. I wrote only `verdicts.jsonl` and this note. No record, source, receipt, script, git state or branch was changed.

## Checks

1. **Subset.** For each line, my script compared `proposed_value` with the fine aliases from the batch 44 line (batch 44 `proposals.jsonl` minus that line's `misleading_aliases`). They are identical. `record_path`, `record_family`, `field_path`, `kind`, `current_status`, `current_value` and every source field except `locator` also match batch 44. The locator is now a single title.
2. **Locator row.** I re-checked my archive copy (sha256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`). Each `<code> | <title>` row is in Job Titles.txt, and each code equals the record's `facts.classification.value.code`.
3. **Target still empty.** At HEAD 55fe52a all five records have `aliases: []` and `value_status.aliases` = `not_researched`. No commit since the batch 44 base (442c356) touched these five `record.json` files, including the batch 44 apply commit 55fe52a.
4. **No same-name role.** I compared each name, using plural, spacing, parenthetical and spelling-variant keys, with these sources:
   - every role under the same occupation
   - every role and occupation record and applied alias in the dataset
   - every role proposal in the other batch folders

   There is no match.
   - The roles under lines 2 and 3 changed only through 7bea346, which added Dietitian, Clinical Dietitian, COMS and VRT. None of these has the proposed name.
   - The only same-name role proposal is batch 30's `nutritionist`. Its applier held it as "an occupation alias candidate rather than a role" (`30-role-identity-soc-29-31/applier-holds.json`), and it is not on disk. If that hold is ever reversed, the role would duplicate this alias.

The O\*NET tables are unchanged, so the batch 44 other-code and meaning checks still hold:
- No form of these titles is under another code in Job Titles.txt or Sample of Reported Titles.txt.
- Anthropologist, Nutritionist, Low Vision Therapist and Plumber are role-shaped but accurate lookups. Hairdresser is a synonym for the whole occupation.
- `alternate_title` is the right kind. Rights: CC BY 4.0, title text only.

HEAD moved to e702db3 (ability task contexts) while I wrote this note. That commit touches none of the five occupations or their `roles/` folders.

For the applier: as in 55fe52a, each item needs `evidence: [{source_id: "onet-31", locator: <the line's locator>}]` and a `review_status`, and `value_status.aliases` must be set to `populated`.

My check script is `<scratch>/reviewer-44/scripts/check44b.py`, run with `python3 -I`; its output is in `<scratch>/reviewer-44/b/check44b.json`.
