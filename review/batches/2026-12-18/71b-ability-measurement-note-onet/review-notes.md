# Review notes: ability measurement_note from O*NET 31.0, regenerated (2026-12-18)

## Summary

All 52 lines are **accepted**.

Each `proposed_value` matches, character for character, the template I proposed in batch 71, filled with values I computed from my own copy of the pinned O*NET 31.0 archive. Every locator value matches the files. Every field is still null and `not_researched` at HEAD `2f5c897`.

The three wording problems from batch 71 are fixed:

- "trained" is gone;
- the Not Relevant count is stated in the 31 notes where it is above zero;
- no file name appears in any value.

Please apply with `--as-of none`, so that `as_of` stays null.

## Method

- **Archive:** the same curl download as batch 71, `<scratch>/reviewer-44/b71/dl/db_31_0_text.zip`. I re-hashed it: sha256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`, which equals `archive_sha256` in `dataset/evidence/onet-31.0/index.json`.
- **Script:** `<scratch>/reviewer-44/scripts/check71b.py`, run with `python3 -I`. It is my batch 71 script with only the template and locator pattern updated; the data computations are unchanged. Per-record output is in `…/b71/check71b.json`.
- **Rebuild and compare:** for each line, the script rebuilds the expected sentence from the files and compares it with `proposed_value` by exact string equality.
- **Separate cross-check:** the "For k of the 910 occupations" sentence appears in exactly the 31 notes whose k is above zero, with the right k, and in none of the 21 where k is 0. No value contains "trained" or ".txt".

I wrote only `verdicts.jsonl` and this file.

## Checks, all 52 lines

| Check | Result |
|---|---|
| Descriptor code = Element ID; name matches Abilities.txt and Content Model Reference.txt | all 52 |
| All 52 ability elements in Abilities.txt are covered | yes, none missing |
| Distinct O*NET-SOC codes with IM rows = with LV rows = 910 (as in value and locator) | all 52 |
| Every row for the element has N 8 and Domain Source "Analyst" | all 52 (94,640 rows) |
| Scales Reference: IM 1 to 5, LV 0 to 7 | yes |
| Locator's `LV rows with Not Relevant "Y": k` = my count | all 52 (31 above zero, 21 zero; maximum 763, Dynamic Flexibility) |
| Not Relevant sentence present exactly when k > 0, with the right k | all 52 |
| Locator anchor points = Level Scale Anchors LV values; value names the same three | all 52 |
| `proposed_value` = template, exact | all 52 |
| `facts.measurement_note` null, no evidence, `value_status` `not_researched` | all 52 at HEAD `2f5c897` |

HEAD `2f5c897` is the `base_commit` of every line. Comparing it with `47d342d`, where I checked batch 71, the only commit in between ("Add legal names for four healthcare organizations and Draper") changes no file under `dataset/records/abilities/`. `scripts/check_proposals.py` passes all 52 lines (it checks format only).

The per-ability counts and anchors are unchanged from the appendix in `../71-ability-measurement-note-onet/review-notes.md`.

## Notes for the applier

- **as_of:** use `--as-of none`. The value names "O*NET 31.0", which is what dates the note. This matches `evidence_examples` and `task_contexts` on the same records.
- **Hash in the registry:** the `onet-31` entry in `dataset/sources.json` still has no hash field. The pin lives in `dataset/evidence/onet-31.0/index.json`, so this is optional.
- **Convention line:** the `measurement_note` convention line from the batch 71 notes would fit these values as written.
