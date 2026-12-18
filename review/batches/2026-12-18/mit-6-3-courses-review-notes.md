# MIT 6-3 course review notes, 2026-12-18

Independent reviewer pass over batches 28 and 29. I did not write these proposals or read the proposer's scratch files. I reopened every cited page myself. I wrote only the two `verdicts.jsonl` files and this note. I changed no records, sources, receipts, scripts, git state or branches.

## Result

All 9 lines are accepted. Apply batch 28 before batch 29.

| Batch | Line | Verdict |
|---|---|---|
| 28-course-new-records-mit-6-3 | new course mit-6-1200 (6.1200[J] Mathematics for Computer Science, 12 MIT units) | accepted |
| 28-course-new-records-mit-6-3 | new course mit-6-1210 (6.1210 Introduction to Algorithms, 12) | accepted |
| 28-course-new-records-mit-6-3 | new course mit-6-1903 (6.1903 Introduction to Low-level Programming in C and Assembly, 6) | accepted |
| 28-course-new-records-mit-6-3 | new course mit-6-1910 (6.1910 Computation Structures, 12) | accepted |
| 29-degree-program-includes-course | mit-computer-science-and-engineering includes_course mit-6-1010 | accepted |
| 29-degree-program-includes-course | includes_course mit-6-1200 | accepted, after batch 28 |
| 29-degree-program-includes-course | includes_course mit-6-1210 | accepted, after batch 28 |
| 29-degree-program-includes-course | includes_course mit-6-1903 | accepted, after batch 28 |
| 29-degree-program-includes-course | includes_course mit-6-1910 | accepted, after batch 28 |

No conflicts, rejections or duplicates.

## Notes for the applier

- **Order.** Run batch 28 (`--mode new_record`) first, then batch 29 (`--mode append`). In a scratch copy, running batch 29 first stopped with `bad reference: mit-6-1200`. Running 28 then 29 applied all 9 lines. After that, `regenerate_indexes.py --snapshot-date 2026-12-18` and `check_public_dataset.py` passed: 2,677 records, JSONL matches.
- **Do not use `--hold` or `--locator-override` on batch 29.** Both are keyed by `record_id`, and all five batch 29 lines share `mit-computer-science-and-engineering`. One override would put the same locator on all five relations, and one hold would hold all five. The proposer's per-line locators are accurate as written.
- **Base commit has moved.** All lines pin `cab77a1`. During this review HEAD moved to `d2781c1`, which sets lab host organizations and adds sources. Between those commits, the target records, the course template and the `mit-six-three` source entry are unchanged. The chart URL still matches exactly one registry entry (`mit-six-three`). The script change in `d2781c1` only adds `--locator-override`.
- **Small mismatch in batch 29.** Every line states `current_value: null`, but the stored relations list already has 3 items. The status that the script checks, `populated`, matches the record. Append mode does not read `current_value`, so nothing is stale. Batch 16 had the same kind of mismatch.
- **Evidence.** As with mit-6-1010, each new course cites only the degree chart (`mit-six-three`). The mit-6-1020 record cites `mit-subject-six` for its name and code. A second evidence item from `mit-subject-six` would match that pattern. The apply script takes one source per line, so this would be a later edit, not a hold.

## Method

1. I read the proposals, batches 14 to 16 with their verdicts, `catalog-review-notes.md`, `dataset/templates/course.json`, the records mit-6-1010, mit-6-1020 and mit-computer-science-and-engineering, and the `mit-six-three` and `mit-subject-six` entries in `dataset/sources.json`.
2. I fetched the degree chart and the Course 6 and Course 18 subject listings with curl and a generic browser User-Agent. I parsed them with `python3 -I`, using scripts kept outside the download folder.
3. **Degree chart.** I dumped every table row, keeping its CSS class and indentation, and read the raw HTML of the Departmental Program block.
   - Select-group options are indented (`margin-left: 20px`) and have no unit cell.
   - Alternatives are separate rows with class `orclass` and the text "or".
   - A required subject has its own non-indented row and its own unit count, with no `orclass` row after it.
4. **Subject listings.** I extracted the courseblock entry for each subject number. This gave the heading, joint-subject line, prerequisite line and lecture-lab-prep hours.
5. **Repo checks.**
   - I searched the whole working tree for the four new IDs and the subject numbers. They appear only in these two proposal files.
   - I collected every `entity_id` and `organization_id` under `dataset/records`. None of the new IDs exists, `mit` exists at `dataset/records/organizations/universities/mit/record.json`, and mit-6-1010 exists.
   - I listed every `includes_course` relation in the dataset. There is only one: mit-computer-science-and-engineering to mit-6-1020.
   - The record's `value_status.relations` is `populated`, equal to `current_status` on every batch 29 line.
