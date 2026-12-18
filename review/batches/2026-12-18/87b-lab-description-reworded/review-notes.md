# Review notes: batch 87b, lab `description`, reworded lines

Reviewer: independent reviewer, 2026-12-18. **5 accepted, 0 other.**

These are the five values I rejected for wording in batch 87, now proposed with my exact replacements. I checked each line as follows.

- **The value and the source.**
  - Each value is exactly my replacement.
  - Each URL is the batch 87 URL.
  - Each locator is the batch 87 locator, except civic-a-i-lab, which carries my optional "complete part only (the tag is cut off)" locator.
- **The fetch.** I re-fetched all 5 pages with curl at 10:50:07–10:50:10 UTC, using a generic User-Agent, no browser and no sec.gov.
  - All returned HTTP 200, with no redirect and no bot-check marker.
  - Each named tag is unchanged from my 10:42 UTC fetch for batch 87.
- **Copying.** No copied run is over 4 words, apart from proper names (the hospital, school and college names). A hyphenated word counts as one word.
  - whipple: "affect" now matches the tag's "influence".
  - allegretti and the sleep and digital health lab: the hospitals are attributed to the lab head, as each tag does.
  - mit-mtl: the value names no host, as the tag names none.
- **Field state.** At HEAD 3d75f6d (the base) all 5 records have `description` null, no evidence and `not_researched`.
- **Format.** `scripts/check_proposals.py` passes.
- **Sources.**
  - new-sources.json holds only the two new homepage entries (allegretti, civic-a-i-lab). Neither is registered yet, and neither id collides.
    - allegretti's reuse line names the page meta description.
    - civic-a-i-lab's reuse line names the og:description tag.
  - The other three lines cite registered lab-loc sources: lab-loc-harvard-university-whipple-lab, lab-loc-mass-general-brigham-laboratory-for-sleep-and-digita and lab-loc-mit-mtl. At apply time, widen them with the batch 87 lab-loc text: "Lab location city and state, and a short paraphrased self-description (page meta description) only; no street address, room, phone or other page text."
  - Each URL is cited by one line only.

Scratch: <scratch>/reviewer-87b/ (pages/, tags.json).

## Files

- review/batches/2026-12-18/87b-lab-description-reworded/verdicts.jsonl: 5 lines, in proposal order.
- review/batches/2026-12-18/87b-lab-description-reworded/review-notes.md: this file.
