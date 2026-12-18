# University descriptions from the 2025 Carnegie designation review notes (batch 80b), 2026-12-18

## Summary

I accepted all 6 lines.

- **Values.** Each value is exactly the wording suggested in batch 80.
- **Codes and labels.** Each locator's SECTOR, HLOFFER and CARNEGIERSCH codes and labels match my own download of HD2024.
- **Field state.** Each `description` is still empty.
- **Before applying.** The `ipeds-hd2024` reuse line needs the planned widening (HLOFFER and CARNEGIERSCH).

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state.

| Lines | Accepted | Rejected | Conflict | Needs evidence | Duplicate |
|---|---|---|---|---|---|
| 6 | 6 | 0 | 0 | 0 | 0 |

## Source files

- These are my batch 80 downloads, taken at 09:55 UTC:
  - HD2024.zip, sha256 `d98425c123d7c0e8…8345`;
  - HD2024_Dict.zip, sha256 `a68c38003a9e56b1…487d`.

  I re-hashed both before this check. Both match `release_or_version`.
- I read `HD2024.csv` and the dictionary workbook with `python3 -I`, using the standard library only.

## Per line

| Record | UNITID (own `ipeds` ID) | SECTOR | HLOFFER | CARNEGIERSCH | Value |
|---|---|---|---|---|---|
| boston-college | 164924 | 2 Private not-for-profit, 4-year or above | 9 Doctor's degree | 1 Research 1: Very High Spending and Doctorate Production | private template |
| boston-university | 164988 | 2 | 9 | 1 | private template |
| brandeis-university | 165015 | 2 | 9 | 1 | private template |
| harvard-university | 166027 | 2 | 9 | 1 | private template |
| tufts-university | 168148 | 2 | 9 | 1 | private template |
| umass-boston | 166638 | 1 Public, 4-year or above | 9 | 1 | public template |

- **Labels.** The labels come from the Frequencies sheet. CARNEGIERSCH's Varlist title reads "Carnegie Classification 2025:  Research Activity Designation", with two spaces after the colon in the dictionary. The single space in the ambiguity note and in the planned reuse wording is fine.
- **Locators.** Each INSTNM matches the name in its locator.
- **Values and form.** Each value equals the suggested text exactly, and each locator follows the suggested template.
- **Field state.** All six `description` fields are null with no evidence and `not_researched` at HEAD `05df058`, which is the base. None of the six records changed since `2ac5e75`, and the working tree is clean for them.

## Reuse line

The planned widening is enough: "HLOFFER, and CARNEGIERSCH (Carnegie Classification 2025: Research Activity Designation), codes with their published dictionary value labels".

Apply the widening in the same commit as these lines, so the receipt's reuse text covers the fields used.
