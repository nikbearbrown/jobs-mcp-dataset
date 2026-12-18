# Review notes: university institution_type from IPEDS SECTOR (2026-12-18)

## Summary

All 8 lines are **accepted**. Each value is the verbatim HD2024 dictionary label for the SECTOR code on the record's own IPEDS UNITID. Both zip hashes match, and every target field is still null and `not_researched` at HEAD.

Two things for the applier:

1. **The dictionary source will not be registered as the batch stands.** `apply_reviewed_batch.py` adds a new source only when a proposal's `source.url` matches it. All 8 lines cite `HD2024.zip`, which resolves to `ipeds-hd2024`, so `ipeds-hd2024-dictionary` from `new-sources.json` would be dropped without any message. My recommendation is to drop it and widen the `ipeds-hd2024` reuse line to cover the dictionary labels (wording below). That is how batch 03 (`ownership`, CONTROL labels) already cites the same dictionary.
2. **The `ipeds-hd2024` reuse line is out of date for more than SECTOR.** It mentions only UNITID, name and website. Records already cite this source for CITY/STABBR/FIPS (`headquarters_area`, 7 records) and CONTROL (`ownership`, 8 records). A replacement line is given below.

On fairness: SECTOR is fair and not misleading. NCES's own College Navigator shows this same concept under the label "Type". The only weakness is overlap: the control half repeats `ownership`. A convention line is suggested below.

## Independence and scope

I did not open the proposer's folders (`ipeds/`, `work/`) or any other reviewer's scratch folder. Everything I used was downloaded or written in `<scratch>/reviewer-44/b61/`. The scripts are in `<scratch>/reviewer-44/scripts/`: `ipeds61.py`, `ipeds61b.py` and `verdicts61.py`, all run with `python3 -I`. `verdicts61.py` asserts every check below before it writes a verdict.

For the ownership precedent I read the committed `review/batches/2026-12-18/03-university-ownership/review-notes.md` in the repo. Every number in this file comes from my own downloads.

I wrote only `verdicts.jsonl` and this file. I made no record, source, receipt, script or git changes. `held.json` is `[]`.

## Source pins (check 3)

Both files were fetched on 2026-12-18 with curl and a generic browser User-Agent. Both returned HTTP 200 with no redirect.

| File | sha256 I computed | Locator prefix | Match |
|---|---|---|---|
| HD2024.zip (1,088,372 bytes) | `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345` | d98425c1…8345 | yes |
| HD2024_Dict.zip (140,379 bytes) | `a68c38003a9e56b1b5f444377540d5120d86cecc35855f84f1393480b862487d` | a68c3800…487d | yes |
| HD2024.csv (extracted) | `d7b20e136fd971d7dce8ad6ec9b7002f0f281f133959f2c3a6c089a5a4610fe5` | — | — |
| HD2024_dict.xlsx (extracted) | `c121d84efdbf5a90266cb03adaa0449b573bbd828326a59217cbaf9acd453794` | — | — |

- **Server dates:** both files report Last-Modified 21 Sep 2025.
- **Release:** the dictionary's Introduction sheet says "File Documentation for the IPEDS Directory, 2024-25", Release 1, September 2025.
- **HD2024.zip hash:** it is also the one pinned in `dataset/evidence/organization-identities/summary.json`.

## Checks 1, 2 and 4, per record

I parsed HD2024.csv as UTF-8 with a byte-order mark. It has 6,072 rows and no duplicate UNITIDs. I read the dictionary with my own zipfile/XML parser. Every row below meets all of these:

- The record's only `ipeds` external_id equals the locator's UNITID.
- INSTNM matches the locator text.
- CYACTIVE is 1.
- SECTOR matches the locator code.
- The Frequencies sheet label for that code equals `proposed_value` exactly.
- At HEAD, `subtype_details.institution_type` is null, with no evidence and a null `review_status` and `as_of`.
- `value_status["subtype_details.institution_type"]` is `not_researched`.

| record_id | UNITID | INSTNM | SECTOR | Frequencies label | CONTROL (= record `ownership`) | ICLEVEL |
|---|---|---|---|---|---|---|
| boston-college | 164924 | Boston College | 2 | Private not-for-profit, 4-year or above | 2 Private not-for-profit | 1 |
| boston-university | 164988 | Boston University | 2 | same | 2 | 1 |
| brandeis-university | 165015 | Brandeis University | 2 | same | 2 | 1 |
| harvard-university | 166027 | Harvard University | 2 | same | 2 | 1 |
| mit | 166683 | Massachusetts Institute of Technology | 2 | same | 2 | 1 |
| northeastern-university | 167358 | Northeastern University | 2 | same | 2 | 1 |
| tufts-university | 168148 | Tufts University | 2 | same | 2 | 1 |
| umass-boston | 166638 | University of Massachusetts-Boston | 1 | Public, 4-year or above | 1 Public | 1 |

`base_commit` is `72c819cf998d90bfc49153e44f58363f86349d8c`. While I was reviewing, HEAD moved to `977fee5` ("Add 266 named roles for SOC 45-53 occupations"). That commit changes nothing under `dataset/records/organizations/` and does not touch `dataset/sources.json`. I re-ran every assertion at `977fee5`, and all 8 still pass. `scripts/check_proposals.py` passes all 8 lines (it checks format only).

### How the dictionary defines SECTOR

