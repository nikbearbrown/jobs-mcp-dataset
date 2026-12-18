# Review notes: batch 63b, occupation alias "Floor Finisher"

**Result: 1 line, accepted.** I reviewed it independently on 2026-12-18. The only files I wrote are `verdicts.jsonl` and this note.

| Check | Result |
|---|---|
| Same as the alias marked fine in batch 63, line 16 | Yes. The line adds only "Floor Finisher" (`alternate_title`) to floor-sanders-and-finishers; "Hardwood Floor Sander" is left out. |
| Row exists | Yes. `47-2043.00 \| Floor Finisher` is in Sample of Reported Titles.txt with My Next Move = Y, and also in Job Titles.txt under the same code. No variant is under another O\*NET-SOC code. The record's code is 47-2043.00. |
| current_value matches HEAD | Yes. At HEAD ae9e83d, which equals `base_commit`, the aliases are [Floor Sander (`alternate_title`)] and `value_status.aliases` is `populated`. |
| Name is new | Yes. No occupation display name, occupation alias or role under `roles/` has the name, under my normalised keys. |

- **Source.** The O\*NET 31.0 archive, sha256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. My copy is at `<scratch>/reviewer-3435/archive/`. The data is CC BY 4.0, and only the title text is reused.
- **Applier.** Append the item to the existing alias, giving it the same `evidence` and `review_status` fields as the existing item.
