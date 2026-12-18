# Review notes: batch 87i, lab `description`, final pass A

Independent review, 2026-12-18. The base is `1105c35`. HEAD moved to `56035a2` during the review (15 other labs). At `56035a2`, none of the 34 target records has changed, none of the 29 new source IDs or URLs is registered, and the 5 reused sources still have their old reuse lines.

## Summary

- **Accepted: all 34.**
  - **One locator override is required:** Carrasco. The locator leaves out an existing h2 heading.
  - **Five reused sources need wider reuse lines.** The exact texts are below.
- **Rejected: none.**
- **Blocked: none.** Every page returned HTTP 200 with real content and no challenge page.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method and state

1. **Fetch.** I fetched all 34 cited URLs myself with curl at about 2 a second, with a generic browser User-Agent; there was no browser use and no sec.gov. I also fetched the two record `website_url`s that differ from their cited URL.
   - All returned HTTP 200.
   - **Redirects:**
     - People Lab: `www.` redirects to the same host without `www.`.
     - Frazier: `frazierlab.dana-farber.org` redirects to the cited `labs.dana-farber.org/frazierlab/`.
     - Thompson: `/thompson-lab/` redirects to the cited `/about/people/thompson-lab/`.
     - So both "Homepage" labels are right.
   - **Captcha-marker matches:** Danial (Wix), Silver and Franklin (Squarespace), and Blair (a Wix module list). Each match is site settings, not a gate.
2. **Locators.** I parsed each page with `python3 -I` in my own scratch folder, collecting h1–h3 and `p` elements and skipping script, style, nav, header and footer.
   - For every locator I found the paragraph by its first three words, checked its position among the body paragraphs, and checked the nearest h1–h3 heading above it.
   - 33 of 34 match on all three points.
   - Two invisible zero-width spaces do not change the text: one at the start of Buhrlage's paragraph, and one in Genovese's heading.
   - Frazier's and Carrasco's three-word anchors each match two paragraphs. The position settles which.
3. **Copying check.** I took every shared word run of 5 or more words against all paragraph text on the page, lowercased, with punctuation removed, hyphens split and "&" read as "and". There are only two:
   - Marasco: "Department of Cancer Immunology and Virology" is a proper name.
   - Jeselsohn: "hormone receptor positive breast cancer" is a disease name, so a subject term.
   - Every other value's longest run is 4 words or fewer.
4. **Field state at HEAD.** All 34 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
5. **Sources.**
   - None of the 29 new IDs or URLs is registered.
   - The 5 reused IDs are registered at exactly the cited URLs.
   - Each of the 34 sources is cited once.
   - All new entries are `official_organization_page`, checked 2026-12-18.
6. **Shape.** `scripts/check_proposals.py` reports "34 candidate lines pass format checks".
7. **Rules.**
   - No value names a person or carries a year.
   - Promotion is dropped: "passionate", "cutting-edge", "revolutionize", "major scientific advances", "more effective".
   - Aims stay aims: Haq, Buhrlage, Pikman, Collins, Kaelin, Freed-Pastor, Franklin, Choueiri, People Lab and A2J.
   - Every host named fits `host_organization_id`: Dana-Farber, its Department of Pathology, its Department of Cancer Immunology and Virology, Harvard's Graduate School of Education and Harvard GSD. Labs with an unset host name none.

## Required locator override (apply with `--locator-override`)

```json
{"dana-farber-cancer-institute-ruben-carrasco-lab": "Homepage, second paragraph of body text, beginning \"The Carrasco Lab, which\" (under the heading \"Welcome to the Carrasco Lab!\")"}
```

Under the h1 "Carrasco Lab", the h2 "Welcome to the Carrasco Lab!" sits directly above the first and second paragraphs, and both begin "The Carrasco Lab". The proposed locator gives the right position but no heading, which breaks the batch's own rule. The four-word anchor also removes the ambiguity.

## A2J (harvard-hls-a2j): accepted

The cited text is the homepage's one-line purpose statement: using empirical research to make the US justice system work better for everyone. It is tagline-shaped, but it is not empty. It names a method (empirical research) and a subject (the US justice system). The value keeps it as a purpose ("using empirical research to improve how … works") and makes no outcome claim.

If a fuller self-description is wanted later, the site's About page is the place to look. That is not a reason to hold this line.

## Reuse lines for the five reused sources (direct edits to `dataset/sources.json`)

Each text keeps the current permission and adds only the paraphrased self-description. The locator now names the paragraph.

| Source ID | New `reuse` |
|---|---|
| lab-loc-dana-farber-cancer-institute-nika-danial-lab | Lab location city and state, and a short paraphrased self-description (homepage paragraph named in the locator) only; no street address, room, phone or other page text. |
| lab-loc-harvard-franklin-lab | Lab location city and state, and a short paraphrased self-description (homepage paragraph named in the locator) only; no street address, room, phone or other page text. |
| lab-site-harvard-blair-economics-lab-be-lab | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage paragraph named in the locator); a short identifying phrase quoted in the locator; no other page text or media. |
| lab-site-harvard-hls-a2j | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage paragraph named in the locator); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| lab-site-harvard-the-people-lab | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage paragraph named in the locator); a short identifying phrase quoted in the locator; no other page text or media. |

The 29 new entries' reuse lines name the page actually used: "Homepage paragraph named in the locator" or "Research page paragraph named in the locator". They are right as written. For Davids, Gillani and Collins, the `-about` ID suffix on a Research page is cosmetic, as in 87e.

## Notes, no action needed

- **Frazier.** The paragraph lists three main areas. The value covers two and leaves out cancer registries in low- and middle-income countries. It claims no completeness, so it is accepted.
- **Silver.** The nearest h1–h3 heading is a hiring banner. The locator names it correctly, but the banner may change.
- **Danial.** The headings above the paragraph are h4, so a locator without a heading is right.

## Not checked or changed

- **The 2 held lines** (Shivdasani, Ramanathan): not reviewed.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-87i`.
