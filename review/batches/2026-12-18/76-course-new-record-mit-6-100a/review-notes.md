# New course record mit-6-100a review notes (batch 76), 2026-12-18

## Summary

I accepted the one line. It creates `mit-6-100a` (MIT 6.100A Introduction to Computer Science Programming in Python) from the course template.

- The ID is unused.
- The credit sum (2 + 0 + 4 = 6) follows the existing records' convention.
- Every value matches the catalog entry, and nothing overclaims.

Apply this before 76b, which refers to it. I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed nothing else.

## Fetch

https://catalog.mit.edu/subjects/6/, HTTP 200 at 09:47:25 UTC, sha256 `c50bee9db780b663…`, the same as the proposal. The entry reads "6.100A Introduction to Computer Science Programming in Python", "Prereq: None", "U (Fall)", "2-0-4 units". It has a description paragraph and one instructor.

## Checks

- **The ID is unused.**
  - No `dataset/records/courses/mit-6-100a/` exists.
  - No record has that ID.
  - "6.100A" appears nowhere under `dataset/`.
  - The template is `dataset/templates/course.json` (schema 0.2.0-public, visibility public), the one the existing records use.
- **Why create it.** mit-6-1903's entry says "Prereq: 6.100A", and batch 76b needs a target.
- **display_name and course_code** match the entry title and number, in the existing "MIT <code> <title>" form.
- **credits: 6 MIT units.** 2-0-4 sums to 6. Each of the six existing MIT course records gives a total equal to its catalog triple:

  | Subject | Catalog triple | Record total |
  |---|---|---|
  | 6.1903 | 2-2-2 | 6 |
  | 6.1010 | 2-4-6 | 12 |
  | 6.1200 | 5-0-7 | 12 |
  | 6.1210 | 5-0-7 | 12 |
  | 6.1910 | 4-0-8 | 12 |
  | 6.1020 | 3-0-12 | 15 |

  The sum is the established convention, not an overclaim. The 6-3 degree chart (fetched 09:49:12 UTC) lists 6.100A only inside paired options, so it gives no separate total to compare.
- **description** is faithful and adds nothing.
  - The catalog: an introduction to computer science and programming, with topics that include Python, simple algorithms and data structures, and object-oriented programming.
  - The longest run of words shared with the catalog is 4, "computer science and programming".
- **catalog_url** is the Course 6 listing, as for mit-6-1020.
- **offered_by mit:** the target `mit` exists.
- **No overclaim.** Prerequisites, delivery mode, syllabus, catalog version and capability claims stay `not_researched`. The record says nothing about terms or instructors.

## Small notes for the applier

- `new_record` mode leaves `as_of` and `verification` null on `facts.catalog_url`, where mit-6-1020 has 2026-12-18. This is harmless; fill it later if wanted.
- Optional: the locator also quotes "Prereq: None" and "U (Fall)", which no field uses. Every field will carry the same single locator. If you want the credit sum visible in the evidence, this override would do: `Entry "6.100A Introduction to Computer Science Programming in Python": title, "2-0-4 units" (6 units in all) and its description paragraph`. It is not required.
