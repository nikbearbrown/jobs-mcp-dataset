# Review notes: batch 10, occupation `facts.typical_entry_education`

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working files. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order.

## Result

| Verdict | Count |
|---|---|
| accepted | 495 |
| needs_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

I accepted all 495 lines. Every BLS value, code and title was confirmed in the live BLS page. This review changed no dataset records.

## Source as reopened

- URL: https://www.bls.gov/emp/tables/education-and-training-by-occupation.htm, opened in the built-in browser in a tab I created for this review.
- Table caption: "Table 5.4 Education and training assignments by detailed occupation, 2025".
- Page "Last modified date: September 1, 2026".
- The page has one table. Its column headers are: 2025 National Employment Matrix title, 2025 National Employment Matrix code, Typical education needed for entry, Work experience in a related occupation, Typical on-the-job training needed to attain competency in the occupation, and Related Occupational Outlook Handbook (OOH) content.
- Body rows: 831, each with 6 cells. There are no duplicate codes, and every code has the `NN-NNNN` form.
- The "Typical education needed for entry" column has 8 distinct values, all ASCII with straight apostrophes:
  - Bachelor's degree: 177
  - High school diploma or equivalent: 326
  - No formal educational credential: 109
  - Doctoral or professional degree: 73
  - Postsecondary nondegree award: 51
  - Associate's degree: 48
  - Master's degree: 40
  - Some college, no degree: 7
- Rights: the BLS copyright page (https://www.bls.gov/opub/copyright-information.htm, read the same day) says everything BLS publishes is in the public domain, except previously copyrighted photographs and illustrations, and asks that BLS be cited. The batch uses only category labels, so the proposals' `reuse_basis` is correct.

## How rows were extracted and checked

1. I wrote my own in-page JavaScript. It reads `table tbody tr`, taking the title from `th`, the code from cell 2 and the typical education from cell 3. It turns each row into a compact line: code, a one-letter category, then the title. In-page SHA-256 of the 831 lines: `3bad3522453f3aa81b19d27652869b7710995e2c237e401e6cea93ecaa5e331f`.
2. I copied the rows out in three chunks. Each chunk's SHA-256 matched the hash computed in the page, and so did the whole file. The extract is saved at `<scratch>/reviewer-10/bls_table54_2025_extract.json`. That is a scratch folder and is not part of the repository.
3. I checked each proposal line with a local script. The checks:
   - The locator's format, code and category.
   - The category quoted in `proposed_value`, compared with the BLS row character for character.
   - The full sentence, which must match the fixed template exactly. This guards against overclaiming.
   - The record's `entity_id` and `record_type`, and that `facts.classification.value` is `O*NET-SOC` with code `<code>.00`.
   - That the record's `value_status` still equals `current_status` and the value is still null.
   - Title identity, using a normalized comparison: case, punctuation, "and" and a trailing plural "s" are ignored.
   - Duplicates within the batch, and whether the record changed between `base_commit` `dfd736e` and HEAD `1def6ef`.
4. As a second, independent check, I sent all 495 code and category pairs back into the live page and compared them with the table cells directly. All 495 matched.

## Findings

- **Values:** 495 of 495 categories match BLS exactly, in both `proposed_value` and `locator`.
- **Identity:** all 495 records carry O*NET-SOC `<code>.00`.
  - All 495 O*NET display names match the BLS titles after normalization.
  - No line needed a scope judgment for a title mismatch.
  - No proposal uses a BLS aggregate code, such as 13-1020, 29-2010, 31-1120 or 47-4090.
- **No overwrite:** in all 495 target records the field is still null.
  - Status is `unknown` in 288 records and `not_researched` in 207, matching each line's `current_status`.
  - The only commit after the base, `1def6ef`, adds 115 new role records under occupation folders. It changes none of the 495 target `record.json` files.
- **Sentence:** every line uses the same sentence. It says the value is a BLS Employment Projections assignment and "not an individual hiring requirement". It does not overclaim.
- **Child occupations:** 56 lines note that O*NET has more specific child codes under the same SOC code.
  - All 56 target the SOC-level `.00` record.
  - The sentence says nothing about the children, and none of the child-coded records are in the proposals.
- **Duplicates:** there are none.
- **Coverage:** the 495 proposals plus the 114 held items make 609. That equals every occupation record whose field is `unknown` (351) or `not_researched` (258). Every such record is either proposed or held.

### Notes for whoever applies the batch

- `dataset/sources.json` has no entry yet for BLS Employment Projections Table 5.4. Add one, with the URL above, checked_on 2026-12-18, the September 1, 2026 last-modified date and a public-domain reuse note, before writing evidence `source_id`s.
- All 407 populated values of this field cite `onet-31`, the O*NET education survey with a strict majority. These 495 will cite BLS assignments, so the field will hold two kinds of evidence. Each value's sentence names its source, so readers can tell them apart. Mention this in the receipt.

## Held list spot-check

I sampled 10 of the 114 held items at random (seed 18) and checked each against the record and my extract. Every hold reason was correct.

| record_id | O*NET code | Hold reason | Matching BLS 6-digit row |
|---|---|---|---|
| digital-forensics-analysts | 15-1299.06 | O*NET child code | 15-1299 Computer occupations, all other (not inherited, correct) |
| business-continuity-planners | 13-1199.04 | O*NET child code | 13-1199 Business operations specialists, all other (not inherited) |
| biomass-plant-technicians | 51-8013.03 | O*NET child code | 51-8013 Power plant operators (not inherited) |
| orthoptists | 29-1299.02 | O*NET child code | 29-1299 Healthcare diagnosing or treating practitioners, all other (not inherited) |
| nuclear-monitoring-technicians | 19-4051.02 | O*NET child code | 19-4051 Nuclear technicians (not inherited) |
| robotics-engineers | 17-2199.08 | O*NET child code | 17-2199 Engineers, all other (not inherited) |
| computer-systems-engineers-architects | 15-1299.08 | O*NET child code | 15-1299 Computer occupations, all other (not inherited) |
| medical-and-clinical-laboratory-technicians | 29-2012.00 | no exact code | absent; BLS publishes only aggregate 29-2010 |
| construction-and-related-workers-all-other | 47-4099.00 | no exact code | absent; BLS publishes only aggregate 47-4090 |
| histology-technicians | 29-2012.01 | O*NET child code | parent 29-2012 is also absent from Table 5.4 |

I also ran an automated pass over all 114 held items. The results:

- All 72 "O*NET-specific code" holds have non-`.00` codes.
- None of the 42 "no exact code" holds has an exact 6-digit match in Table 5.4.
- No held record also appears in the proposals.
