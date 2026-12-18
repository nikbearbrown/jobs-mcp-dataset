# Batch 91 review: lab `description` from a later paragraph or another same-site page

Independent review, 2026-12-18. **Base:** `906f903`. **HEAD:** `97d02ac`, which changes only Boston College; none of the 39 lab records changed since the base.

## Summary
- **Accepted: 36.** Eight of them need a locator override, listed below.
- **Rejected: 2,** both on wording; reworded sentences are below.
  - `mit-media-lab-sculpting-evolution`
  - `umass-boston-ssl`
- **Needs more evidence: 1.** `mass-general-brigham-orefice-lab`: the page returned HTTP 521 on all three fetches.
- **Blocker for applying anything: all 26 new sources have a broken `title`.** Each title is a stringified Python dict, such as `"{'value': 'Diaz Cuadros Lab', 'evidence': [...]}: Faculty page"`. The exact replacement titles are below.
- `scripts/check_proposals.py` passes ("39 candidate lines pass format checks"). It does not check `new-sources.json`.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method
1. **Fetching.**
   - I fetched all 39 cited URLs once with curl between 17:50:07 and 17:50:48 UTC, using a generic desktop Chrome User-Agent. I sent no contact header, used no browser and did not touch sec.gov.
   - 38 returned HTTP 200 with no bot check.
   - Orefice (`mol.bio/faculty/2680`) returned 521 at 17:50:19, 17:51:13 and 17:56:45. In the same minute the other two mol.bio pages returned 200.
   - I also checked the record URLs that redirect. Each redirects in one hop to the cited URL:
     - `web.northeastern.edu/munoz` goes to `munoz.sites…`.
     - `web.northeastern.edu/berentlab/` goes to `berentlab.sites…`.
     - `www.neurorehablab.org/` goes to `neurorehablab.org/`.
2. **Locators.** I parsed each page twice with `python3 -I`: once with a stdlib HTML parser and once with BeautifulSoup. For each locator I found the anchor, its position among the `p` elements and the nearest heading. Where the two parsers count differently, or a reader would see something else, I wrote an override.
3. **Copying.** For every value I computed the longest run of words it shares with the page's whole visible text, including meta descriptions.
   - Hyphens and slashes were split and "&" was read as "and".
   - No value shares more than 4 words, apart from subject terms:
     - Booth's "monoaminergic G protein-coupled receptors" is 4 words with the hyphen joined.
     - Serrano-Pozo's "Alzheimer's disease, with a" is 4 words; the 5 in my tokenizer comes from splitting "'s".
4. **Content rules.**
   - No value has a person's name, a year, a count or a ranking.
   - Hosts: only Sloan BRL names one (MIT). Its cited paragraph names MIT, and `subtype_details.host_organization_id` is `mit`.
   - Aims stay aims: Neurorehabilitation, Sculpting Evolution, Autonomy & Intelligence, Geisinger and Altin-Yavuzarslan.
5. **Record state at HEAD.** All 39 records have `description.value` null and `value_status.description` `not_researched`. Each cited page is the record's `website_url`, its one-hop redirect target, or a page on the same site.
6. **Sources.**
   - No new source id or URL is registered in `dataset/sources.json`; I normalised slashes, `www` and the scheme before comparing.
   - All 13 reused ids are registered at the exact cited URL.
   - No cited URL appears twice.

## Points the coordinator flagged
- **mit-d-lab (h2 mission heading): counts.**
  - It is a complete one-sentence mission statement, set as the h2 directly under the page h1 "ABOUT". The body paragraphs that follow explain how the mission is pursued.
  - It is the page's own statement of what the whole lab does, and the locator names it so a reader can find it.
  - The new source's reuse line already says "mission statement set as the h2 heading".
