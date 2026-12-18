# mit-6-1903 prerequisites review notes (batch 76b), 2026-12-18

## Summary

I accepted the one line. It sets `facts.prerequisites` on mit-6-1903 to `["mit-6-100a"]`, from the catalog's "Prereq: 6.100A". Apply it after batch 76, because the apply script rejects a reference to a record that does not exist yet.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note.

## Checks

- **Catalog.** I fetched https://catalog.mit.edu/subjects/6/ at 09:47:25 UTC: HTTP 200, sha256 `c50bee9db780b663…`.
  - The entry "6.1903 Introduction to Low-level Programming in C and Assembly" reads "Prereq: 6.100A": one subject, with no and/or logic.
  - Its description also says it is for students coming from a Python background (6.100A).
- **Form.** The value matches mit-6-1020's `["mit-6-1010"]`, taken from "Prereq: 6.1010".
- **State.** `facts.prerequisites` is `[]` with no evidence and `not_researched` at HEAD `5a18526`, which is the base.
- **Locator.** It quotes the page exactly.

## The lines not proposed

Leaving all four out is right.

- **6.1010:** "6.1000 or (6.100A and (6.100B or 16.C20[J]))".
- **6.1210:** "6.100A and (6.1200[J] or (6.120A and (6.3700, 6.3800, 18.05, or 18.600)))".
- **6.1910:** "(Physics II (GIR), 6.100A, and (6.1903 or 6.1904)) or permission of instructor".
- **6.1200:** "Calculus I (GIR)". This one is not and/or logic: it is a single General Institute Requirement. It still cannot go in a flat list of course IDs, because it names no subject record.
