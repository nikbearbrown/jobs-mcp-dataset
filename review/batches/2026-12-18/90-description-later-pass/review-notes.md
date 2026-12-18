# Batch 90 review: lab `description`, later pass

**Verdict: 4 accepted, 1 rejected (Laidlaw).** Laidlaw has an exact replacement below. Three reused sources need their reuse lines widened; the exact text is below.

## Checks
- **Re-fetch.** I re-fetched each of the 5 homepages with curl and a generic browser User-Agent, from 11:45:49 to 11:45:55 UTC on 2026-12-18. Each returned HTTP 200, with no redirect and no bot check. I used no browser and sent no contact headers. Each page is the record's own website_url.
- **Support.** Every clause of each value is in the cited paragraph.
- **Copied runs.** I compared each value with the page's visible text and meta tags, once with hyphens joined and once split. No run is longer than 4 words.
- **Wording.** No value has a year, ranking, person's name or promotional word.
- **Base and HEAD.** The proposals' `base_commit` is a9caee8 (83h). notes.md says af3dcda, and the coordinator's message said c98c84d. All three are on the same line. HEAD is af3dcda (31d, lab hosts). None of the 5 records changed between a9caee8 and HEAD. Each still has `description` null and `not_researched`.
- **Sources.** The 2 new sources have unregistered ids and URLs. Each URL is cited once. `check_proposals.py` passes.

## Points the coordinator asked about
- **Gerber: accepted.** The quoted statement under "computational (micro)biology" is not a slogan. It names concrete work: computational models, high-throughput experimental systems, and the microbiota's role in disease. It has no "mission is" framing. The value states that work as fact and keeps diagnostics and therapies as aims.
- **Laidlaw: rejected, because an aim is stated as fact.** The page says "The mission of the Laidlaw Lab is to bridge the divide between basic science and clinical medicine in order to improve the lives of patients …". The value turns the bridging into a fact ("A lab that links …"). The next sentence, about cross-specialty collaborations, describes an approach and its purpose; it does not show that the link is achieved.
  - **Exact replacement:** `A lab whose mission is to bridge clinical medicine and basic science to help patients with sinus disease, respiratory inflammation and aspirin or NSAID hypersensitivity.`
  - It is 25 words, and the longest run copied from the page is 3 words ("is to bridge"). The source and locator stay as proposed.
- **Ramanathan: accepted.** The locator is accurate, but "donation-button script text" describes the HTML, not what a reader sees: a "Donate to the Ramanathan Lab" button with the description right after it. An optional clearer locator, with no person's name:
  - `Homepage, the lab description right after the "Donate to the Ramanathan Lab" button, beginning "The Ramanathan Lab studies"`

  The value follows the first sentence closely. It has two 4-word runs ("studies how living systems", "by learning to control"), which is within the rule.
- **BioTranslation: accepted.** The page says the lab "is a part of the Department of Anesthesiology and the Center for Nanomedicine at the Brigham and Women's Hospital, Mass General Brigham, and Harvard Medical School". The Broad Institute is only "affiliated". So "a lab in Brigham and Women's Hospital's Center for Nanomedicine" comes from a statement about the lab itself, not from a PI appointment. It matches what the batch-31 convention would record as host: the hospital, with HMS as the academic tie. The value implies nothing wrong. This is also a **host lead**: `brigham-and-womens-hospital`, with the locator `Homepage opening paragraph: "Center for Nanomedicine at the Brigham and Women's Hospital"` (8 words).
- **Butovsky: accepted.** "Internationally recognized" and "pioneering" are dropped, and the therapies stay aims.

## Widened reuse lines (exact text; each keeps what it already allows)
- `lab-loc-harvard-ramanathan-lab`:
  `Lab location city and state, and a short paraphrased self-description (homepage opening paragraph, the sentences beginning "The Ramanathan Lab studies") only; no street address, room, phone or other page text.`
- `lab-loc-mass-general-brigham-gerber-lab`:
  `Lab location city and state, and a short paraphrased self-description (homepage opening statement) only; no street address, room, phone or other page text.`
- `lab-site-mass-general-brigham-laidlaw-lab`:
  `Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage opening mission paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media.`

The Laidlaw widening is needed whichever wording is applied.

## Scratch
- Folder: <scratch>/reviewer-90/
- `pages/` holds all 9 pages from batches 90 and 90b, with `meta.tsv`.
- `extra/` holds the Sloan /welcome redirect.
- `compare.txt` has the paragraph and copied-run output.