- **Garcia socio-ecological lab (Welcome page h3): counts, but the locator needs fixing.**
  - The page sets its self-description as h3 text and has no other body paragraphs.
  - The statement is the sixth h3. The first five give the lab head's name, title, department, school and university. So "first h3 statement … the page's opening text" is wrong; see the override.
  - The site's h1, "Socio-Ecological Systems Dynamics Lab", is a variant of the record's name, not an identity conflict. The record's own `website_url` is this site's join-the-lab page.
- **Diaz Cuadros and Chakraborty (later sentences of an opening paragraph).**
  - **Chakraborty: fine as proposed.** Its last two sentences are the only ones about the group.
  - **Diaz Cuadros needs an override.** "What sets the pace of development in different species" comes from the earlier sentence beginning "How species-specific rates", which is outside the proposer's span. Add that sentence to the locator.
- **Language & Mind (a paragraph plus two text blocks): the locator points to the wrong paragraph.**
  - The first thing a reader sees under the h1 is a drop-cap block, also beginning "The Language & Mind Lab", that reads "studies how the mind works and how we (laypeople) think it does".
  - The cited paragraph ("… seeks to advance this debate …") is the second.
  - The two "text blocks" are `li` items in a `ul`.
  - The value is supported. The override and the reuse line now name the second paragraph and the two list items.
- **Seclab "eighth paragraph": the recount is correct.** The `p` elements before it are three photo captions, the tagline and three news items, so the cited one is the eighth. It is also the first and only paragraph under h2 "Research". An optional heading-relative locator is below.
- **Neurorehabilitation and Sloan BRL (mission paragraphs): both acceptable.** Each mission paragraph goes on to say what the lab actually does: the research lines for the Neurorehabilitation Lab, and facilities, recruitment and support for Sloan BRL. The aim is kept as an aim, and the leadership and promotional words are dropped.

## Locator overrides
Required:

```json
{
 "mass-general-brigham-diaz-cuadros-lab": "Faculty page, first paragraph of body text, beginning \"Even though early\" (under the heading \"Margarete Diaz Cuadros, Ph.D.\"): the question sentence beginning \"How species-specific rates\" and the sentences from \"The Diaz Cuadros lab\" to the sentence on the segmentation clock",
 "mit-lincoln-lab": "Homepage, paragraph under the heading \"Technology for National Security\", beginning \"MIT Lincoln Laboratory researches\"",
 "mit-media-lab-critical-matter": "Overview page, fifth paragraph of the overview text, beginning \"The Critical Matter Group at\" (the last paragraph before the heading \"CRITICAL MATTER RESEARCH THEMES\")",
 "mit-media-lab-sculpting-evolution": "Overview page, second paragraph of the overview text, beginning \"Our laboratory seeks\" (the last paragraph before the heading \"Sculpting Evolution in the news\")",
 "northeastern-university-biointeractive-design-laboratory": "Homepage, first paragraph of body text, beginning \"We design biology-mediated\" (under the opening heading that begins \"At Northeastern’s BioInteractive\")",
 "northeastern-university-copos-laboratory": "Homepage, first paragraph of body text, beginning \"Our group is broadly\" (under the heading \"Calina Copos\"), and the list of methods that follows it",
 "northeastern-university-language-and-mind-lab": "Homepage, under the heading \"Welcome to the Language & Mind Lab\": the second paragraph, beginning \"The Language & Mind Lab seeks\", and the two list items below it, beginning \"First, we explore\" and \"A second line\"",
 "northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab": "Welcome page, the h3 statement beginning \"We conduct cutting-edge\" (below the h3 lines giving the lab head's name, title and affiliation, and above the h3 beginning \"Through cross-disciplinary, participatory\")"
}
```

Why each is needed:
- **Lincoln.** The anchor "MIT Lincoln Laboratory" first matches a status banner. The paragraph does have a heading above it.
- **Critical Matter and Sculpting Evolution.**
  - "In this Group:" is a sidebar heading.
  - The ordinal counts image-credit lines, which gives 8 or 9 for Critical Matter and 5 or 6 for Sculpting depending on the parser.
  - Critical Matter's anchor also matches the opening paragraph, "The Critical Matter group envisions".
