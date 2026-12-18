# Degree program CIP code review notes (batch 54), 2026-12-18

## Summary

I accepted the single line. It sets `facts.cip_code` to `"11.0701"` on `mit-computer-science-and-engineering` (MIT Course 6-3).

- **The source supports the value.** The MIT International Students Office (ISO) list gives CIP code 110701 for the undergraduate Course 6, option 3 program, "Computer Science and Engineering (Course 6-3)".
- **The code is right.** NCES CIP 2020 defines 11.0701 as "Computer Science." The code did not change from CIP 2010, and NCES writes six-digit codes as `##.####`.
- **The record is the right one, and the field is empty.** The program is Course 6-3, offered by MIT, and awards a Bachelor of Science. `cip_code` is still null.
- **The new source is not yet registered.**
- **The authority is acceptable.** The ISO list is an official MIT publication that maps MIT's own programs to CIP codes. A Registrar or Institutional Research mapping would be stronger, but I did not find one. IPEDS supports the code but cannot name the program.

I am a separate reviewer. I did not open the proposer's folders. I wrote only `verdicts.jsonl` and this note. I did not change records, sources, receipts, scripts or git state. Checks ran from 01:51 to 01:56 EST (06:51 to 06:56 UTC) on 2026-12-18.

| Lines | Accepted | Needs more evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 |

## Fetches

Times are UTC on 2026-12-18. Command-line fetches used a generic browser User-Agent with no contact details.

| What | URL | How | Status | Time | Bytes | sha256 |
|---|---|---|---|---|---|---|
| ISO PDF | https://iso.mit.edu/wp-content/uploads/2026/07/2026_0626_MIT_CIP_Code_STEM-OPT-Eligible.pdf | Built-in browser, my own new tab; bytes re-read in-page | 200, `application/pdf` | 06:51:56 (server `Date`) | 197,262 | `5f6c3a44086eb88627d954c033b39b05d4ce908ea693731b4e504e5722eca075` |
| Same PDF | same | `curl` | 403, "Just a moment..." challenge page | 06:53:51 | 5,486 | not the PDF |
| ISO STEM OPT page | https://iso.mit.edu/employment/f-1-stem-optional-practical-training-stem-opt-extension/ | In-page fetch in the same tab | 200; Last-Modified 2026-12-11 | 06:52 | n/a | n/a |
| ISO 24-month STEM OPT page | https://iso.mit.edu/employment/f-1-stem-optional-practical-training-stem-opt-extension/f-1-24-month-stem-optional-practical-training-stem-opt-extension/ | In-page fetch in the same tab | 200; Last-Modified 2026-12-14 | 06:52 | n/a | n/a |
| NCES CIP 2020 file | https://nces.ed.gov/ipeds/cipcode/Files/CIPCode2020.csv | `curl` | 200 | 06:53:52 | 1,099,448 | `6cf0882c1f5beb94981d0a1a72285ab5cf633759f45433fb909afbfb6d6b2657` |
| NCES CIP 2020 detail, 11.0701 | https://nces.ed.gov/ipeds/cipcode/cipdetail.aspx?y=56&cipid=90386 | `curl` | 200 | 06:54:18 | 34,110 | `329c922203bc17ed8bbda9e645938bf9eb9d89548f99d92e89a2f908909c5f74` |
| College Navigator, MIT | https://nces.ed.gov/collegenavigator/?id=166683 | `curl` | 200 | 06:54:29 | 136,390 | `97bfd7c9998765f1665d28883ac3055ac3c08af313d8edbb5dd2d9c7683746b7` |

About the PDF fetches:

- I did not retry or work around the 403. It is a bot-challenge page.
- The PDF loaded normally in the built-in browser. There I fetched the same URL from within the page to hash the bytes and read the PDF's text.
- I could not get the bytes onto local disk without a browser download, so I did not use PyMuPDF. Instead I parsed the bytes in the page: I inflated the 12 page content streams and read their text-drawing operators.
- I also checked the row visually in a screenshot of page 1.
- I closed the tab and reset the viewport when done.

## Checks

1. **Document and row.**
   - **Title and date.** The heading reads "MIT Academic Programs - STEM OPT Eligible (as of June 26, 2026)". The PDF has 12 pages; its metadata CreationDate is 2026-07-06 and the server's Last-Modified is 2026-09-01. Size, hash and page count match the proposal's `release_or_version`, whose hash prefix is `5f6c3a44086eb886`.
   - **Layout.** Pages 1 to 6 hold the columns Level, Course, Option, CIP Code and Long Title: 247 data rows, 73 U and 174 G. Pages 7 to 12 hold the overflow columns School and Ultimate Degree for the same 247 rows, at the same vertical positions.
   - **The row.** The last row of page 1 reads `U | 6 | 3 | 110701 | Computer Science and Engineering (Course 6-3)`. It is the only row with Course 6 and Option 3.
   - **Overflow columns for the row.** The matching row on page 7, at the same y = 69.9, reads `Engineering | SB`.
   - **Other uses of 110701.** One other row has 110701: `U | 6 | 3A | 110701 | Computer Science and Engineering (Course 6-3A)` at the top of page 2. The proposal's `ambiguity` already notes it.
   - **Locator.** The proposal locator is accurate, and `checked_locator` repeats it.
