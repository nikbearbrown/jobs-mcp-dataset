# Review notes: university ownership (2026-12-18)

Independent reviewer pass. I did not write these proposals and did not read the proposer's working code or extracted files. I treated every proposal line as an untrusted claim. I made no record, git, GitHub or issue changes. I wrote only `verdicts.jsonl` and this file.

## Result

| Verdict | Count |
|---|---|
| accepted | 8 |
| needs_evidence, conflict, rejected, duplicate | 0 |

The following records get `Private not-for-profit` (CONTROL 2):

- boston-college
- boston-university
- brandeis-university
- harvard-university
- mit
- northeastern-university
- tufts-university

umass-boston gets `Public` (CONTROL 1).

## Source pins

| File | sha256 I computed | Expected | Match |
|---|---|---|---|
| HD2024.zip | `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345` | `dataset/evidence/organization-identities/summary.json` → `sources.ipeds.archive_sha256` | yes |
| HD2024_Dict.zip | `a68c38003a9e56b1b5f444377540d5120d86cecc35855f84f1393480b862487d` | proposal `release_or_version` | yes |
| HD2024.csv (extracted) | `d7b20e136fd971d7dce8ad6ec9b7002f0f281f133959f2c3a6c089a5a4610fe5` | none (recorded for reuse) | n/a |
| HD2024_dict.xlsx (extracted) | `c121d84efdbf5a90266cb03adaa0449b573bbd828326a59217cbaf9acd453794` | none (recorded for reuse) | n/a |

The dictionary identifies the file as "IPEDS Directory, 2024-25", Release 1, September 2025.

## Method

1. I used the same independent extraction and parsing as batch 02, in `<scratch>/reviewer-0203/`. HD2024.csv has 6,072 rows and no duplicate UNITIDs. Each of the 8 UNITIDs appears exactly once.
2. For each line I checked the following:
   - The record's `organization_id` equals `record_id`.
   - The record's only `ipeds` external ID equals the cited UNITID.
   - WEBADDR equals the record's `website_url`, ignoring scheme and trailing slash.
   - INSTNM is consistent with `display_name`.
   - CYACTIVE = 1.
   - `value_status.ownership` is still `not_researched` and `ownership.value` is null.
3. I compared the proposed string with the Frequencies-sheet `ValueLabel` for that row's CONTROL code by exact equality. The labels are 1 = "Public", 2 = "Private not-for-profit", 3 = "Private for-profit" and -3 = "{Not available}". SECTOR is consistent for every row: 2 = "Private not-for-profit, 4-year or above" and 1 = "Public, 4-year or above".
4. The repo is at the proposals' `base_commit` `d19d7e80072402741e3608b278d3a279ef557a90`, and `dataset/` has no diff against it. `scripts/check_proposals.py` passes all 8 lines (format only).

| record_id | UNITID | INSTNM | CONTROL | SECTOR |
|---|---|---|---|---|
| boston-college | 164924 | Boston College | 2 (Private not-for-profit) | 2 |
| boston-university | 164988 | Boston University | 2 (Private not-for-profit) | 2 |
| brandeis-university | 165015 | Brandeis University | 2 (Private not-for-profit) | 2 |
| harvard-university | 166027 | Harvard University | 2 (Private not-for-profit) | 2 |
| mit | 166683 | Massachusetts Institute of Technology | 2 (Private not-for-profit) | 2 |
| northeastern-university | 167358 | Northeastern University | 2 (Private not-for-profit) | 2 |
| tufts-university | 168148 | Tufts University | 2 (Private not-for-profit) | 2 |
| umass-boston | 166638 | University of Massachusetts-Boston | 1 (Public) | 1 |

UMass Boston's CONTROL is read from the campus row, UNITID 166638, whose F1SYSNAM is "University of Massachusetts". It is not inherited from a system-level ID.

## Scope and meaning

- The dictionary's Description sheet defines CONTROL as a classification of whether an institution is operated by publicly elected or appointed officials (public) or by privately elected or appointed officials (private), with the not-for-profit and for-profit split defined by whether those in control receive compensation beyond wages and expenses.
- For a university, that is a fair value for the record's free-text `ownership` field. It is a classification of control, not a claim about legal entity, governance or corporate structure. The proposals' `evidence_summary` says this too.
- No organization in the repo has a populated `ownership` value yet, so no existing vocabulary conflicts with these values.
- **Caveat for applying.** For a company record, "Public" could be misread as "publicly traded". To make the IPEDS meaning explicit, the applier should set the following:
  - `verification.authority` to NCES IPEDS.
  - `verification.method` to something like "HD2024 CONTROL (control of institution) value label".
  - `as_of` to the source edition (the IPEDS 2024-25 directory, Release 1, September 2025), or leave it null if the schema needs a single date and none is given. Do not invent a date.
  - The reviewer check date is 2026-12-18.
- **Rights.** NCES IPEDS is public U.S. government data. `dataset/sources.json` already has `ipeds-hd2024`. Only the institution-level CONTROL field is used.

## Applying accepted lines

Use `source_id` `ipeds-hd2024` and the `checked_locator` from `verdicts.jsonl`. Change only `ownership` and `value_status.ownership` on these 8 records.