- **BInD.** The proposed locator quotes a 17-word heading in full, which is more page text than an identifying phrase.
- **Copos.** "Our group is" also starts three news items. "Mechanics-based" and "computational" come from the list after the paragraph, because the `li` elements close the `p` in a browser.

Optional, for clarity only (the proposed locators are not wrong):

```json
{
 "mass-general-brigham-walt-lab": "Homepage, first paragraph under the heading \"About us\", beginning \"The Walt lab\"",
 "northeastern-university-synergetic-media-learning-lab": "Homepage, first paragraph below the title line \"Welcome To Northeastern Synergetic Media Learning Lab\", beginning \"SMILE lab focuses\"",
 "northeastern-university-the-northeastern-university-systems-security-lab": "Homepage, first paragraph under the heading \"Research\", beginning \"Our lab has\""
}
```

If the Seclab optional override is used, change that source's reuse text from "homepage eighth paragraph of body text" to "homepage first paragraph under the heading \"Research\"".

## Reworded sentences for rejected lines
- **`mit-media-lab-sculpting-evolution`.** The page says tools for "precisely intervening in the evolution of ecosystems"; "steering" claims control over direction that the page does not state. Longest shared run: 3 words.
  `A lab that aims to explain why systems evolve as they do and to build tools for precise intervention in how ecosystems evolve, guided by interested local communities.`
- **`umass-boston-ssl`.** The page says "historically and currently excluded communities"; dropping "currently" narrows the meaning. "Climate justice" comes from the heading, so the reuse line below names the heading. Longest shared run: 2 words.
  `A climate justice lab that works across sectors, convenes collaborators and supports transdisciplinary research centered on and led by communities that have been and still are excluded.`

## New sources: required fixes
**Titles.** Replace all 26 `title` values with the following. Media Lab titles follow the existing `org-page-mit-media-lab-*` pattern. Earth Surface's double space is removed.

| Source | Exact `title` |
|---|---|
| `org-page-mass-general-brigham-diaz-cuadros-lab-home` | Diaz Cuadros Lab: Faculty page |
| `org-page-mass-general-brigham-feany-lab-home` | Feany Lab: Homepage |
| `org-page-mass-general-brigham-gazzaniga-lab-research` | Gazzaniga Lab: Research page |
| `org-page-mass-general-brigham-neurorehabilitation-lab-home` | Neurorehabilitation Lab: Homepage |
| `org-page-mass-general-brigham-ruvkun-lab-home` | Ruvkun Lab: Faculty page |
| `org-page-mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab-home` | The Developmental Risk and Cultural Resilience Lab: Homepage |
| `org-page-mass-general-brigham-walt-lab-home` | Walt Lab: Homepage |
| `org-page-mit-chakraborty-lab-home` | Chakraborty Lab: Homepage |
| `org-page-mit-d-lab-about` | MIT D-Lab: About page |
| `org-page-mit-media-lab-critical-matter-overview` | Media Lab: Critical Matter: Overview page |
| `org-page-mit-media-lab-sculpting-evolution-overview` | Media Lab: Sculpting Evolution: Overview page |
| `org-page-mit-sloan-behavioral-lab-about` | MIT Behavioral Research Lab: About page |
| `org-page-northeastern-university-altin-yavuzarslan-engineered-living-systems-lab-home` | Altin-Yavuzarslan Engineered Living Systems Lab: Homepage |
| `org-page-northeastern-university-autonomy-and-intelligence-laboratory-home` | Autonomy and Intelligence Laboratory: Homepage |
| `org-page-northeastern-university-biointeractive-design-laboratory-home` | BioInteractive Design Laboratory: Homepage |
| `org-page-northeastern-university-developmental-neuropsychobiology-laboratory-home` | Developmental Neuropsychobiology Laboratory: Homepage |
| `org-page-northeastern-university-earth-surface-systems-lab-home` | Earth Surface Systems Lab: Homepage |
| `org-page-northeastern-university-geisinger-laboratory-home` | Geisinger Laboratory: Homepage |
| `org-page-northeastern-university-ionescu-laboratory-home` | Ionescu Laboratory: Homepage |
| `org-page-northeastern-university-language-acquisition-and-brain-laboratory-home` | Language Acquisition and Brain Laboratory: Homepage |
| `org-page-northeastern-university-language-and-mind-lab-home` | Language and Mind Lab: Homepage |
| `org-page-northeastern-university-neurai-lab-research` | NEURAI Lab: Research page |
| `org-page-northeastern-university-peltier-research-group-home` | Peltier Research Group: Homepage |
| `org-page-northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab-welcome` | Socio-ecological Dynamics, Plant Ecology, and the Science-policy Lab: Welcome page |
| `org-page-northeastern-university-synergetic-media-learning-lab-home` | Synergetic Media Learning Lab: Homepage |
| `org-page-umass-boston-ssl-home` | Sustainable Solutions Lab: Homepage |

