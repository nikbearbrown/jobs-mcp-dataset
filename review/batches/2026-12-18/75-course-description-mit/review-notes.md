# MIT course descriptions review notes (batch 75), 2026-12-18

## Summary

I accepted 4 of the 5 lines and rejected 1 for wording.

- **mit-6-1010 is rejected for wording only.** "Taught in Python" goes beyond the catalog, which lists Python basics as one of the topics. A replacement text is under "mit-6-1010" below; I have checked it against the catalog and would accept it if re-proposed exactly.
- **mit-6-1200, 6-1210, 6-1903 and 6-1910 are accepted.** Each is faithful and adds nothing the catalog does not say.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state.

| Lines | Accepted | Rejected (wording) | Needs evidence | Conflict | Duplicate |
|---|---|---|---|---|---|
| 5 | 4 | 1 | 0 | 0 | 0 |

## Fetch

| URL | Status | Time (UTC) | sha256 |
|---|---|---|---|
| https://catalog.mit.edu/subjects/6/ | 200, no redirect | 09:47:25 | `c50bee9db780b66371eac416735e9f1f5f84ce798afdc803a846b5714d40cb0b` (same as the proposal) |

I split the page on its `courseblock` entries and parsed it with `python3 -I`. For each proposal I compared the text with the entry's description paragraph. I also measured the longest run of words shared with the catalog, after dropping the template's closing sentence.

## Per line

- **mit-6-1010 (rejected, wording).**
  - What the catalog says:
    - the subject introduces fundamental concepts of programming;
    - it builds skill in applying basic methods from programming languages to abstract problems;
    - its topics include "programming and Python basics".
  - "Taught in Python" claims the language of instruction, which the entry does not state.
  - Replacement value: "An MIT subject on the basic concepts of programming and on applying them to abstract problems; Python basics are among its topics. This is a catalog entry, not a particular term section."
  - Longest shared run with the catalog: 3 words.
- **mit-6-1200 (accepted).** The catalog describes elementary discrete mathematics with a focus on mathematical tools and proof techniques useful in computer science. The paraphrase is faithful. Longest shared run: 3 words, "in computer science".
- **mit-6-1210 (accepted).** The catalog covers mathematical modeling of computational problems, plus common algorithms, algorithmic paradigms and data structures. The paraphrase is faithful, with "algorithm design approaches" for "algorithmic paradigms". Longest shared run: 3 words, "and data structures".
- **mit-6-1903 (accepted).** The catalog introduces C and assembly for students with a Python background, and its C study focuses on memory. The paraphrase applies "with a focus on memory" to the whole subject rather than to the C part. C is the larger part, so this is acceptable. Longest shared run: 3 words, "C and assembly".
- **mit-6-1910 (accepted).** The catalog opens with "an introduction to the design of digital systems and computer architecture".
  - The paraphrase repeats that noun phrase word for word (8 words). The phrase is the subject's two topic names, so I count it as subject terms, not prose.
  - Optional reword: "An MIT subject introducing digital system design and computer architecture."

## State and form

- At HEAD `5a18526`, which is the base, all five `description` fields are null with no evidence and are `not_researched`. The records are unchanged in the working tree.
- Each value follows mit-6-1020's form: "An MIT subject …" plus "This is a catalog entry, not a particular term section."
- Each locator ("Entry "…": the description paragraph after the units line") is accurate. The entry titles, including "6.1200[J]", match the page.
- The source is mit-subject-six, whose reuse line is "Paraphrased factual summary only; no original page text or media."

## For the applier

- Apply the 4 accepted lines.
- Re-propose mit-6-1010 with the replacement value above.
