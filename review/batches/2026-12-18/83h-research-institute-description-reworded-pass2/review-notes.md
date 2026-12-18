# Review notes: batch 83h, research-institute `description` (reworded, pass 2)

Independent reviewer, 2026-12-18. HEAD `c98c84d`, which is also the base.

## Result

All 3 lines are accepted. Each keeps the proposal's locator as `checked_locator`.

## Checks for all three

- `check_proposals.py` passes.
- At HEAD each field is null, with empty evidence and `not_researched`.
- Each record validates against the schema in memory with the value inserted.
- None of the 3 source IDs or URLs is in sources.json yet, and each proposal URL matches exactly one entry.
- I refetched each page with curl at 11:43:08 UTC, using a generic User-Agent, into a new, empty scratch folder. Each returned HTTP 200 with no redirect, and no page was a challenge page.

## bc-rappaport: the 83f reviewer's wording, read fresh

- **Page.** The page title is "About". Under the h1 "About":
  - paragraph 1 gives the mission of the center at Boston College Law School: to inspire, sustain and improve leadership in state and local law and public policy.
  - paragraph 2 gives the means: a lecture event series, a fellowship program, and welcoming senior fellows and visiting professors.
- **Identity and host.** "A Boston College Law School center" fits host `boston-college`.
- **Aim.** "Aims to strengthen" keeps the mission as an aim.
- **Means.** "Lectures, fellowships and visiting scholars" stays within paragraph 2. "Distinguished" is dropped.
- **Text not used.** The photo caption with names below is not used.
- **Copied runs.** The longest is "Boston College Law School" (4 words, a proper name).
- **Locator and reuse line.** The locator ("first two paragraphs", "The mission of" / "We accomplish this") and the reuse line ("About page opening two paragraphs") both match the text used.

## tufts-hitachi and tufts-leir: my 83g replacements

- **Values and sources.** Both values are my text word for word. Their URLs, locators and source entries are the same as in 83g.
- **Pages.** Both page titles are "Mission". Each opening paragraph is identical to the 83g fetch.
- **Hitachi copied runs.** Apart from the proper name "Fletcher School of Law and Diplomacy", the runs are at most 4 words.
- **Hitachi host.** The host statement (Tufts) fits `tufts-university`.
- **Leir.** "An institute" now matches the record and the page. The longest run is 4 words: "mission is to help" and "a human security approach".

Scratch folder: `<scratch>/reviewer-83h/`, which holds `dl/` and `paras.json`.
