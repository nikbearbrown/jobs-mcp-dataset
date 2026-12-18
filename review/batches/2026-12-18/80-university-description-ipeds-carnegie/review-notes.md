# University descriptions from IPEDS and Carnegie review notes (batch 80), 2026-12-18

## Summary

No line is accepted as worded. Five are rejected for wording, and UMass Boston is a conflict.

- **The codes and labels are all correct.** For each record's own UNITID, the SECTOR, HLOFFER and C21BASIC codes match the locators, and so do the Frequencies-sheet labels. Both zip hashes match.
- **The descriptions use an outdated classification.** HD2024 also carries the newer **2025** Carnegie research activity designation (`CARNEGIERSCH`).
- **UMass Boston is the decisive case.** In the 2021 basic classification it is "Higher Research Activity" (R2-level); in the 2025 designation in the same file it is "Research 1".
- **The other five** are R1 in both years, so their sentences are true. They should still be rebuilt on the 2025 field so all six share one current template.

With the 2025 field, I would accept all six. Suggested values are under "Suggested values" below.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state.

| Lines | Accepted | Rejected (wording) | Conflict | Needs evidence | Duplicate |
|---|---|---|---|---|---|
| 6 | 0 | 5 | 1 | 0 | 0 |

## Downloads

| File | Time (UTC) | Status | sha256 |
|---|---|---|---|
| https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip | 09:55:49 | 200, 1,088,372 bytes | `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345` |
| https://nces.ed.gov/ipeds/datacenter/data/HD2024_Dict.zip | 09:55:54 | 200, 140,379 bytes | `a68c38003a9e56b1b5f444377540d5120d86cecc35855f84f1393480b862487d` |

- Both hashes match the proposals' `release_or_version`.
- The zips hold `HD2024.csv` and `HD2024_dict.xlsx`. I extracted them into an empty folder and checked member names for path tricks.
- openpyxl is not installed, so I read the workbook with the Python standard library (zipfile and XML), under `python3 -I`.
- The dictionary's Introduction sheet reads "File Documentation for the IPEDS Directory, 2024-25 (Release 1)".

## Values found

| Record | UNITID | SECTOR | HLOFFER | C21BASIC (2021) | CARNEGIERSCH (2025) |
|---|---|---|---|---|---|
| boston-college | 164924 | 2 Private not-for-profit, 4-year or above | 9 Doctor's degree | 15 Doctoral Universities: Highest Research Activity | 1 Research 1: Very High Spending and Doctorate Production |
| boston-university | 164988 | 2 | 9 | 15 | 1 |
| brandeis-university | 165015 | 2 | 9 | 15 | 1 |
| harvard-university | 166027 | 2 | 9 | 15 | 1 |
| tufts-university | 168148 | 2 | 9 | 15 | 1 |
| umass-boston | 166638 | 1 Public, 4-year or above | 9 | **16 Doctoral Universities: Higher Research Activity** | **1 Research 1: Very High Spending and Doctorate Production** |

- Each UNITID equals the record's own `ipeds` external ID.
- The labels come from the Frequencies sheet.
- The Description sheet for C21BASIC lists the categories as "R1: Doctoral Universities – Very high research activity" and "R2: … High research activity". It also says the classifications "are time-specific snapshots … based on 2019-20 data".
- The 2025 fields (`CARNEGIEIC`, `CARNEGIERSCH`, `CARNEGIESAEC`, `CARNEGIESIZE`) each point to carnegieclassifications.acenet.edu. CARNEGIERSCH has four values: −2 No research designation, 1 Research 1, 2 Research 2, 3 Research Colleges and Universities.
- The proposals' ambiguity note says a newer classification "may exist outside IPEDS". In fact it is in this same HD2024 file.

## Field state

All six `description` fields are null with no evidence and `not_researched` at HEAD `2ac5e75`, which is the base. HEAD has since moved to `853e1ce` (the Azure batches); none of the six records changed.

## Is a classification a fair description?

**Yes, if it is current and attributed.** It is thinner than the MIT ("A university focused on education, research and innovation.") and Northeastern ("A research university that emphasizes experiential learning.") descriptions, which paraphrase their own about pages. But it is neutral, uniform and checkable, and "IPEDS gives its … as …" attributes it honestly. The style difference is acceptable for a first pass; about-page descriptions can replace these later.

**The 2021 snapshot is not fair once 2025 is in the same file.** UMass Boston shows the risk. A description should not present an institution by a superseded classification.

**"Doctoral university" from HLOFFER 9.** HLOFFER 9 means the highest award offered is the doctor's degree. "Doctoral university" is fair for these six, because the 2021 Carnegie class also says "Doctoral Universities". But that is a 2021 Carnegie category name, and the 2025 framework drops it. "University that awards doctoral degrees" states exactly what HLOFFER says. "University" itself is safe: all six records are universities, and "4-year or above" is in their SECTOR label.

## Suggested values (I would accept these)

- **Private five:** "A private not-for-profit university that awards doctoral degrees. IPEDS gives its 2025 Carnegie research activity designation as Research 1: Very High Spending and Doctorate Production."
- **umass-boston:** "A public university that awards doctoral degrees. IPEDS gives its 2025 Carnegie research activity designation as Research 1: Very High Spending and Doctorate Production."
- **Locator pattern:** `HD2024.csv UNITID <id> (<name>): SECTOR <n>, HLOFFER 9 ("Doctor's degree"), CARNEGIERSCH 1 ("Research 1: Very High Spending and Doctorate Production"); labels from the HD2024 dictionary Frequencies sheet`

The label is IPEDS's wording. Carnegie's own site may word the R1 name a little differently, which is why the sentence says "IPEDS gives".

## Reuse line

Your planned widening would be enough for the codes it names, but it should name the field actually used. Suggested addition: "HLOFFER, and CARNEGIERSCH (Carnegie Classification 2025: Research Activity Designation), codes with their published dictionary value labels".

Keep C21BASIC in the line only if a line still uses it. IPEDS data are U.S. government data. The Carnegie labels are short category names published in the IPEDS dictionary, and quoting them as labels is within "codes with their published dictionary value labels".

## Minor

The umass-boston line's ambiguity note says "the value uses the Frequencies sheet label for code 15". That line actually uses code 16. It is a copy slip from the template.
