# Review notes: batch 87c, lab `description` (six labs not attempted in batch 87)

Reviewer: independent reviewer, 2026-12-18. **6 accepted, 0 other.**

## Method

- **Fetching:** I fetched the six cited URLs myself with `curl -L --compressed` at 10:53:11–10:53:14 UTC. I used a generic desktop Chrome User-Agent with no contact details, no browser and no sec.gov.
  - All six returned HTTP 200.
  - No page had a challenge or CAPTCHA marker.
  - The one redirect is the Shair site adding a trailing slash on the same host.
- **Tags:** my own parser read the name, og and twitter description tags. I checked each value against the tag its locator names.
- **Copied runs:** text lowercased and punctuation stripped, with a hyphenated word counted as one word.
- **Field state:** at HEAD 3d6cf05 (base 3d75f6d) all six records have `description` null, no evidence and `not_researched`.
- **Format:** `scripts/check_proposals.py` passes.
- **Scratch:** <scratch>/reviewer-87c/ (pages/, tags.json, overrides.json).

## Lines

| Record | Tag | Longest copied run | Host check | Verdict |
|---|---|---|---|---|
| harvard-gsd-maps | og (only tag; one sentence, then cut off) | under 4 | Harvard GSD is in the tag; fits harvard-university | accepted (thin but factual) |
| harvard-university-shair-research-lab | og (runs on into page text; first sentence used) | under 4 | none named; host unset | accepted |
| mass-general-brigham-abudayyeh-lab | name (all three identical) | 4 | none named; host unset | accepted |
| mass-general-brigham-the-amit-choudhary-lab | name (all three identical) | 4 | none named (coordinator's choice); host unset | accepted |
| mass-general-brigham-the-clinical-neuroscience-laboratory-of-sex-differences-in-the-brain | name (og and twitter are cut-off copies) | under 4 | MGH and Boston are both in the tag; fits massachusetts-general-hospital | accepted |
| ragon-institute-of-mass-general-brigham-mit-and-harvard-liu-lab | name (only tag) | under 4 | none named; host unset | accepted |

**The coordinator's points:**
- **Shair:** both tags start with a "Research" heading, run on into page text and are cut off. The value uses only the first complete sentence.
- **maps:** og:description is its only tag.
- **Goldstein:** the name tag is complete, and the og copy is cut off.
  - The value's "A Massachusetts General Hospital lab in Boston" is in the tag, which calls the lab the lab head's lab at Mass General Hospital, located in Boston.
  - That matches the record's host (massachusetts-general-hospital) and the site's mgh.harvard.edu domain.
- **Choudhary:** the no-host version is right. The tag's Broad Institute and Harvard Institutes of Medicine placement is a separate question about the host, now in the queue, and the value doesn't touch it.

Promotional wording ("cutting-edge", "unprecedented", "pioneer", "substantial") and the lab heads' names are dropped. No value adds a claim.

## Optional locator overrides

These only record that the tag was cut off; the proposed locators already name the tag and are acceptable as written.

```json
{
 "harvard-university-shair-research-lab": "og:description (property=\"og:description\"), first sentence only (the tag runs on into page text and is cut off)",
 "harvard-gsd-maps": "og:description (property=\"og:description\"), first sentence only (the tag is cut off)"
}
```

## Sources

- **The three new `org-home-*` entries are right.**
  - org-home-harvard-gsd-maps names the og:description tag.
  - org-home-mass-general-brigham-abudayyeh-lab and org-home-mass-general-brigham-the-amit-choudhary-lab name the page meta description.
  - None of their URLs is registered (scheme, www and trailing slash normalised), and no id collides.
- **The three reused sources** match their URLs exactly. Each is cited only by its own record, and by one line here.
- **Exact new reuse text for the reused sources** (a direct edit to dataset/sources.json at apply time):

| Source | Current reuse | New reuse |
|---|---|---|
| lab-loc-harvard-university-shair-research-lab | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (page og:description tag) only; no street address, room, phone or other page text. |
| lab-loc-ragon-institute-of-mass-general-brigham-mit-and-h-2 | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (page meta description) only; no street address, room, phone or other page text. |
| lab-site-mass-general-brigham-the-clinical-neuroscience-laboratory-of | Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (page meta description); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |

## Files

- review/batches/2026-12-18/87c-lab-description-not-attempted/verdicts.jsonl: 6 lines, in proposal order.
- review/batches/2026-12-18/87c-lab-description-not-attempted/review-notes.md: this file.
