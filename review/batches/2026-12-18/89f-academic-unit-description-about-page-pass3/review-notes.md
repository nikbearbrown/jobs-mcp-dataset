# Review notes: batch 89f, academic-unit `description` from About pages, pass 3

Independent review, 2026-12-18.

- **Base:** `56035a2`. **HEAD:** `d4e9d3d`.
- The commits since the base (`428274a`, `724295f`, `d4e9d3d`) touch none of the 13 target records.

## Summary

- **Accepted: all 13.**
- **Two locator overrides are required,** each with a matching reuse fix: School of Science and SHASS. In both, the paragraph count is off by one, because it includes a paragraph outside the body.
- **Rejected: none.**
- **Blocked: none.** All 13 pages returned HTTP 200 with no redirect and no challenge page. SHASS's one "reCAPTCHA" match is a plugin message string, not a gate.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method and state

1. **Fetch.** I fetched each cited page once with curl at about 2 a second, with a generic browser User-Agent; there was no browser use and no sec.gov.
2. **Parsing.** I parsed each page with `python3 -I` in my own scratch folder.
3. **Locators.** For each locator I found the paragraph by its first three words, checked its position among the `p` elements, and checked the nearest h1–h3 heading.
   - 11 of 13 match on all three points.
   - School of Science and SHASS match on anchor and heading, but not position (see below).
4. **Copying check.** I took every shared word run of 5 or more words against the whole page. There is only one: SHASS's "school of humanities, arts and social sciences" (7 words, plus a "humanities, arts and social sciences" sub-run). It is the school's own name, a proper name, so it is fine.
5. **Field state at HEAD.** All 13 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
6. **Sources.**
   - None of the 13 new source IDs or URLs is registered.
   - `reused-sources.json` is empty.
   - Every page is on the same site as the record's `website_url`.
7. **Shape.** `scripts/check_proposals.py` reports "13 candidate lines pass format checks".
8. **Rules.**
   - No value names a person or carries a year.
   - Promotion is dropped: "world leader", "global leader", "one of the leading", "most critical", "vibrant", "invaluable", "greatest".
   - Every host named (MIT, MIT Sloan, Northeastern University) fits `host_organization_id`.

## Required locator overrides (apply with `--locator-override`)

```json
{"mit-school-of-science": "About page, second paragraph under the heading \"About\", beginning \"Research in the\"",
 "mit-shass": "About SHASS page, opening paragraph under the heading \"Welcome to SHASS\" (in the Dean's Welcome section), beginning \"The research in\""}
```

- **School of Science.** The proposed "third paragraph" counts a sidebar donation note that comes before the h1 "About" in the source. That note sits under "Support Science" and names a staff member. Under "About", the cited paragraph is the second; the first is a one-line superlative.
- **SHASS.** The proposed "second paragraph" counts the page title: the h1 wraps a `p` element reading "About SHASS". "The research in …" is the first body paragraph.

Matching `reuse` fixes in `new-sources.json`:

| Source ID | Exact `reuse` |
|---|---|
| org-page-mit-school-of-science-about | Name, link and a short paraphrased self-description (About page, second paragraph under "About") only; no other page text. |
| org-page-mit-shass-about | Name, link and a short paraphrased self-description (About SHASS page, opening paragraph of the Dean's Welcome) only; no other page text. |

The other 11 reuse lines name the page and paragraph actually used, and are right as written.

## Later paragraphs: does skipping the opening change the unit?

No, in all seven cases.

| Unit | Skipped | Why skipping is right | The value still says what the unit is |
|---|---|---|---|
| EAPS (2nd) | p1 | Founding history, with years and people | An MIT department |
| STS (2nd) | p1 | A one-line kicker, "ADDRESSING REAL WORLD QUESTIONS" | A program at MIT |
| SHASS | none | The cited paragraph is the first body paragraph (see the override above) | A school with host `mit` |
| School of Science | p1 under "About" | A superlative one-liner | A school at MIT |
| Tufts Dental (3rd) | p1, p2 | Promotional ("150 years", "among the best"), then generic | A dental school, with host Tufts |
| Northeastern College of Science (3rd) | p1, p2 | Promotional | A Northeastern college; p3 lists its six departments |
| Northeastern Political Science (3rd) | p1, p2 | Promotional ("one of the leading"), then career preparation | A Northeastern department; p3 lists its degrees |

Tufts Dental's value describes only clinical training: students and residents treating patients in its clinics and externships. That is true but narrow. It is accepted, and a broader wording could come from a later About paragraph if one is wanted.

## STS and the three Sloan units: identity

None of the four contradicts the record. `unit_kind` is a type field, and each value uses the unit's own word for itself:
- **STS.** The page calls the unit "Program on Science, Technology and Society" and, in the same paragraph, "our department". So "a program at MIT" does not conflict with `unit_kind` `department`.
- **Sloan IT, TIES and WOS.** The values say "group", which matches the record display names ("… Group (MIT Sloan)") and the pages. Sloan's academic groups are its department-level units.

## Not checked or changed

- **`held.json`:** not reviewed.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-89f`.