- **Varlist sheet:** SECTOR is variable 10086, "Sector of institution", numeric and discrete.
- **Description sheet:** it is one of nine categories made by crossing control with level.
  - The control categories are public, private not-for-profit and private for-profit.
  - The level categories are 4-year and higher, 2-but-less-than-4-year, and less than 2-year.
  - The same sheet defines control as whether the institution is run by publicly or privately elected or appointed officials. It defines level as whether its programs are 4-year or higher, 2-year, or less than 2-year.
- **Frequencies sheet:** lists codes 1–9 plus 0 ("Administrative Unit", 71 rows) and 99 ("Sector unknown (not active)", 22 rows). Codes 1 and 2 have 848 and 1,618 rows.

The proposals' `evidence_summary` describes SECTOR correctly.

## Check 5: is the SECTOR label a fair value for `institution_type`?

Yes. It is fair and not misleading.

- It is the federal statistical agency's own code label, quoted verbatim and tied to a code that can be checked.
- It is the most standard US choice. NCES College Navigator for UNITID 166683 (fetched 2026-12-18) shows MIT's "Type:" as "4-year, Private not-for-profit". That is SECTOR in level-first order. NCES's own consumer tool therefore calls this concept "type".
- "4-year or above" refers to IPEDS level, meaning the institution's programs run four years or more. It does not mean anything about time to a degree. The convention line should name it as IPEDS level so nobody reads it otherwise.

There are two caveats, and neither is a reason to hold:

- **Overlap.** The control half repeats `ownership`, which batch 03 filled from CONTROL in the same file. I checked that they agree on all 8 records. The level half is "4-year or above" for all 8, so for this set the field adds little beyond `ownership`. It still reads correctly on its own, and the two fields come from the same file, so they cannot drift apart within one HD release.
- **Carnegie would be a different field, not a better value.** HD2024 also carries:
  - Carnegie 2025 Institutional Classification (CARNEGIEIC). Examples: "Mixed Undergraduate/Graduate-Doctorate Large/Medium"; MIT is "Special Focus: Technology, Engineering, and Sciences".
  - The 2025 Research Activity Designation (CARNEGIERSCH): all 8 are "Research 1".
  - The 2021 Basic classification (C21BASIC).

  These describe mission and research intensity, not control and level. They are ACE/Carnegie classifications that IPEDS redistributes, so their reuse terms are not NCES's. Their labels also change between versions and displays. The dictionary's C21BASIC label is "Doctoral Universities: Highest Research Activity", but College Navigator shows MIT as "Doctoral Universities: Very High Research Activity". If the dataset wants research intensity, that belongs in its own field with its own source. It should not go into `institution_type`.

**Suggested convention line** (for the dataset's field conventions):

> `subtype_details.institution_type` (U.S. universities): the IPEDS SECTOR value label, verbatim, from the HD file for the record's own `ipeds` UNITID (for example "Private not-for-profit, 4-year or above"). It means IPEDS control × level only. It is not a Carnegie classification, research designation, religious affiliation or legal-entity type. Its control half must match `ownership` from the same HD release. Codes 0 and 99 are not used. A university without a UNITID stays `not_researched` until a non-U.S. convention is written.

For the applier, these values would mirror `ownership`:

- `verification.authority`: "NCES IPEDS HD2024 (2024-25 directory, Release 1, September 2025)".
- `verification.method`: "HD2024 SECTOR code and its dictionary value label for the record's linked UNITID; IPEDS sector (control × level), not a Carnegie classification".

## Check 6: `ipeds-hd2024` reuse line

The current line is: "Public U.S. government institutional directory. UNITID, reviewed name and website used; no individual contact information; EIN used only as a join key to the IRS exempt-organization file."

Records citing `ipeds-hd2024` at HEAD:

| Field | Records | HD2024 columns used |
|---|---|---|
| external_ids | 8 | UNITID |
| headquarters_area | 7 (boston-college's is still empty) | CITY, STABBR, FIPS |
| ownership | 8 | CONTROL |

The current line covers only the first row. Suggested wording:

> Public U.S. government institutional directory (HD2024.csv and its HD2024_Dict.zip data dictionary). Used: UNITID, reviewed name and website; CITY, STABBR and FIPS state for headquarters area; CONTROL and SECTOR codes with their published dictionary value labels. Not used: street address, ZIP, telephone, chief administrator name or title, or any other individual contact information. EIN used only as a join key to the IRS exempt-organization file.

HD2024 does contain ADDR, ZIP, GENTELE, CHFNM and CHFTITLE, so the explicit "Not used" list is worth keeping.

### What to do about `ipeds-hd2024-dictionary`

The `new-sources.json` entry is well-formed. It uses the same keys as `sources.json`, and neither the key nor the URL is registered yet. As noted in the summary, the applier would never write it, because no proposal's `source.url` is `HD2024_Dict.zip`. There are two options:

- **(a) Recommended.** Drop the separate source and use the widened line above. This matches batch 03, where `ownership`'s CONTROL labels came from the same dictionary and cite only `ipeds-hd2024`. The locators already name `HD2024_Dict.zip` and the Frequencies sheet, and the dictionary hash is in `release_or_version`.
- **(b)** Register it by hand and add it as a second evidence item on each `institution_type`. For consistency it should then also go on the 8 `ownership` fields. If the source is registered but never cited, it is dead weight in `sources.json`.
