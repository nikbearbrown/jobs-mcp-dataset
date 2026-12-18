# Review notes: batch 24, occupation `facts.typical_experience`

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working files or any other reviewer's folder. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order. This review changed no dataset records, sources, receipts, scripts or git state.

## Result

| Verdict | Count |
|---|---|
| accepted | 732 |
| needs_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

I accepted all 732 lines. Every code, title and work-experience category was confirmed against the live BLS page, twice: once against my own hashed extract, and once by sending all 732 code and category pairs back into the page and comparing them with the table cells. The 732 proposals plus the 188 held records cover all 920 occupation records whose field is `unknown` or `not_researched`, with no overlap. Three wording notes follow under "Sentence". None of them blocks the batch.

## Source as reopened

- URL: https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm. bls.gov refuses curl, so I opened it in the built-in browser in a tab I created for this review. I only read it.
- Table caption: "Table 5.4 Education and training assignments by detailed occupation, 2025".
- Page footer: "Last modified date: September 1, 2026". The table footer reads "Source: U.S. Bureau of Labor Statistics."
- The page has one table. Its column headers are:
  1. 2025 National Employment Matrix title
  2. 2025 National Employment Matrix code
  3. Typical education needed for entry
  4. Work experience in a related occupation
  5. Typical on-the-job training needed to attain competency in the occupation
  6. Related Occupational Outlook Handbook (OOH) content
- Body rows: 831, each with 6 cells. The title is in a `th`. There are 831 distinct codes, all in `NN-NNNN` form.
- The "Work experience in a related occupation" column has exactly 3 values, all plain ASCII with no extra whitespace:
  - None: 716
  - Less than 5 years: 87
  - 5 years or more: 28
- Seven rows are BLS broad or aggregate codes ending in 0: 13-1020, 13-2020, 29-2010, 31-1120, 39-7010, 47-4090 and 51-2090. No proposal uses any of them.

### "None" is BLS's own category

