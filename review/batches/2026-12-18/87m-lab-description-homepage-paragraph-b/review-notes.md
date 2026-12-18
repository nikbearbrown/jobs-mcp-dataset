# Batch 87m review: lab `description` from a homepage paragraph (B)

**Verdict: all 15 accepted.** No rejections. Two things are needed before applying, both with exact text below:
- All 10 reused sources need their reuse lines widened. I confirm 9 of the proposer's texts as written and tighten Jia's.
- Fanning's new source needs a reuse line that also names the heading.

## Checks
- **Fetching.** I re-fetched all 15 pages with curl and a generic browser User-Agent, on 2026-12-18 between 14:11:57 and 14:12:28 UTC. That was more than an hour after the proposer's fetch, so I did not reuse it.
  - All 15 returned HTTP 200, with no redirect and no bot check.
  - I used no browser and sent no contact headers.
  - I also re-fetched Cuenca's record URL.
- **Same page.** Each cited page is the record's own website_url, or for Cuenca its one-hop redirect target.
- **Locators.** Every anchor and heading named in a locator is on its page.
- **Support.** Every clause of every value is in the cited paragraph or text block. For Fanning, one phrase comes from the named heading instead; see Fanning below.
- **Copying.** No value shares a run of more than 4 words with its whole page, including meta tags, whether hyphens are joined or split. Every 4-word run is a subject term, a name or a short frame.
- **Content rules.**
  - No value contains a year, ranking, person's name or promotional word.
  - Aims stay aims: Cash, Cuenca, Dettmer, Fanning, HERO and Yang.
  - No street, room, phone or email appears in any value or locator.
- **Record state.**
  - HEAD is 0020214, which added 87l for different labs.
  - None of the 15 records changed since base 94ab948.
  - Each still has `description` null and `not_researched`.
- **Sources.**
  - The 5 new sources have unregistered ids and URLs.
  - The 10 reused sources are registered at the exact cited URLs.
  - No URL is cited twice.
  - `check_proposals.py` passes.

## Points the coordinator asked about
- **Hosts.** Both are named in the cited paragraph and match the record's host:
  - **Coma and consciousness lab.** "Our team at the Mass General Hospital Lab for NeuroImaging of Coma and Consciousness (NICC) studies …". The hospital is part of the lab's own name in the cited sentence. The record's host is `massachusetts-general-hospital`.
  - **Li lab.** "The Li laboratory is based at Mass General Brigham (MGB) and affiliated with Harvard Medical School." That names the lab's own base. The record's host is `mass-general-brigham`, and HMS is only "affiliated".
- **Text-block locators (Dettmer, Fanning, Mempel).** All three are clear enough. Each anchor occurs once in the page's visible text, and Fanning's and Mempel's also name the heading above.
  - Mempel's anchor, "Welcome to the", is generic but unique on the page. If you want it tighter, this optional override works: `Homepage, first paragraph of main content (in a text block, not a <p> element), beginning "Welcome to the Mempel Lab." (under the heading "Cell Migration and Cell-Cell Communication in the Immune System")`
- **Cuenca redirect.**
  - The record URL `…/research-units/cuenca-lab-research` redirects in 1 hop to `…/research-units/cuenca-lab`. Both fetches give identical visible text; the raw bytes differ only in per-request tokens.
  - The citation and the new source `org-page-mass-general-brigham-cuenca-lab-home` both use that final URL. So the cited URL matches the page used, and no Cuenca URL was registered before.
  - Side note for later host research: this page is on Boston Children's Hospital's research site, although the record id has a mass-general-brigham prefix. The value names no host, so it is unaffected.
- **Fanning.** "Especially lipid homeostasis" comes from the heading "WE INVESTIGATE LIPID HOMEOSTASIS UNDERLYING NEURODEGENERATIVE DISEASE", which the locator names. It does not come from the paragraph. The new source's generic reuse line ("Homepage paragraph named in the locator") doesn't cover the heading.
  - Exact reuse for `org-page-mass-general-brigham-fanning-lab-home`: `Name, link and a short paraphrased self-description (homepage first paragraph of main content and the heading above it) only; no other page text.`
- **Yang.** Optional, not grounds to reject: "analysing" is UK spelling. Most dataset descriptions use US spelling, though a few UK spellings ("behaviour", "centred") already exist. If you want US spelling, the exact text is: `A lab that aims to improve diagnosis, treatment and prevention of Alzheimer's disease and related dementias by generating and computationally analyzing large-scale human biosample data.`

## Reused sources: exact widened reuse lines
Nine of the proposer's texts are confirmed as written. Jia's "(homepage paragraph)" is tightened to name its anchor. Each line keeps everything the current line allows.

| Source | Exact `reuse` |
|---|---|
| `lab-loc-mass-general-brigham-brastianos-lab` | Lab location city and state, and a short paraphrased self-description (homepage first full paragraph) only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-dettmer-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph of main content and its list of aims); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-edlow-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-eichler-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-hero-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage mission paragraph); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-hyun-sik-yang-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first full paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-jia-lab` | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage body paragraph beginning "Our laboratory integrates"); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-laboratory-for-neuroimaging-of-coma-and` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-li-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-site-mass-general-brigham-mempel-lab` | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage first paragraph of main content); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |

The other 4 new sources (Bennett, Bod, Cash and Cuenca) can keep the 87i-style reuse line. Each value uses only the paragraph its locator names.

## Holds
I did not re-check the three holds (Khalili, Image Guided Neurosurgery and Li tDR). Their stated reasons are consistent with earlier holds of the same kind.

## Scratch
All files are under <scratch>/reviewer-87m/:
- pages/: the 15 fetched pages, with meta.tsv.
- extra/: the Cuenca record URL fetch.
- compare.txt: paragraph context and copied runs for each value.
