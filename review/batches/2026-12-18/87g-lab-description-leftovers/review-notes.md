# Review notes: batch 87g, lab `description` (leftovers)

Independent reviewer, 2026-12-18.

## Result

- **All 14 lines are accepted.**
- **No locator needs an override.**
- **Two reused `lab-site-*` reuse lines must be widened** before applying. The exact text is below.
- **The 12 new entries are fine as written.**

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The base is `d6a4f34`, and HEAD is `06becb9` (87h).
- **What changed since the base.** `d6a4f34..06becb9` changes only three other labs (aguirre, manguso, napadow), the indexes, `sources.json` and the 87h receipt.
- **Field state.** At HEAD all 14 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "14 candidate lines pass format checks".
- **Schema.** All 14 records validate against `dataset/record.schema.json` in memory, with the value and evidence written in.
- **Sources.**
  - Each cited URL matches exactly one entry. Twelve match `new-sources.json`, and two match the reused `lab-site-*` entries.
  - No new ID is taken.
  - No new URL is already registered, whether exactly or as a www or trailing-slash variant.

## Fetches

- **Method.** I fetched each cited URL once with curl, at 11:20:56–57 UTC:
  - a generic desktop Chrome User-Agent with no contact details;
  - into a new, empty scratch folder;
  - no browser and no sec.gov.
- **Result.** All 14 returned HTTP 200. None was a challenge page: no `sgcaptcha`, "Just a moment", `cf-chl` or "verify you are human".
- **Reading.** I read each page's headings and paragraphs, skipping the navigation, header, footer and scripts. The paragraph each locator names is on the page and supports the value.

## The close checks

- **Redirects.**
  - **ubiwell.** https://ubiwell.github.io/ redirects once to https://ubiwell.io/. That is the lab's own site:
    - Its title is "UbiWell Lab | Ubiquitous Computing for Health and Well-being Lab."
    - Its opening paragraph names the lab.
    - The footer names the lab's two Northeastern colleges.
    - The locator records the redirect, and the new source rightly registers the cited URL.
  - **sayre.** https://sayre.sites.northeastern.edu is the lab's own site; its title is "Sayre Research Group | Sites at Northeastern". In my fetch there was no HTTP redirect: curl only adds the root slash.
- **Hosts.**
  - **ubiwell.** The paragraph says the lab is at the Khoury College of Computer Sciences and the Bouvé College of Health Sciences at Northeastern University. Both colleges belong to the record's host, `northeastern-university`.
  - **grabowski.** The paragraph says the lab is at Northeastern University's Marine Science Center, which also fits `northeastern-university`.
- **ubiwell proper names.** "Bouvé College of Health Sciences" and "Khoury College of Computer Sciences" are both 5-word runs, and both are proper names, so they are allowed.
- **Locators that describe a heading.** grabowski's and cram's locators describe the heading instead of quoting it. Both are unambiguous: on each homepage it is the only heading above the first paragraph, and "opening paragraph" already pins the text.
  - Grabowski's heading lists research fields.
  - Cram's heading reads "Cell migration and mechanotransduction in the C. elegans reproductive system: …".
- **Locator under a nested heading.** villani's locator says "under the heading 'Overview'". The paragraph is under "Our Mission" inside the Overview section. It is still the first paragraph there, so the locator is unambiguous.
- **Names.**
  - grabowski: the paragraph's sentence naming the lab head is not used.
  - cram: the collaborators' names are not used.
  - makowski: the page title names the lab head, but the title is not used.

## Other lines

- **No promotion, people's names or years appear in any value.** Dropped words include:
  - "state of the art", "millions" and "next generation" (makowski);
  - "pioneering" and "dynamic" (voxx);
  - "devastating" (simbiosys);
  - "amazing chemist" (lee-parsons);
  - "effective" (ubiwell);
  - "active" (lewis).
- **Aims stay aims.** This holds for villani, galloway and lee-parsons ("with the goal of").
- **Fluid Interfaces.** The value paraphrases the paragraph's second sentence. The first sentence only frames the topic, saying devices don't help with cognitive skills.
- **Lewis Laboratory.** Its site is titled "Antimicrobial Discovery Center". The paragraph speaks for "our laboratory" on the lab's own site.
- **Makowski.** The page's second paragraph, on a Ghana initiative, is unrelated to the lab and is not used.
- **Copied runs.** I measured them in lowercase, with punctuation removed and hyphenated words split.
  - Every run is 4 words or fewer apart from ubiwell's two college names.
  - The 4-word runs are subject terms or plain phrases:
    - "signal and image processing"
    - "technology, society and equity"
    - "tendon and ligament biology"
    - "combining genetic and chemical"
    - "human-computer interaction and"
    - "mobile and ubiquitous technologies"
    - "mental and behavioral health"
    - "the goal of engineering"
    - "non-invasive biomarker of"
    - "for scientific research studies"

## Reuse lines

### Two reused lab-site sources: widen before applying

These follow the 87c lab-site pattern, with "(homepage opening paragraph)" naming the text used.

- **`lab-site-mass-general-brigham-villani-lab`**
  - Now: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - New: **"Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage opening paragraph); a short identifying phrase quoted in the locator; no other page text or media."**
- **`lab-site-mass-general-brigham-the-galloway-lab`**
  - Now: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."
  - New: **"Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage opening paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."**

### 12 new entries: fine as written

- **Eight homepage entries** have the reuse line "Name, link and a short paraphrased self-description (homepage opening paragraph) only; no other page text."
- **Four Research-page entries** have "Name, link and a short paraphrased self-description (Research page opening paragraph) only; no other page text."
- For simbiosys, "opening paragraph" means the first full paragraph after the figure, as its locator says.
- All 12 have `source_type` `official_organization_page` and `checked_on` 2026-12-18.