2. **CIP code.**
   - In `CIPCode2020.csv`, the 11.0701 row has title "Computer Science.", action "No substantive changes", and text change "no". The NCES detail page for 11.0701 agrees ("Action: No Substantive Changes"), and its 2010 crosswalk maps 11.0701 to 11.0701.
   - So the PDF not naming a CIP edition does not matter: the code means the same in CIP 2010 and CIP 2020.
   - NCES gives the six-digit format as `##.####`. Turning `110701` into `11.0701` only inserts the period, so the value is right.
   - The PDF keeps leading zeros elsewhere (for example `040201`), so its codes are six-digit CIP codes without punctuation.
3. **Record identity.**
   - In the record, `program_code` is `6-3`, `offered_by` is `mit` and `awards` is `bachelor-of-science`.
   - Both targets exist: `mit` is the Massachusetts Institute of Technology organization record, and `bachelor-of-science` is the Bachelor of Science degree record.
   - The record's own description calls it an MIT undergraduate program.
   - The ISO row's level is U (undergraduate), and its Ultimate Degree is SB. SB is MIT's abbreviation for the Bachelor of Science.
   - This is the only degree_program record in the dataset.
4. **Current state.** `facts.cip_code.value` is null, `evidence` is empty and `review_status` is null. `value_status["facts.cip_code"]` is `not_researched`. This matches the proposal's `current_value` and `current_status`. The record is identical at base `55fe52a`, at the current HEAD `871f073` and in the working tree. Four commits from other batches landed in between, and none touched this record.
5. **Source registry.**
   - No entry in `dataset/sources.json` (493 entries at HEAD) uses this URL or any `iso.mit.edu` URL. The ID `mit-iso-cip-stem-opt-2026-06` is unused and matches the source-ID pattern.
   - No other pending batch file mentions `iso.mit.edu`.
   - The `new-sources.json` entry has the same keys as existing entries. Its title matches the PDF heading.
   - `scripts/check_proposals.py` passes the line.

## Authority

I judge the ISO list acceptable for this field. Five points support that:

- **Official MIT source.** It is published by an MIT office on an MIT domain, about MIT's own programs. ISO's STEM OPT Extension page links to it as "A list of MIT academic degree programs eligible for STEM OPT Extension".
- **The code MIT uses with the government.** ISO's 24-month STEM OPT page tells students to check the CIP code in the "Program of Study" box on their MIT Form I-20. That makes this list MIT's own program-to-CIP mapping as reported for immigration (SEVIS).
- **IPEDS supports it but cannot replace it.** IPEDS Completions report CIP codes and award levels, not MIT course numbers. College Navigator's 2024–25 completions for MIT (first majors) show 323 bachelor's degrees in "Computer Science", the CIP title of 11.0701. That fits the ISO mapping but could not identify Course 6-3 on its own. Artificial Intelligence shows 85 bachelor's, which fits Course 6-4 being coded 11.0102 in the same list.
- **What would be stronger.** A Registrar or Institutional Research table mapping MIT course numbers to the CIP codes used for IPEDS would be the canonical source. I did not look for one beyond the sources above, and I found none to compare.
- **What the value claims.** The value is the CIP code MIT assigns to the program. It does not claim that the program meets a CIP definition. A future pass could add a Registrar or IR source as second evidence.

**Quality notes on the document.** These do not affect the 6-3 row:

- Seven undergraduate Course 21 rows carry the placeholder code `123456` with no title.
- Many rows are highlighted yellow, including the 6-3 row, and there is no legend.

So the list is an operational extract, not a curated reference. The cited row itself is complete and agrees with NCES.

**Rights.** The PDF has no licence statement. The proposal takes only a factual code and a short program title, and the new source's `reuse` line limits use to program-to-CIP-code facts. That is fine.

## For the applier

1. **Register the source.** Pass `new-sources.json`. If the date is wanted in the evidence, the source date is 2026-06-26 (the document's "as of" date); I read it on 2026-12-18.
2. **Keep the value as written.** Use `"11.0701"`, with the period. Do not store `110701`.
3. **Consider naming the edition** in the evidence or a later note: NCES CIP 2020 (same code in 2010). The value string does not carry it.
4. **Recheck before writing.** Confirm `cip_code` is still null and `not_researched` when applying. HEAD has moved since `55fe52a`.
5. **Optional.** `source_type` is `primary_source`, the same as the MIT catalog sources. `official_organization_page` would also fit an MIT office's document. Either is acceptable.
