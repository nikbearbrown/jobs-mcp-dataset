# Role alias from O*NET 31.0 Job Titles: review notes (batch 88), 2026-12-18

## Summary

I accepted the 1 line. ux-engineer gets the alias "User Experience Engineer", kind alternate_title.

- **The row.** It is in my own hash-verified copy of the O*NET 31.0 text archive, under the role's own occupation code.
- **The field.** The field is empty and not_researched.
- **The kind.** alternate_title is the right kind.
- **Uniqueness.** The proposer's claim holds.
- **Applying.** No override is needed.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I changed no records, sources, receipts, scripts or git state. I did not open the proposer's scratch copy, `scratchpad/onet31/`.

| Lines | Accepted | Rejected | Conflict | Needs more evidence | Duplicate |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 |

## Checks

- **Archive.**
  - I downloaded https://www.onetcenter.org/dl_files/database/db_31_0_text.zip at 10:47:37 UTC (HTTP 200, 13,183,034 bytes, Last-Modified 30 Aug 2026).
  - I saved it into a new empty folder, `<scratch>/reviewer-88/`.
  - Its sha256 is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`, which matches the proposal and the registered `onet-31` source.
  - I extracted only `Job Titles.txt` and `Occupation Data.txt`, and read them with `python3 -I`.
- **Row.**
  - The header is `O*NET-SOC Code | Job Title | Short Title | Source(s)`.
  - Line 5151 reads exactly `15-1255.00 | UX Engineer (User Experience Engineer) | UX Engineer | 02`.
  - The other UX rows under 15-1255.00 follow the same pattern: Architect, Designer, Developer and Researcher.
- **Occupation link.**
  - The role's only relation is `role_of` → `web-and-digital-interface-designers`.
  - That occupation's `onet_soc` ID is 15-1255.00, sourced from Occupation Data.txt.
- **Field state.**
  - At HEAD 0175718, `aliases` is `[]` and `value_status.aliases` is `not_researched`.
  - The record is unchanged since the proposals' base, 265d664.
  - The working tree has uncommitted 86c edits to six company records and to sources.json, but no role record. The `onet-31` entry is the same at HEAD.
- **Value.**
  - "User Experience Engineer" is O*NET's own expansion of the role's display_name "UX Engineer".
  - It is not the display_name, and no dataset record carries it yet.
- **Format.** `scripts/check_proposals.py` passes.

## Kind: alternate_title

- **Why alternate_title.** It is the same job title written in full, as postings use it. It is not a spelling or punctuation variant, which is what `search_variant` covers (as with MIT's "M.I.T."). All 212 occupation aliases taken from this same file use `alternate_title`.
- **One difference from those aliases.** The occupation aliases keep the whole O*NET string, for example "Cardiovascular Technologist (CVT)". This alias takes only the parenthetical part, because the short form is already the role's display_name. That is sensible. The locator quotes the full row, so the alias stays traceable.

## Uniqueness

- **Method.** I scanned all 1,162 role records against Job Titles.txt, under each role's own `onet_soc` code.
- **Result.** 1,161 role titles match a row exactly. ux-engineer alone matches only through a parenthetical row. Every role has at least one matching row.
- **Conclusion.** The proposer's claim holds, so no other role is due a parenthetical alias.

## Applying

- **Mode.** Use `--mode set`. The source is the registered `onet-31` entry, and there is no new source.
- **Reuse.** The `onet-31` reuse line (CC BY 4.0; reformatted and joined) already covers title text.
