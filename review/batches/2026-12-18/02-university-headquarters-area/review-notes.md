# Review notes: university headquarters_area (2026-12-18)

Independent reviewer pass. I did not write these proposals and did not read the proposer's working code or extracted files. I treated every proposal line as an untrusted claim. I made no record, git, GitHub or issue changes. I wrote only `verdicts.jsonl` and this file.

## Result

| Verdict | Count |
|---|---|
| accepted | 7 |
| needs_evidence | 1 (boston-college) |
| conflict, rejected, duplicate | 0 |

Accepted: boston-university (Boston), brandeis-university (Waltham), harvard-university (Cambridge), mit (Cambridge), northeastern-university (Boston), tufts-university (Medford), umass-boston (Boston). All are `region` Massachusetts and `country_code` US.

Held: boston-college. Its proposed value `{"city": "Chestnut Hill", "region": "Massachusetts", "country_code": "US"}` matches the source row exactly. The problem is what the field should mean, not the value (see caveats).

## Source pins

| File | sha256 I computed | Expected | Match |
|---|---|---|---|
| HD2024.zip | `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345` | `dataset/evidence/organization-identities/summary.json` → `sources.ipeds.archive_sha256` | yes |
| HD2024_Dict.zip | `a68c38003a9e56b1b5f444377540d5120d86cecc35855f84f1393480b862487d` | proposal `release_or_version` | yes |
| HD2024.csv (extracted) | `d7b20e136fd971d7dce8ad6ec9b7002f0f281f133959f2c3a6c089a5a4610fe5` | none (recorded for reuse) | n/a |
| HD2024_dict.xlsx (extracted) | `c121d84efdbf5a90266cb03adaa0449b573bbd828326a59217cbaf9acd453794` | none (recorded for reuse) | n/a |

The dictionary's Introduction sheet identifies the file as "IPEDS Directory, 2024-25", Release 1, September 2025. Both archives contain one file each, dated 2025-09-21.

## Method

1. Extracted both archives into a new reviewer directory (`<scratch>/reviewer-0203/`), separate from the proposer's files. I parsed them with my own scripts. The CSV was decoded as UTF-8 with BOM and read with `csv.DictReader`. The dictionary was read with openpyxl.
2. HD2024.csv has 6,072 rows, 72 columns and no duplicate UNITIDs. Each of the 8 UNITIDs appears exactly once.
3. For each line I checked the following:
   - The record file's `organization_id` equals `record_id`.
   - The record's only `ipeds` external ID equals the UNITID in the proposal locator.
   - The HD2024 row's WEBADDR equals the record's `website_url`, ignoring scheme and trailing slash.
   - INSTNM is consistent with `display_name`.
   - CYACTIVE = 1.
   - `value_status.headquarters_area` is still `not_researched`, with every value key null.
4. I compared the expected value with the proposal by exact equality. The expected value was city = CITY, region = the dictionary label for FIPS (cross-checked against the STABBR label), and country_code = US because FIPS/STABBR is a U.S. state.
5. The repo is at `d19d7e80072402741e3608b278d3a279ef557a90`, the proposals' `base_commit`, and `dataset/` has no diff against it. `scripts/check_proposals.py` passes all 8 lines (format only).

## Identity

| record_id | UNITID | INSTNM | WEBADDR | CITY | ZIP | COUNTYNM |
|---|---|---|---|---|---|---|
| boston-college | 164924 | Boston College | www.bc.edu/ | Chestnut Hill | 02467 | Middlesex County |
| boston-university | 164988 | Boston University | www.bu.edu/ | Boston | 02215 | Suffolk County |
| brandeis-university | 165015 | Brandeis University | https://www.brandeis.edu/ | Waltham | 02454-9110 | Middlesex County |
| harvard-university | 166027 | Harvard University | www.harvard.edu/ | Cambridge | 02138 | Middlesex County |
| mit | 166683 | Massachusetts Institute of Technology | web.mit.edu/ | Cambridge | 02139-4301 | Middlesex County |
| northeastern-university | 167358 | Northeastern University | www.northeastern.edu/ | Boston | 02115-5005 | Suffolk County |
| tufts-university | 168148 | Tufts University | https://www.tufts.edu/ | Medford | 02155-5555 | Middlesex County |
| umass-boston | 166638 | University of Massachusetts-Boston | www.umb.edu/ | Boston | 02125-3393 | Suffolk County |

All rows have STABBR MA and FIPS 25. The dictionary labels both as Massachusetts.

UMass Boston's row is the campus UNITID, with F1SYSNAM "University of Massachusetts". It is not a system-level ID.

## Scope and meaning

- **Field fit.** The dictionary defines CITY as "City location of institution" and ADDR as the institution's street address. For a university record, the city of the institution's own IPEDS address is a fair headquarters area. The existing populated example in the repo (MassRobotics) uses the same shape, with the full state name as `region`.
- **Boston College (held).** "Chestnut Hill" is a USPS postal place name. It is not a municipality: ZIP 02467 covers parts of Newton, Brookline and Boston. The same HD2024 row supports Newton rather than Chestnut Hill: COUNTYNM is Middlesex (Brookline is in Norfolk and Boston in Suffolk), and LOCALE is 13, "City: Small". The schema does not say whether `headquarters_area.city` means postal city or municipality. Accepting this line would set that convention by default. To resolve it, a maintainer picks one of two options:
  - Postal city: accept this line as is, citing the same row.
  - Municipality: re-propose `Newton` with a municipal or Census geography source. IPEDS CITY alone does not state the municipality.
- **Tufts (accepted, with a caveat).** The main campus straddles Medford and Somerville, and HD2024 ADDR is blank for this row. CITY Medford is a municipality, matches ZIP 02155 and Middlesex County, and is the institution's reporting city.
- **Harvard and MIT.** Both have additional sites, such as Harvard's Allston and Longwood campuses in Boston. The IPEDS address city (Cambridge) is the main administrative location. That is a fair headquarters area and makes no claim about other sites.
- **Rights.** NCES IPEDS is public U.S. government data. `dataset/sources.json` already has `ipeds-hd2024`. Only institution-level directory fields are used, with no contacts. The proposals' `reuse_basis` is consistent with this.

## Applying accepted lines

- Use `source_id` `ipeds-hd2024` and the `checked_locator` from `verdicts.jsonl`.
- Do not apply boston-college. Leave its `value_status.headquarters_area` as `not_researched` until the convention is decided.
- I could not open the NCES online glossary: one URL returned 404 and the other is a JavaScript shell. The definitions above come from the pinned dictionary file.