6. `scripts/check_proposals.py` passes format checks for both files. That check does not verify evidence.
7. I dry-ran the apply script in a scratch copy of the repo, as described in "Notes for the applier".

## Pages fetched

Fetched 2026-12-18 at 06:09 UTC (01:09 EST). Copies are in `<scratch>/reviewer-2829/pages/` (scratch, not committed).

| URL | HTTP | Bytes | sha256 of copy |
|---|---|---|---|
| https://catalog.mit.edu/degree-charts/computer-science-engineering-course-6-3/ | 200 | 80,453 | 5c5abcdcb1ed496bc8ad51689ce104a1e6ef860326b9f8429715c8dbd5621c07 |
| https://catalog.mit.edu/subjects/6/ | 200 | 681,676 | c50bee9db780b66371eac416735e9f1f5f84ce798afdc803a846b5714d40cb0b |
| https://catalog.mit.edu/subjects/18/ | 200 | 326,055 | 42df6581470bb05309950926f8527baf0052144e1cf338837d45c1ec1f28f68f |

The chart and Course 6 copies are byte-identical to the copies used in `catalog-review-notes.md`, by sha256. The pages had not changed since that review.

Reuse: these notes and records use only subject numbers, titles, unit counts and URLs. No catalog description text is used.

## Per-line findings

| Subject | Chart row (Computer Science Requirements) | Course 6 listing | Required? |
|---|---|---|---|
| 6.1010 | Fundamentals of Programming, 12 | 2-4-6 = 12 | Yes. Own row, after the indented "Select 12 units" options. |
| 6.1200[J] | Mathematics for Computer Science, 12 | 5-0-7 = 12; Same subject as 18.062[J] | Yes. Own row, no "or". |
| 6.1210 | Introduction to Algorithms, 12 | 5-0-7 = 12 | Yes. Own row, no "or". |
| 6.1903 | Introduction to Low-level Programming in C and Assembly, 6 | 2-2-2 = 6 | Yes. Own row, no "or". |
| 6.1910 | Computation Structures, 12 | 4-0-8 = 12 | Yes. Own row. The next row starts a separate "Select one" group. |

**Unit total check.** The section adds up only if these rows are separate required subjects:

- 12 (intro select) + 12 (6.1010) + 15 (6.1020) + 12 (6.1200) + 12 (6.1210) + 12 (6.1400 or 6.1220) + 12 (6.1800 or 6.1810 or 6.5831) + 6 (6.1903) + 12 (6.1910) + 12 (probability or linear algebra select) = 117
- Electives: 24 + 24-30 + 12 = 60-66
- Total: 177-183, which equals the chart's "Units in Major" row.

**Joint subject 6.1200[J].**
- The Course 6 entry is headed 6.1200[J] and says Same subject as 18.062[J].
- The Course 18 entry is headed 18.062[J], with the same title, 5-0-7 units, and Same subject as 6.1200J.
- The chart lists the subject under 6.1200[J]. `course_code` "6.1200" keeps the number and drops the [J] joint-subject marker. The display name follows the "MIT <code> <title>" pattern of mit-6-1020.
- The proposer's ambiguity note is accurate.
- One record for the joint subject is correct. A separate 18.062 record would be a duplicate.

**IDs.** `mit-6-1200`, `mit-6-1210`, `mit-6-1903` and `mit-6-1910` follow the `mit-6-1020` convention, with the dot as a hyphen. They match the slug pattern and collide with nothing.

## Is includes_course for required subjects only a fair reading?

Yes.
- The schema's `includes_course` has no way to say required, elective or one-of-a-set.
- With required subjects only, every relation is true for every 6-3 graduate.
- The record's existing link, 6.1020, is also a required row.
- Linking choice-group subjects such as 6.1400[J], 6.1220[J], 6.1800, 6.1810 or 6.5831 would read as "always included", which the chart does not say.

One caveat for readers: the relation list is not the whole curriculum. It leaves out the alternative rows, the select groups, track electives and the GIRs.

## Leads (not proposals, not accepted values)

1. **6.1904 twin.**
   - The Course 6 listing has 6.1904 with the same title and 2-2-2 units as 6.1903. It is offered in the second half of spring and is not offered regularly.
   - The 6.1910 prerequisite line accepts 6.1903 or 6.1904.
   - The chart names only 6.1903. So includes_course mit-6-1903 follows the chart, but students may meet the requirement with 6.1904. This needs a department source before anything is recorded.