The BLS technical documentation page "Measures of Education and Training" (https://www.bls.gov/emp/documentation/education/tech.htm, last modified August 27, 2026) lists the work-experience assignments as "5 years or more", "Less than 5 years" and "None". It defines the category as showing whether work experience in a related occupation is commonly considered necessary by employers for entry into the occupation, or is a commonly accepted substitute for formal training. It also says BLS economists determine the typical path to entry and apply it across all three categories. So "None" is a BLS assignment that no related-occupation experience is typically needed for entry. It is not our `unknown`.

### Rights

The BLS copyright page (https://www.bls.gov/opub/copyright-information.htm, read the same day) says everything BLS publishes is in the public domain, except previously copyrighted photographs and illustrations. It asks users to cite BLS as the source. The batch restates only category labels and codes, with citation, so each proposal's `reuse_basis` ("U.S. government work (BLS), public domain; category label only") is correct. `dataset/sources.json` already has `bls-ep-table-5-4` from batch 10, with the same URL and last-modified date, so no new source entry is needed.

## How rows were extracted and checked

1. **Extract.** I wrote my own in-page JavaScript. It reads `table tbody tr`, taking the title from cell 1 (`th`), the code from cell 2 and the work-experience text from cell 4. It turns each row into one line, `code|title|work experience`. The in-page SHA-256 of the 831 lines, each ending in a newline, is `7a5664cd4b58ecacb803b4fd64458963e7384bab14a9ca7bc63e0bb972bdd5c8`.
2. **Copy-out.** I copied the rows out in three chunks of 280, 280 and 271 rows. Each chunk's local SHA-256 matched the hash computed in the page, and so did the joined file. The extract is at `<scratch>/reviewer-24/bls_table54_2025_workexp_extract.txt`. That is a scratch folder outside the repository. The check scripts are beside it: `<scratch>/reviewer-24/check.py` and `<scratch>/reviewer-24/write_verdicts.py`.
3. **Line checks.** I checked each proposal line with my own local script:
   - JSON keys, `record_family`, `field_path`, `kind`, `current_value` null, and `base_commit`.
   - That `record_path` matches `record_id`, and the record's `entity_id` and `record_type`.
   - That `facts.classification.value` is `O*NET-SOC` with code `<6-digit>.00`, and the 6-digit code has an exact row in my extract.
   - The locator's exact format, code and category.
   - The category quoted in `proposed_value`, compared with the BLS cell character for character.
   - The whole `proposed_value`, which must equal a fixed template filled with the BLS category and code. This guards against overclaiming.
   - `source.url`, `release_or_version`, `accessed_on`, `effective_date` null and `reuse_basis`.
   - Title identity, after ignoring case, punctuation, "and" and plurals. In practice all 732 titles match exactly once case and punctuation are ignored. None needed the "and" or plural allowance, and none needed a scope judgment.
   - That the target `facts.typical_experience` still has value null and empty evidence, and its `value_status` equals the line's `current_status`.
   - Duplicate records and duplicate 6-digit codes within the batch.
4. **Unchanged since base.** `base_commit` `7427480` is the current HEAD of `overnight/2026-12-18-dataset-batches`. `git status --porcelain -- dataset/` shows no changes, and `git diff --name-only 7427480 -- <path>` is empty for every target file. I ran this again just before writing the verdicts.
5. **Second check against the live page.** I sent all 732 code and category pairs back into the live page and compared each with the table cell directly. All 732 matched.

## Findings

- **Values:** all 732 categories match BLS exactly, in both `proposed_value` and the locator. The batch has 627 lines with "None", 81 with "Less than 5 years" and 24 with "5 years or more".
- **Identity:** all 732 records carry O*NET-SOC `<code>.00` with an exact 6-digit Table 5.4 row.
  - No proposal uses an aggregate code.
  - No 6-digit code is used twice.
  - All display names match the BLS titles.
- **No overwrite:** all 732 target fields are still null with empty evidence.
  - Status is `unknown` in 641 records and `not_researched` in 91, matching each line's `current_status`.
  - None of the 96 records whose field is already populated (all citing `onet-31`) is proposed.
- **Child occupations:** 66 lines carry an `ambiguity` note that O*NET publishes more specific child occupations under the same SOC code.
  - I checked each note's list of child codes against the dataset. Every list exactly matches the child records that exist.
  - Each of these lines targets only the SOC-level `.00` record, and the sentence says nothing about the children.
  - The notes list 137 child codes in all. 130 of those child records are in `held.json`. The other 7 already hold a populated O*NET value and are untouched. They are 11-9041.01, 13-1199.05, 17-3024.01, 19-1029.04, 19-3039.03, 29-1071.01 and 51-8013.04.
- **Duplicates:** there are none.
- **Coverage:**
  - There are 1,016 occupation records. 920 have `facts.typical_experience` `unknown` (805) or `not_researched` (115), matching `dataset/coverage.json`.
  - The 732 proposals plus the 188 held records equal exactly those 920, with no overlap and nothing missing.
  - No held record is also proposed.
  - No record with a `.00` code and an exact BLS row was left out.

### Sentence

Every line uses the same sentence:

> BLS Employment Projections: typical work experience in a related occupation is "<category>" (2025 National Employment Matrix code NN-NNNN). This is a BLS assignment for the occupation, not an individual hiring requirement.

It names BLS, quotes the BLS category, gives the matrix code and says it is not an individual hiring requirement. I accept it. Three points where it could be misread are worth considering in a later wording pass. None blocks this batch.

1. **Missing "for entry".** The sentence leaves out "for entry". BLS defines the category as related-occupation experience typically needed to enter the occupation. "Typical work experience in a related occupation is '5 years or more'" could be read as describing the experience that people already in the job have. A clearer wording would be: "work experience in a related occupation typically needed for entry is '5 years or more'".
2. **"None" could look like an empty field.** "None" sits in curly quotes after the "BLS Employment Projections:" prefix, so it reads as a label, and the full sentence is clear. But a consumer that extracts only the quoted token could mistake BLS's "None" for a null or unknown value. Show the full sentence, or write "'None' (BLS category)".
3. **Two kinds of evidence in one field.** After this batch the field will hold two kinds of evidence:
   - The 96 existing values are O*NET survey distributions of related work experience. They use a finer scale, such as "Over 2 years, up to and including 4 years", and have their own "None".
   - The 732 new values are BLS assignments.

   Each sentence names its source, so readers can tell them apart. Five of the seven populated O*NET child records above say "Over 2 years…" or "Over 4 years…" while their SOC parent here gets the BLS "None". These are different records, sources and measures, so there is no conflict, but a reader comparing parent and child will see the contrast.

### Notes for whoever applies the batch

- Cite the existing source id `bls-ep-table-5-4`. Batch 10's verification wording ("Exact 6-digit SOC row match to the O*NET-SOC .00 record; category label copied verbatim") fits here too.
- After applying, regenerate `dataset/coverage.json`. The expected `facts.typical_experience` counts are populated 828, unknown 164 and not_researched 24.
- Mention in the receipt that the field now mixes O*NET survey values and BLS assignments.

## Held list

`held.json` has 188 unique records:

- 140 are O*NET-specific child codes (not `.00`). The reason given is that BLS assigns at SOC level and a parent value is not inherited.
- 48 are `.00` codes with no exact 6-digit row in Table 5.4:
  - 19 are military 55-xxxx codes. BLS Employment Projections has no rows for them.
  - 15 sit under BLS broad rows: 13-1020, 13-2020, 29-2010, 31-1120, 39-7010, 47-4090 and 51-2090. Inheriting a broad row would be a scope judgment, so holding them is right.
  - 14 have no matching row at any level, for example 11-1031 Legislators, 21-1011, 21-1014, 25-2055, 25-2056, 25-9042/9043/9049, 51-2022/2023 and 53-1042/1043/1044/1049.

My script checked all 188, not just a sample:

- Each held code matches its record's classification.
- Every child-code hold is really a non-`.00` code.
- No `.00` hold has an exact BLS row.
- No held record is already populated.
- Held statuses are `unknown` 164 and `not_researched` 24.

### Spot-check

I sampled 12 held items at random (seed 24) and checked each against its record and my extract. Every hold reason was correct, and every target field is still null.

| record_id | O*NET code | Status | Hold reason | BLS 6-digit row |
|---|---|---|---|---|
| armored-assault-vehicle-crew-members | 55-3013.00 | not_researched | no exact row | none (military, no EP row) |
| special-education-teachers-elementary-school | 25-2056.00 | unknown | no exact row | none (BLS has 25-2052 "Special education teachers, kindergarten and elementary school", a different code) |
| weatherization-installers-and-technicians | 47-4099.03 | unknown | O*NET child code | none for 47-4099 (only the broad 47-4090 row) |
| document-management-specialists | 15-1299.03 | unknown | O*NET child code | 15-1299 Computer occupations, all other = None (not inherited, correct) |
| clinical-data-managers | 15-2051.02 | unknown | O*NET child code | 15-2051 Data scientists = None (not inherited) |
| data-warehousing-specialists | 15-1243.01 | unknown | O*NET child code | 15-1243 Database architects = Less than 5 years (not inherited) |
| digital-forensics-analysts | 15-1299.06 | unknown | O*NET child code | 15-1299 Computer occupations, all other = None (not inherited) |
| video-game-designers | 15-1255.01 | unknown | O*NET child code | 15-1255 Web and digital interface designers = None (not inherited) |
| armored-assault-vehicle-officers | 55-1013.00 | not_researched | no exact row | none (military) |
| infantry-officers | 55-1016.00 | not_researched | no exact row | none (military) |
| purchasing-agents-except-wholesale-retail-and-farm-products | 13-1023.00 | unknown | no exact row | none exact; broad row 13-1020 "Buyers and purchasing agents" not inherited, correct |
| air-crew-members | 55-3011.00 | not_researched | no exact row | none (military) |
