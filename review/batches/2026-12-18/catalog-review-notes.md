# Catalog review notes, 2026-12-18

Independent reviewer pass over batches 14 to 19 (course, certificate and degree-program catalog fields). I did not write these proposals. I reopened every page myself on 2026-12-18 at about 00:45 EST (05:45 UTC). I wrote only the `verdicts.jsonl` file in each batch folder and this note. I did not edit records, sources or git state, and I did not read the proposer's scratch files.

## Result

| Batch | Record | Field | Verdict |
|---|---|---|---|
| 14-course-catalog-url | mit-6-1020 | facts.catalog_url | accepted |
| 15-course-new-record | mit-6-1010 (new) | display_name, facts.course_code, facts.credits, relations offered_by mit | accepted |
| 16-course-prerequisites | mit-6-1020 | facts.prerequisites = ["mit-6-1010"] | accepted, apply only after batch 15 |
| 17-certificate-catalog-url | northeastern-data-analytics-engineering | facts.catalog_url | accepted |
| 18-certificate-catalog-version | northeastern-data-analytics-engineering | facts.catalog_version = "2026-2027 Edition" | accepted |
| 19-degree-program-catalog-url | mit-computer-science-and-engineering | facts.catalog_url | accepted |

6 lines, 6 accepted. No conflicts, rejections or duplicates.

## Baseline checks

- All six lines pin `base_commit` 1def6ef2cf5bacb7b7dbd06b8511decd4e0cfc86, which is HEAD of `overnight/2026-12-18-dataset-batches`. The three target records and `dataset/sources.json` have no working-tree changes.
- For every existing target field, `value_status` is `not_researched`, matching each line's `current_status`. Nothing would be overwritten.
- One small mismatch: batch 16 states `current_value: null`, but the stored `facts.prerequisites.value` is the template default `[]`. The status still matches, so the target is not stale.
- `mit-6-1010` does not exist anywhere in `dataset/records` or elsewhere in the repo outside these two batch folders. No record IDs are duplicated across `dataset/records`. The `mit` and `northeastern-university` organization records exist.
- `python3 scripts/check_proposals.py` passes format checks for all six files. That check does not verify evidence.
- Every proposed value fits `dataset/record.schema.json`. The URLs match `^https?://`, `catalog_version` is a non-empty string, credits are a positive number with a unit, and prerequisite items are slug IDs.

## URLs opened

All pages were fetched with curl and a normal browser User-Agent. Copies are in `<scratch>/reviewer-1419/` (scratch, not committed).

| URL | Result | sha256 of copy |
|---|---|---|
| https://catalog.mit.edu/subjects/6/ | 200; title "Electrical Engineering and Computer Science (Course 6) \| MIT Course Catalog" | c50bee9db780b66371eac416735e9f1f5f84ce798afdc803a846b5714d40cb0b |
| https://catalog.mit.edu/degree-charts/computer-science-engineering-course-6-3/ | 200; title "Computer Science and Engineering (Course 6-3) \| MIT Course Catalog" | 5c5abcdcb1ed496bc8ad51689ce104a1e6ef860326b9f8429715c8dbd5621c07 |
| https://catalog.northeastern.edu/graduate/engineering/mechanical-industrial/data-analytics-engineering-graduate-certificate/ | 200; title "Data Analytics Engineering, Graduate Certificate (Boston) < Northeastern University Academic Catalog" | 4f030c096d6652736ebbf54fcf4b1ca419ba3f321a036a1c29f33b503534ae4e |
| https://catalog.mit.edu/search/?P=6.1020 | 200; "Search Results" page with only the 6.1020 entry (cross-check only) | not kept as evidence |

Reuse: only identifiers, codes, unit counts, edition labels and URLs are used. No catalog description text goes into the records.

## Per-line findings

