# Review of batch 90c: lab description, reworded

Executive summary: **the one line is accepted.** The Laidlaw value keeps the lab's mission as an aim. It matches the cited paragraph, copies no run longer than 3 words, and names no person. The field is still `not_researched`. The proposed reuse text keeps everything the source already allows and adds only the self-description.

I am independent here: I did not write this line or the batch 90 original. Base: 0c7336d, which is HEAD.

| Record | Verdict | Fetch (UTC, 2026-12-18) | Longest copied run |
|---|---|---|---|
| mass-general-brigham-laidlaw-lab | accepted | 11:50:12, HTTP 200, sha256 9713d860… | 3 words ("is to bridge") |

## Value check

- **Fetch:** curl with a generic User-Agent. No redirect and no challenge or bot page.
- **Page hash:** it differs from the proposal's (62a1c25c… then, 9713d860… now), but the cited paragraph is word for word the same.
- **Paragraph:** the cited paragraph is the first `<p>` on the page and begins "The mission of", as the locator says.
- **Aim:** batch 90 rejected the original because it turned the mission into a fact ("A lab that links …"). The replacement puts the bridging and the help to patients inside "whose mission is to", so both stay aims.
- **Paraphrase:** "To help patients" restates the page's aim of improving patients' lives, and it stays inside the mission clause.
- **Conditions:** the three conditions are the page's own, reordered: sinus disease, respiratory inflammation, aspirin or NSAID hypersensitivity.
- **Left out:** no lab or person name and no promotion. The second sentence, on cross-specialty collaborations, is left out.
- **Copied runs:** the longest is 3 words, checked against the full page text and meta tags with hyphens both joined and split.
- **Status:** `value_status.description` is `not_researched` at 0c7336d, and `description.value` is null.
- **Format:** `scripts/check_proposals.py` passes: 1 line passes the format checks.

## Reuse text

`lab-site-mass-general-brigham-laidlaw-lab` (`https://laidlawlab.bwh.harvard.edu/`) is the only registered source with this URL. The proposed text keeps every part of the current one:
- the host as an organization ID;
- the city and state;
- the short phrase quoted in the locator;
- the exclusions: no street address, room, other page text, contact details or media.

It adds only "a short paraphrased self-description (homepage opening mission paragraph)". That matches the locator. **OK.**
