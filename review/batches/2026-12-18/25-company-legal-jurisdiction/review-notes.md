# Review notes: batch 25, company legal_jurisdiction

**Summary.** I accepted all 16 proposal lines. 0 were needs_evidence, conflict, rejected or duplicate. Each line sets `legal_jurisdiction` to "Delaware". I reopened the SEC Form D quarterly zips myself, from the cluster copy, and checked every claim with my own code. For each line, the cited accession is the latest issuer row for the record's own `sec_cik` across 2018q1 to 2026q3. Every row for that CIK says DELAWARE. The filing date matches. The field is still null and `not_researched`.

I also checked all 53 held entries. Every hold reason is accurate. One of them, Tesla, shows the hold rule working: its Form D says Delaware, but it reincorporated in Texas in 2024.

Before or while applying, a maintainer should:
- widen the `reuse` note on three existing source entries;
- confirm the naming convention for jurisdictions.

Details for both are under "Follow-ups for whoever applies the batch" below.

## What was reviewed

| File | sha256 |
|---|---|
| `proposals.jsonl` (16 lines) | `751d9e6b91d916007d6f893947455dcb611a24c1ac1a363fd3c0bdae151b820c` |
| `held.json` (53 entries) | `bef5718d9b1cda9b7a3d339bcbfb05d7133bdbb90247ba6e45b896cbcff6a666` |
| `new-sources.json` (4 entries) | `9b02846091d5fef80952c6677238447743954e1e5ad6aa62299d9d904fab4a4d` |
| `dataset/sources.json` at review time | `824c4070caf2ec74b208cfc50fa2e5b646f75a55e86913a9f5a4f1789d392b70` |

Branch `overnight/2026-12-18-dataset-batches`. The proposals' `base_commit` is `7427480a44f723471dccfdcd2ea9bf05d3298b94`. While I was reviewing, another session committed `4e1049a` on top of it ("Add BLS typical work experience for 732 occupations"). That commit does not touch:
- any company record;
- `dataset/sources.json`;
- the 16 companies' lines in `dataset/records.jsonl`. They still have a null `legal_jurisdiction` with `not_researched`.

`git diff` showed no change to the 16 record files or to `dataset/sources.json` between `base_commit` and the current HEAD, in the index, or in the working tree.

## Source copy and hashes

- **Origin:** `<research-cluster>/jobs/data-sets/sec-form-d/raw/`. I copied it read-only over ssh (tar to stdout) into my own reviewer folder. I fetched nothing from sec.gov and wrote nothing on the cluster.
- **Files copied:** the 35 zips from 2018q1 to 2026q3, plus `SHA256SUMS`.
- **SHA256SUMS:** its own sha256 is `181a046790dca3e7881efa69b8f7ceb9a195ddec619037f2db7ad6f8707ec477`. That value is the same on the cluster and in my copy.
- **Zip check:** all 35 zips passed `shasum -a 256 -c` against `SHA256SUMS`.

Zips cited by the proposals:

| Quarter | sha256 (matches SHA256SUMS and the proposal's `release_or_version`) |
|---|---|
| 2025q1_d.zip | `d98c166e1b7995a2daf0632028825cd3217186299912ae4cdee0e1e3dd7c281c` |
| 2025q2_d.zip | `ea133398badf32d0abf6ecc92bdcd7db4c6daafd901f007b380dc5fccee64ff2` |
| 2025q3_d.zip | `18c57a72d6d19b65b51ad55a43c18bfd78aadf88643437fcfca2a279a9f0a26b` |
| 2025q4_d.zip | `74cd9fc70ef008e5cbd27ffa7fab7c715947d8a712d3a28dcda98790248a0f29` |
| 2026q1_d.zip | `3d2fb8915fd6c22747b7935f05d1cc66523d2bc1134896d1f03c6f1c16fad9d8` |
| 2026q2_d.zip | `e7a08365a5600d1e72357687c76cda20075c00e6817008fcd9fa7064a984592a` |
| 2026q3_d.zip | `03669a23e724645a8bbcad51822cf7f4b27f91c3f2bedac9dcff3c23e68e84bf` |

## Method

I wrote my own scripts (in my reviewer scratch folder) and ran them with `python3 -I`. They read only `ISSUERS.tsv` and `FORMDSUBMISSION.tsv` from inside each zip. RELATEDPERSONS and SIGNATURES were never opened. No address, phone or person field was printed or kept.

1. **Linked companies.** I loaded every company record that has a `sec_cik` external id: 69 records with 69 CIKs. That equals the 16 proposals plus the 53 held entries, with no overlap and no record missing.
2. **Parsing.** I parsed all 35 quarters as plain tab-split rows, with a column-count check: 480,855 ISSUERS rows and 472,993 FORMDSUBMISSION rows, 0 malformed.
3. **Matching.** For each CIK, compared as an integer, I kept every issuer row with these fields: accession, primary flag, ENTITYNAME, JURISDICTIONOFINC, previous names, entity type and state code. I joined each row to FORMDSUBMISSION on the full accession within the same quarter, for FILING_DATE, SUBMISSIONTYPE and TESTORLIVE. I parsed FILING_DATE in both formats the files use (`DD-MON-YYYY` and `YYYY-MM-DD hh:mm:ss`).
4. **Per-line checks.** For each proposal line I checked:
   - **CIK and path.** The locator's CIK equals the record's `sec_cik`, and `record_path` matches.
   - **Accession row.** The accession is a primary-issuer row for that CIK in the quarter named by the URL. It is the only issuer on that accession (no co-issuers). It has the stated JURISDICTIONOFINC, and FILING_DATE equals both the locator and `effective_date`. All are LIVE filings.
   - **Latest row.** The row is the latest by filing date across 2018q1 to 2026q3, with no ties. The number of rows equals the count in `evidence_summary`. All rows give one jurisdiction.
   - **Format.** The value is the title-case form of the SEC string.
   - **Identity.** ENTITYNAME agrees with the record's `legal_name`, or its `display_name` when `legal_name` is null.
   - **Target field.** The record's `legal_jurisdiction.value` is null, and `value_status.legal_jurisdiction` is `not_researched`, as stated in `current_status`. `dataset/records.jsonl` agrees for all 16.
   - **Sources.** The cited URL is either in `dataset/sources.json` or in `new-sources.json`.
5. **Field meaning.** `FormD_readme.html` defines JURISDICTIONOFINC as "Jurisdiction of Incorporation/Organization". That is the right meaning for `legal_jurisdiction`.

## Per-line results

All 16 match on every point above. Every latest row is a primary-issuer, sole-issuer, LIVE filing that says DELAWARE.

| record_id | quarter | latest filing | rows | ENTITYNAME |
|---|---|---|---|---|
| acumino | 2026q2 | 2026-06-25 D | 4 | Acumino, Inc. |
| axoft | 2026q2 | 2026-05-07 D | 3 | AXOFT, INC. |
| cambridge-terahertz | 2025q3 | 2025-07-21 D | 1 | Cambridge Terahertz, Inc. |
| code-metal | 2026q3 | 2026-07-13 D | 6 | Code Metal, Inc. |
| electrified-thermal-solutions | 2025q1 | 2025-02-13 D | 2 | Electrified Thermal Solutions, Inc. |
| kytopen | 2025q1 | 2025-02-20 D | 5 | Kytopen Corp. |
| magnendo | 2026q3 | 2026-07-29 D | 3 | Magnendo Corp. |
| nanopath | 2025q1 | 2025-02-06 D | 2 | Nanopath Inc |
| pison-technology | 2025q1 | 2025-01-29 D | 4 | Pison Technology, Inc. |
| realtime-robotics | 2025q1 | 2025-03-21 D | 5 | Realtime Robotics, Inc. |
| sec-1373715 | 2025q3 | 2025-09-26 D | 1 | ServiceNow, Inc. |
| sec-1640147 | 2026q1 | 2026-02-17 D | 7 | Snowflake Inc. |
| sec-50863 | 2025q1 | 2025-03-25 D | 2 | INTEL CORP |
| sec-883241 | 2025q4 | 2025-12-08 D | 1 | SYNOPSYS INC |
| tutor-intelligence | 2025q2 | 2025-05-14 D | 6 | Tutor Intelligence, Inc. |
| wibotic | 2025q3 | 2025-08-21 D/A | 9 | WiBotic Inc. |

**Identity and renames.** ENTITYNAME is identical to `legal_name` for the 12 startup records. For the 4 public-company records `legal_name` is null, and ENTITYNAME is identical to `display_name`. Names to flag, none of which blocks a line:
- **Snowflake:** the two 2018 rows say "Snowflake Computing, Inc.", the EDGAR previous name on its later rows. Same CIK, all DELAWARE.
- **ServiceNow:** EDGAR previous name "SERVICE-NOW.COM".
- **Nanopath:** issuer previous name "nanopathdx LLC" on both rows.

**Accession prefixes.** The kytopen and nanopath accessions start with a filing agent's CIK. In both, the issuer row carries the record's own CIK as the sole primary issuer.

**Single filings.** cambridge-terahertz and sec-883241 (Synopsys) have only one Form D row each. Consistency there rests on that one filing.

**WiBotic.** Its latest row is a D/A amendment. That is still its latest self-report.

## Value format

"Delaware", the title case of "DELAWARE", is reasonable here.
- The schema makes `legal_jurisdiction.value` a free string (minLength 1).
- An earlier contributor's leads used plain state names.
- The record's `external_ids[].jurisdiction` already carries the country ("US"), so the record does not lose the country.

For this batch every value is "Delaware", which is unambiguous. Two cases will need a written convention before later batches:
- "Washington" (held Microsoft record) can be read as the state or as D.C.
- The SEC string "CANADA (FEDERAL LEVEL)" (held kraken-robotics record) would title-case to "Canada (Federal Level)".

I suggest a short rule in the field docs, for example: US state name for US states; "Canada (federal)" or the province for Canada; the country name otherwise.

## Staleness and reincorporation

The oldest accepted latest filing is 2025-01-29 (pison-technology), and the newest is 2026-07-29. As of my knowledge, none of the 16 companies reincorporated after its latest filing. For the four public companies, Delaware also agrees with what I know of their 10-K cover pages:
- Intel
- Synopsys, which stayed Delaware after its 2025 Ansys acquisition
- ServiceNow
- Snowflake

I did not re-fetch any 10-K or state registry (sec.gov was off-limits). No line needed `conflict`.

The data sets end at 2026q3 (filings through 2026-09-30, fetched 2026-11-02). "Latest" therefore means latest as of 2026-09-30.

## New sources (`new-sources.json`)

SOURCE.md gives the SEC pattern as:
- `https://www.sec.gov/files/structureddata/data/form-d-data-sets/YYYYqN_d.zip` for 2014 onward;
- `/files/datastandardsinnovation/data/form-d-data-sets/` for 2026q2 and 2026q3.

All four entries follow it:
- `sec-form-d-2025q4-d` and `sec-form-d-2026q1-d` use structureddata.
- `sec-form-d-2026q2-d` and `sec-form-d-2026q3-d` use datastandardsinnovation.

None of the four URLs or ids is already in `dataset/sources.json`. Each id matches its URL's quarter. Their `reuse` text names jurisdiction of incorporation explicitly.

## Rights

The rights notes come from SOURCE.md and README.txt on the cluster:
- **Copying:** sec.gov says information on its site is public and may be copied or further distributed without permission, with appropriate citation to the SEC.
- **Names and marks:** the SEC seal, logos and the names "SEC" and "EDGAR" may not be used as a business name or trademark.
- **Fair access:** at most 10 requests per second across all machines.
- **Accuracy:** the data sets page disclaims accuracy ("not a substitute for the filings").
- **Personal data:** RELATEDPERSONS and SIGNATURES name people and must be dropped. This batch uses only the issuer's own jurisdiction, so none of that data is carried into the dataset.

The proposals' `reuse_basis` ("public information, may be copied with citation; issuer jurisdiction field only") is consistent with these terms.

## Follow-ups for whoever applies the batch

1. **Widen three reuse notes.** Ten accepted lines cite existing entries `sec-form-d-2025q1-d`, `sec-form-d-2025q2-d` and `sec-form-d-2025q3-d`. Their `reuse` note says "Named primary-issuer legal name and CIK only." Widen it to include jurisdiction of incorporation, worded like the new entries, so the citation does not exceed the recorded reuse scope.
2. **Add the new sources.** Add the four entries from `new-sources.json` before citing them. They are used by:
   - acumino and axoft (2026q2);
   - code-metal and magnendo (2026q3);
   - sec-1640147 (2026q1);
   - sec-883241 (2025q4).
3. **Fill the other fields.** Set `legal_jurisdiction.as_of` and `verification`, and change `value_status.legal_jurisdiction` to `populated`. In the evidence, keep the ambiguity wording: the value is self-reported on Form D and was not checked against the state registry.

## Held spot-check (all 53 verified, 12 shown)

I recomputed every held entry from my own scan.
- **No Form D row (28 entries):** none of these CIKs has an issuer row anywhere in 2018q1 to 2026q3.
- **Old filings (25 entries):** the latest row's date and jurisdiction match the hold reason exactly, and every row for each CIK gives one jurisdiction.

All 53 records still have `legal_jurisdiction` null and `not_researched`. The cutoff was applied consistently: the newest held latest filing is 2024-04-24 (Zscaler), and the oldest accepted one is 2025-01-29.

| record_id | my scan | note |
|---|---|---|
| sec-1318605 (Tesla, Inc.) | 1 row, latest 2018-11-20, DELAWARE | **Hold is essential.** Tesla reincorporated in Texas in June 2024, so Delaware from this filing would be wrong today. |
| sec-789019 (MICROSOFT CORP) | 2 rows, latest 2020-07-24, WASHINGTON | Correct; held only for age. Its 10-K also says Washington, so another source could settle it. |
| kraken-robotics | 1 row, 2018-03-21, CANADA (FEDERAL LEVEL) | Held for age. Needs the format convention above. |
| sec-1717115 (display Tempus AI, Inc.) | 3 rows, latest 2022-10-17, DELAWARE; ENTITYNAME Tempus Labs, Inc. | **Rename flag** for whoever revisits: the Form D name is the pre-rename legal name. |
| sec-1108524 (display Salesforce, Inc.) | 3 rows, latest 2019-10-10, DELAWARE; ENTITYNAME SALESFORCE.COM, INC. | Pre-rename name; held for age. |
| commonwealth-fusion-systems | 4 rows, latest 2021-12-02, DELAWARE; Commonwealth Fusion Systems LLC | An LLC. Delaware is the organisation jurisdiction. |
| sec-1713683 (Zscaler, Inc.) | 1 row, 2024-04-24, DELAWARE | Newest held filing. Correctly on the old side of the cutoff. |
| volta-labs | 3 rows, latest 2024-03-22, DELAWARE | Matches the reason. |
| sec-1321655 (Palantir Technologies Inc.) | 1 row, 2020-07-02, DELAWARE | Matches the reason. |
| sec-1018724 (AMAZON COM INC) | 0 rows | Matches "No Form D issuer row". |
| sec-1045810 (NVIDIA CORP) | 0 rows | Matches. |
| sec-1091587 (ABB LTD) | 0 rows | Matches. A foreign issuer; any later proposal must not assume a US state. |

## Not done

- No sec.gov fetch, state-registry lookup or 10-K check.
- Filings after 2026-09-30 are not in any data set yet.
- No record, `sources.json`, receipt, script, git state or cluster file was changed.
- The only files written in the repo are `verdicts.jsonl` and this `review-notes.md`.