**Reuse lines to change.** The other 23 are right as written.

| Source | Exact `reuse` |
|---|---|
| `org-page-northeastern-university-language-and-mind-lab-home` | Name, link and a short paraphrased self-description (homepage second paragraph and the two list items below it, named in the locator) only; no other page text. |
| `org-page-northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab-welcome` | Name, link and a short paraphrased self-description (Welcome page h3 statement named in the locator) only; no other page text. |
| `org-page-umass-boston-ssl-home` | Name, link and a short paraphrased self-description (homepage first paragraph and the heading above it) only; no other page text. |

## Reused sources: exact reuse lines
- **Ten are as proposed in notes.md.** Each keeps every existing allowance and exclusion:
  - woo
  - drug-use
  - morris
  - serrano-pozo
  - raychauduhuri
  - petti
  - booth
  - mind-lab
  - ondrechen
  - the-northeastern-university (Seclab)
- **Two change.**
- **One is not applied:** Orefice is on hold until its page is verified.

| Source | Exact `reuse` |
|---|---|
| `lab-loc-mit-lincoln-lab` | Lab location city and state, and a short paraphrased self-description (homepage paragraph under the heading "Technology for National Security") only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-copos-laboratory` | Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text and the list of methods after it) only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-orefice-lab` | Not applied in this batch. Keep the current line until the Orefice line is verified. |

## Held lines: spot-check of 5
I re-fetched 5 held lines at about 17:56:59 UTC; all returned HTTP 200.

| Record | Finding |
|---|---|
| Beroukhim | Hold confirmed: truncated teasers run together with "more info", plus news items. |
| Neural Prosthetic | Hold confirmed: only project sections under their own h4 headings. |
| Ries | Hold confirmed: the only paragraph is about the lab head ("Prof. … is a marine biogeochemist …"). |
| Venkatachalam | **The hold reason is inaccurate.** The opening paragraph ends with a sentence on the lab's own work: "Our lab has contributed …" tools for whole-brain imaging at cellular resolution in freely behaving *C. elegans*, now being extended to calcium imaging and optogenetics. This is the same later-sentence pattern this batch accepts for Chakraborty. It is a candidate for a later pass, dropping the "first tools" claim. |
| Dai | The reason is accurate about paragraphs: background, then a template placeholder. But the h2 "Our lab's research focus on 3D bioprinting, Stem Cells and Vascular Bioengineering" states the lab's focus. If headings are accepted, as in D-Lab and Garcia here, it is a candidate for a later pass. |

I did not re-check the other 19 holds. That includes the 3 identity and host conflicts, which rightly stay with a person.

## Not changed
- I wrote only `verdicts.jsonl` and this file.
- I made no record, source, script or git change.
- Scratch folder: `<scratch>/reviewer-91/`. It holds:
  - `pages/`: the fetched pages
  - `meta.tsv`: fetch times, status codes and sha256
  - `items/` and `bs/`: the parsed blocks
  - `held/`: the spot-check pages
  - `bin/`: the parse, locate and run scripts
