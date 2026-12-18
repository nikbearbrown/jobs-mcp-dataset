# mit-6-1200 alias review notes (batch 77), 2026-12-18

## Summary

I accepted the one line. It appends the alias "MIT 18.062 Mathematics for Computer Science", kind `alternate_title`, to mit-6-1200, and the kind is right. The new source `mit-subject-eighteen` is unregistered, and its entry is sound.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note.

## Fetch

https://catalog.mit.edu/subjects/18/: HTTP 200 at 09:47:26 UTC, no redirect, sha256 `42df6581470bb05309950926f8527baf0052144e1cf338837d45c1ec1f28f68f`, the same as the proposal. The page title is "Mathematics (Course 18) | MIT Course Catalog".

## Checks

- **The entry.** "18.062[J] Mathematics for Computer Science" reads "Same subject as 6.1200J".
  - It has the same prerequisite, terms, units (5-0-7) and instructors as 6.1200.
  - It says "See description under subject 6.1200J."
  - The Course 6 page has the reverse link: 6.1200[J] is "Same subject as 18.062[J]".
  - The locator quotes the page exactly.
- **The kind: `alternate_title` is right.** The schema allows `common_name`, `trade_name`, `former_name`, `alternate_title` and `search_variant`.
  - The same subject under a second official number and title is another official designation. That matches how the dataset uses `alternate_title` for O*NET occupation titles (212 aliases).
  - `search_variant` is used for spelling variants such as "M.I.T.". "18.062" is not a spelling variant.
- **The name** follows the display_name pattern ("MIT 6.1200 Mathematics for Computer Science") and drops the [J] marker, as the display name does.
- **State.** `aliases` is `[]` and `not_researched` at HEAD `5a18526`, which is the base.
- **The source.**
  - `mit-subject-eighteen` is unused, and https://catalog.mit.edu/subjects/18/ is unregistered. The only catalog.mit.edu entries are mit-subject-six, mit-six-three and mit-eecs.
  - Its type, `primary_source`, matches mit-subject-six.
  - Its reuse line, "Subject numbers, titles and cross-listing statements only; no description text", fits.
  - The Course 6 page's "Same subject as 18.062[J]" would also have supported the alias without a new source. Citing the Course 18 entry is the stronger choice, since that page carries the 18.062 number and title.
