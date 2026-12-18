# Batch 87m: lab descriptions from a homepage paragraph (B)

The proposer ran this batch on 2026-12-18, from 11:48 to 11:53 UTC (06:48 to 06:53 EST). Base commit: `94ab948` (HEAD at write time).

## Summary

- **Targets.** The batch covers the 18 record ids in 87m-targets.json. At this base, all 18 are `not_researched` with a null description.
- **Proposed: 15 lines.**
  - Each comes from a paragraph on the lab's own homepage, which is the record's `website_url`.
  - 5 use new `org-page-<id>-home` sources.
  - 10 reuse a source already registered at the exact URL. All 10 reuse lines need widening; the exact text is below.
- **Held: 3.** These are Khalili, the Image Guided Neurosurgery Laboratory and the Li tDR lab. The reasons are in held.json.
- **Checks.**
  - `python3 scripts/check_proposals.py` passes.
  - No git, record or sources.json changes were made.

## Method

**Fetching.** I fetched the 18 `website_url`s with curl and a generic browser User-Agent at 11:48:07–11:48:35 UTC. There were no contact details in any header, and no browser was used.
- All 18 returned HTTP 200, and none showed a bot or challenge page.
- Cuenca's URL (…/cuenca-lab-research) redirects once, to …/cuenca-lab. The final URL is the one cited, and its release note records the redirect.

**Choosing the paragraph.** I took the paragraph that says what the lab studies or does. On three sites the text sits in a text block rather than a `<p>` element, and the locator says so: Dettmer, Fanning and Mempel.

**Locators.** Each locator names:
- the page;
- the paragraph's position;
- its first three words;
- the nearest heading or label above it, where there is one.

No locator claims that a paragraph has no heading.

**Values.** Each value is one sentence starting "A" or "An", and none is longer than 25 words.
- No people's names, years or promotion. Words dropped include "passionate", "cutting-edge", "innovative" and "most devastating".
- Aims stay aims, written as "aims to", "aiming to", "works to", "seeking" or "with the goal of".
- A host is named only where the cited paragraph names one, and it fits `host_organization_id`:
  - "Mass General Hospital" for the coma and consciousness lab, which fits `massachusetts-general-hospital`;
  - "Mass General Brigham" for the Li lab, which fits `mass-general-brigham`.
- Elsewhere, affiliation lines and later paragraphs that name a host are not used.

**Copy check.** I compared each value with the whole page text, with tags removed so inline spans join up. This is stricter than a per-paragraph check. Hyphens were split and "&" read as "and".
- **No value shares a run of 5 or more words with its page.**
- The 4-word runs are listed below.

| Record (without the mass-general-brigham- prefix) | Words | 4-word runs |
|---|---|---|
| bennett-alzheimers-lab | 18 | none |
| bod-lab | 16 | "of phenotypic and functional" |
| brastianos-lab | 25 | none |
| cash-lab | 24 | "how the brain works" |
| cuenca-lab | 24 | none |
| dettmer-lab | 24 | "dementia with lewy bodies" |
| edlow-lab | 23 | "models human samples and" |
| eichler-lab | 24 | "in the nervous system" |
| fanning-lab | 23 | none |
| hero-lab | 24 | "trainees' clinical skills and" |
| hyun-sik-yang-lab | 25 | "diagnosis treatment and prevention", "alzheimer's disease and related" |
| jia-lab | 25 | "genomic molecular and biochemical" |
| laboratory-for-neuroimaging-of-coma-and-consciousness | 18 | "mass general hospital lab", "traumatic brain injury and" |
| li-lab | 25 | "hiv and respiratory viruses" |
| mempel-lab | 25 | none |

## Reused sources: reuse lines to widen (exact text)

All 10 reused sources currently allow only:
- location, for the `lab-loc` source;
- or host affiliation, with or without location, for the `lab-site` sources.

None covers a paraphrased self-description. The suggested widened text keeps what each line already allows:

| Source | Suggested `reuse` |
|---|---|
| `lab-loc-mass-general-brigham-brastianos-lab` | Lab location city and state, and a short paraphrased self-description (homepage first full paragraph) only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-dettmer-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph of main content and its list of aims); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-edlow-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-eichler-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-hero-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage mission paragraph); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-hyun-sik-yang-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first full paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-jia-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage paragraph); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-laboratory-for-neuroimaging-of-coma-and` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-li-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-mempel-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph of main content); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |

## New sources (5)

These are the `org-page-<id>-home` entries for Bennett, Bod, Cash, Cuenca and Fanning. None of their URLs is registered. Their reuse line follows 87i: "Name, link and a short paraphrased self-description (Homepage paragraph named in the locator) only; no other page text."

## Holds (3)

| Record | Reason |
|---|---|
| hamed-khalili-lab | Only link labels and news announcements naming people; no paragraph about the lab's work. |
| image-guided-neurosurgery-laboratory | No body text in the HTML beyond the title and copyright line (likely script-rendered). |
| li-tdr-lab-guoping-li-phd | The record's URL is a Research page with focus-area headings, keyword labels and "Figure slot" placeholders only (template text). |

## Files

- **Scratch folder:** `<scratch>/proposer-87m/`. It holds:
  - `dl/`: the fetched pages;
  - `fetch.tsv`: the fetch metadata;
  - `paras.json`: the parsed paragraphs;
  - `bin/gen.py`: the values and the copy check;
  - `gen.json`: the runs.
- No page text is stored in this batch folder beyond three-word anchors and headings in locators. No URL is cited twice.