2. **18.062 as an alias or cross-listing for mit-6-1200.** Sources: the Course 18 entry and the joint-subject line in the Course 6 entry.
   - The chart's GIR table says 6.1200[J] counts toward REST only if taken under the joint number 18.062[J]. The number a student registers under matters for that requirement.
3. **Alternatives and select groups not linked.** None of these subjects has a record:
   - 6.1400[J] or 6.1220[J] (joint with 18.400[J] and 18.410[J])
   - 6.1800, 6.1810 or 6.5831
   - "Select 12 units": 6.1000; or 6.100A with 6.100B; or 6.100A with 16.C20[J]
   - "Select one": 6.3700, 6.3800, 18.05, 18.06 or 18.C06[J]
   - Linking them needs a qualifier the schema does not have, or a decision to use a looser meaning of includes_course.
4. **catalog_url for the four new courses.** Following batch 14, this would be https://catalog.mit.edu/subjects/6/. For mit-6-1200, the Course 18 page could be cited as well.
5. **Prerequisites for the new courses.**
   - 6.1903 has one prerequisite, 6.100A, which has no record.
   - 6.1200[J] requires Calculus I (GIR), which is not a subject record.
   - 6.1210 and 6.1910 have nested and/or logic, and 6.1910 also allows "permission of instructor". A flat ID list cannot hold these. Send them to the schema-gap queue, like 6.1010's prerequisites in `catalog-review-notes.md`.
6. **GIR credit facts on the chart.**
   - 6.1010 satisfies the Institute Laboratory Requirement.
   - 6.1910 and 6.1200[J] (as 18.062[J]) satisfy REST.
   - 6.1800 is marked CI-M.
   - The course template has no field for these, so they are only leads.

## Batch 32, course catalog_url (added after batches 28 and 29 were applied)

**Result:** all 5 lines accepted. The lines set `facts.catalog_url` to https://catalog.mit.edu/subjects/6/ on mit-6-1010, mit-6-1200, mit-6-1210, mit-6-1903 and mit-6-1910, cited to `mit-subject-six`. This follows batch 14 (mit-6-1020).

**Page.** I fetched https://catalog.mit.edu/subjects/6/ again on 2026-12-18 at 06:14 UTC with a generic browser User-Agent.
- Result: HTTP 200, 681,676 bytes, sha256 c50bee9db780b66371eac416735e9f1f5f84ce798afdc803a846b5714d40cb0b.
- This is byte-identical to the 06:09 UTC copy above.
- The copy is at `<scratch>/reviewer-2829/pages32/subjects6.html` (scratch, not committed).
- Title: "Electrical Engineering and Computer Science (Course 6) | MIT Course Catalog".

**Entries.** I parsed the 470 courseblocks with `python3 -I`. Each subject has exactly one block, and each matches the record's code, title and units:

| Subject | Units |
|---|---|
| 6.1010 Fundamentals of Programming | 2-4-6 |
| 6.1200[J] Mathematics for Computer Science, Same subject as 18.062[J] | 5-0-7 |
| 6.1210 Introduction to Algorithms | 5-0-7 |
| 6.1903 Introduction to Low-level Programming in C and Assembly | 2-2-2 |
| 6.1910 Computation Structures | 4-0-8 |

- The courseblocks carry no id or anchor. So, as in batch 14, the department listing is the catalog page that holds each entry.
- For 6.1200[J], the Course 18 entry for 18.062[J] refers back to 6.1200J for its description. Course 6 is therefore the right page for the joint subject.

**Target state.**
- HEAD is 0e88b6d, which is the lines' `base_commit`.
- `git diff 0e88b6d` shows no change in the five course records, `dataset/sources.json` or the apply script, working tree included.
- In all five records, `facts.catalog_url.value` is null with no evidence, and `value_status` is `not_researched`, as the lines state.
- The source URL matches exactly one registry entry, `mit-subject-six`.

**Checks run.**
- `check_proposals.py` passes format checks.
- I dry-ran `apply_reviewed_batch.py --mode set` in a scratch copy, then ran `regenerate_indexes.py` and `check_public_dataset.py`. All 5 lines applied and the dataset check passed: 2,677 records, JSONL matches. The result matches mit-6-1020: `as_of` 2026-12-18 and `review_status` source_checked.

**Notes.**
- The new locators read `Course 6 subject listing entry "..."`. The mit-6-1020 locator reads `Course 6 subject listing: entry "..."`, with a colon. This is cosmetic only.
- The page also has a 6.1904 block with the same title as 6.1903. The mit-6-1903 locator includes the number, so it is unambiguous.