**14, mit-6-1020 catalog_url: accepted.**
- The Course 6 listing is MIT's official catalog location for the subject. Its entry block reads 6.1020 Software Construction, U (Spring), 3-0-12 units. That totals 15 units, which agrees with the record's existing credits.
- The page has no per-subject anchor, and MIT publishes no separate catalog page per subject. The catalog's own subject links go to a search URL (`/search/?P=6.1020`). That is a search-results page, so I would not prefer it as a stable `catalog_url`.
- The proposer's ambiguity note is correct: this URL is shared by every Course 6 subject. It is still a fair `catalog_url`, because it is the catalog page that holds the entry.

**15, new course mit-6-1010: accepted.**
- On the 6-3 degree chart, the Departmental Requirements table lists 6.1010 Fundamentals of Programming at 12 units. It also says 6.1010 satisfies the Institute Laboratory Requirement (12 units).
- The Course 6 listing confirms the same code and title. It gives 2-4-6 units, which totals 12, and offers the subject U (Fall, Spring).
- The 12 units come from the degree chart. That is the same source and pattern as 6.1020's 15 units, so `{12, "MIT units"}` is consistent.
- The ID `mit-6-1010` follows the `mit-6-1020` convention. The display name follows the "MIT <code> <title>" pattern. `offered_by mit` is supported by both MIT catalog pages.
- Notes for the applier:
  - The proposal cites only the degree chart (source `mit-six-three`). The existing 6.1020 record cites `mit-subject-six` for its name and code. Adding `mit-subject-six`, at entry "6.1010 Fundamentals of Programming", as a second evidence item for display_name and course_code would match that pattern.
  - `description` stays null and `not_researched`.
  - The line bundles `credits` with the identity fields. I accepted it because I checked each value myself.

**16, mit-6-1020 prerequisites: accepted, after batch 15.**
- The entry's prerequisite line names 6.1010 only. There is no co-requisite and no alternative. The search-results page shows the same.
- The proposer did not miss a second prerequisite.
- The value is valid only once `mit-6-1010` exists. The apply script's reference check enforces that order.

**17, Northeastern certificate catalog_url: accepted.**
- The h1 reads "Data Analytics Engineering, Graduate Certificate (Boston)". The page's meta keywords include the Boston campus code. This is the same URL as the record's existing source `neu-analytics-certificate`.
- The page's "Campus Locations" block lists every Northeastern campus. It is a site-wide link list, not evidence that this certificate is offered at those campuses.

**18, Northeastern certificate catalog_version: accepted.**
- The sidebar edition heading reads "2026-2027 Edition", and the masthead reads "Academic Catalog 2026-2027".
- The edition label belongs to the whole Academic Catalog, which includes this page. The catalog keeps an archive of past editions (`/archive/`).
- The `catalog_url` is the live, unversioned path, so it will roll to the next edition. `catalog_version` with its `as_of` date records which edition was checked.

**19, MIT 6-3 degree program catalog_url: accepted.**
- The h1 reads "Computer Science and Engineering (Course 6-3)" and the h2 reads "Bachelor of Science in Computer Science and Engineering". Both match the record's display name, its `awards bachelor-of-science` relation and its existing `mit-six-three` source.

## Missed or follow-up items (leads, not accepted values)

1. **Degree program link to 6.1010.** `mit-computer-science-and-engineering` has `includes_course mit-6-1020` but not `mit-6-1010`, although the degree chart lists 6.1010 as a departmental requirement. This could be a follow-up relation batch once batch 15 is applied.
2. **6.1010's own prerequisites cannot be stored as a flat list.** They are 6.1000, or 6.100A together with either 6.100B or 16.C20[J]. A flat list of IDs cannot hold the or/and logic, and none of those subjects is a record. Route this to the review queue as a schema gap rather than proposing a flattened list.
3. **MIT catalog edition.** Both MIT pages load 2026-27 bulletin logo images, but I found no visible text edition label on either page. A future `catalog_version` batch for MIT records needs a visible edition statement, for example from the catalog's "About the Bulletin" page. Do not use the image filename.
4. **Northeastern certificate program code.** The page metadata carries a program code (CERTG-DAAE). This is only a lead for `external_ids`, and it needs a visible on-page or registrar source before anyone proposes it.
