# Batch 89: academic-unit `description` from the unit's own homepage tags (proposer notes)

**37 proposed, 165 held, covering all 202 academic-unit records.** Base commit is `3d6cf05`, the HEAD when the batch was written. All 202 records had `description` set to `not_researched`.

## Fetching

- I reused the pages saved for batch 84, fetched 2026-12-18 05:13–05:16 EST (10:13–10:16 UTC) with `curl -L` and a generic Chrome User-Agent. They were about 40 minutes old when I used them, so nothing was fetched again.
- 198 pages returned HTTP 200.
- 4 returned 403 (Cloudflare challenge or nginx block): harvard-math, mit-be, mit-physics and mit-linguistics. They are held and were not retried.
- No browser was used, and sec.gov was not fetched.

## Selecting tags

- A stdlib parser read `name="description"`, `og:description` and `twitter:description`; 138 pages have at least one.
- A tag was kept as a candidate only if both of these hold:
  - its text appears on no other unit's page, which removes school and university defaults;
  - it is at least 70 characters long.
- That left 101 candidates. I read each one and kept 37.

Each held candidate has a specific reason in `held.json`:
- promotional or recruiting text;
- "Explore…" or "Discover…" lines;
- the Questrom department template;
- SEAS degree-marketing notes;
- slogans or welcome lines;
- generic mission wording;
- a degree programme or the discipline described rather than the department;
- the name only.

## Values

- Each value is one plain sentence starting "A" or "An". It states what the unit teaches, studies or does, plus a parent only when the tag names it. Promotional words are dropped, and the dropped claims are noted in `ambiguity` where they matter.
- Longest copied run, after lowercasing, removing punctuation and treating hyphenated words as one word:
  - every line is at most 4 words, except proper names;
  - the name runs are "Harvard T.H. Chan School of Public Health", "Department of Linguistics and Philosophy", "Massachusetts Institute of Technology in Cambridge, Massachusetts" and "Tufts University School of Dental Medicine".
- No tag text is stored in these files.

## Sources

- 18 cited URLs match an `org-page-<id>-*` entry from batches 84 or 84b exactly. They are listed in `reused-sources.json`, and their reuse lines need widening to cover a short paraphrased self-description (page meta description).
- The other 19 have new `org-home-<id>` entries.
- Each URL is cited once.

## Points for the reviewer

- **Unit names that differ:**
  - bc-engineering: the tag describes the Human-Centered Engineering program.
  - northeastern-public-health: the tag names a "Department of Health Sciences".
- **tufts-immunology:** the tag states the inflammation and therapy focus as a goal, and the value keeps it as an aim.
- **mit-philosophy:** the og:description is the page's cut-off About text. The value uses only its complete opening and does not name MIT, because the tag does not.
- **Founding year:** tufts-vet-idgh's value includes 2013 from the tag, while the record's `founded_on` is null.
- **Held for location, used here:** harvard-scrb, northeastern-bouve, northeastern-csd, northeastern-nursing, bu-ssw and tufts-vet-idgh were held in batch 84 for location reasons. Their descriptions do not depend on location.

Scratch: <scratch>/au-desc89/ (tags.json, cands.json, tools/values.py, tools/gen89.py). Pages are in <scratch>/au-hq84/pages/.
