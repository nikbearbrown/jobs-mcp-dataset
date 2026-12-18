# Review notes: batch 87, lab `description` (own-site meta descriptions)

Reviewer: independent reviewer, 2026-12-18. I fetched every page again myself with curl and did not open the proposer's scratch folder. held.json (444) was not reviewed. This review changed nothing except this file and verdicts.jsonl.

## Summary

**61 accepted, 5 rejected (wording only, each with an exact replacement), 0 needs_more_evidence, 0 conflict.**

| Rejected line | Problem | Fix |
|---|---|---|
| harvard-university-whipple-lab | "control" for the tag's "influence": a strengthened claim | "affect" |
| mass-general-brigham-allegretti-lab | places the lab's work at BWH, but the tag places only the lab head there; record host unset | attribute the hospital to the lab head |
| mass-general-brigham-laboratory-for-sleep-and-digital-health | a 6-word copied run from the theme list; tag places the PI, not the lab, at MGH and HMS | reorder the list; attribute the hospitals to the lab head |
| mit-mtl | names MIT, but the tag names no host | drop "MIT" |
| northeastern-university-civic-a-i-lab | an 8-word copied run | reword |

The exact replacements are in section 4 and in <scratch>/reviewer-87/overrides.json. Re-propose them as 87b with the same sources and locators, or apply them directly if you prefer.

Every accepted value is faithful to its tag:
- It keeps only what the lab studies or does, plus a host where the tag gives one, and never contradicts the record's host.
- It drops promotional wording and people's names.
- No copied run is over 4 words, except proper names. Some of those are preceded by linking words or by a generic "lab at" or "an initiative of the".

## 1. Method

- **Fetching:** `curl -L --compressed` with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language` headers, with no contact details. One page at a time, 0.4 s apart, 2026-12-18 10:42:02 to 10:42:52 UTC. No browser and no sec.gov.
- **Results:**
  - All 66 returned HTTP 200.
  - No page had a challenge or CAPTCHA marker: none of cf-chl, "just a moment", sgcaptcha, "verify you are human", challenge-platform, Turnstile, g-recaptcha or hCaptcha.
  - Four landed through one same-site redirect: harvard-digital-reskilling-lab (trailing slash), harvard-segel-lab (www to apex), hks-growth-lab (to growthlab.hks.harvard.edu) and mass-general-brigham-riella-lab (www to apex).
- **Reading:** my own stdlib parser read `name="description"`, `og:description` and `twitter:description`. I confirmed that the tag each locator names is present and supports the value.
- **Copied runs:** I measured the longest word run each value shares with its tag. Text was lowercased, with punctuation stripped, "&" read as "and", and a hyphenated word counted as one word.
- **Field state:** at HEAD 265d664 (the base), all 66 records have `description` null, no evidence and `value_status.description` `not_researched`. HEAD was unchanged when I finished.
- **Format:** `scripts/check_proposals.py` passes ("66 candidate lines pass format checks").
- **Scratch files:** <scratch>/reviewer-87/ (pages/, tags.json, compare.txt, tools/, overrides.json).

## 2. The points the coordinator asked about

**Host checks.** Every host the values name comes from the tag and fits `subtype_details.host_organization_id`.
- BIDMC and HMS lines: host beth-israel-deaconess-medical-center.
- Harvard, Harvard Kennedy School and HSCRB lines: harvard-university, or unset.
- MGH and BWH lines: massachusetts-general-hospital or brigham-and-womens-hospital, or unset.
- MIT, Northeastern and Tufts lines: their own universities.

Specific cases:
- **Cui:** the name tag says Harvard, while the record host is BWH. The value names no host, so there is no conflict. Accepted.
- **Allegretti:** the record has no host. The tag says the lab head is a gastroenterologist at BWH, not that the lab sits there. The proposed value places the lab's work at BWH, so it is rejected for wording; the replacement attributes BWH to the lab head.
- **Benitez:** "AD or PD" is correctly spelled out as Alzheimer's and Parkinson's disease, in a neurodegeneration lab's mouse-model sentence. Accepted.
- **The three held host conflicts** (Kimmelman, Kim, Sampson) are not in proposals.jsonl. I did not re-review them.

**Redirects:**
- hks-growth-lab: lands on growthlab.hks.harvard.edu, the same Growth Lab and the same university. Accepted.
- harvard-segel-lab: www.segel.group goes to segel.group. That is the record's own site, titled "About - Segel Lab". Accepted.
- mass-general-brigham-riella-lab: www.leoriella.com goes to leoriella.com, the lab head's personal site. I accept it as the lab's official page:
  - it is the record's own `website_url`;
  - it has Lab, Research Projects and Publications sections;
  - both the tag and the visible page text speak for the lab ("Our lab studies…").

  A lab head's own site is how many labs in this dataset publish, and it speaks for the lab. If you want an institutional page instead, that is a policy change for every PI-run domain, not just this one.

**Truncated tags:** in each case the value uses only the complete part of the tag.
- riella (first sentence plus the complete "from … to …" phrase)
- civic-a-i-lab
- Williams single-molecule (first sentence and the complete part of the second)
- anthony (first sentence)
- boyce: its name tag is also cut off after the second sentence, and the value uses only the first. The proposer did not flag this.

Optional locator overrides that say so are in section 5.

**Thin values:** all four are accepted as thin but factual.
- **mit-media-lab:** an interdisciplinary research lab and its stated approach. It is not a slogan, but it names no field; an about-page description could replace it later.
- **dana-farber-cancer-institute-david-williams-lab:** the lab's main interest (blood-forming stem cell biology). The gloss "blood-forming" only defines the term.
- **harvard-government-performance-lab:** what the lab does (helps governments get better results for communities). The call to action is dropped.
- **mass-general-brigham-mentzer-lab:** the tag is a keyword line (surgical research, tissue morphogenesis and regeneration) plus the hospital, which matches the record host.

**Pages with several tags:** the choice is right in all six.
- **boyce:** twitter:description is a site default ("Visit the post for more."); the name tag is used.
- **brain-modulation and langenau:** og and twitter are cut-off copies of the complete name tag, which is used.
- **inspire:** og:description is a different spinal-cord-injury tagline; the name tag is the fuller statement and is used.
- **cui:** the name tag adds a welcome line placing the lab at Harvard; the value names no host.
- **self-assembly:** the name tag is empty; og:description is used.

## 3. Copying

Runs over 4 words in accepted values are only proper names, sometimes with linking words or a generic "lab at" or "an initiative of the" in front:
- Beth Israel Deaconess Medical Center (and Harvard Medical School)
- Massachusetts General Hospital and Harvard (Medical School)
- the Harvard Graduate School of Education
- the Department of Stem Cell and Regenerative Biology
- the Center for Drug Discovery and Translational Research
- the Middle East and North Africa
- the Center for International Environment and Resource Policy

Every other run is 4 words or fewer.

Two lines break the limit and are rejected:
- the LSDH theme list (6 words);
- the civic AI partners clause (8 words).

## 4. Exact replacements (rejected lines)

```json
{
 "harvard-university-whipple-lab": "A Harvard lab that studies what imprinted non-coding RNAs do in the brain and how they affect gene expression in neurons, with computational, cellular and biochemical methods.",
 "mass-general-brigham-allegretti-lab": "A lab doing clinical and translational research on inflammatory bowel disease and Clostridioides difficile infection, led by a gastroenterologist at Brigham and Women's Hospital.",
 "mass-general-brigham-laboratory-for-sleep-and-digital-health": "A cross-disciplinary research lab, led by a researcher at Massachusetts General Hospital and Harvard Medical School, that studies healthy aging, drawing on cohort studies, cardiovascular function, signal processing, and sleep and circadian physiology.",
 "mit-mtl": "A laboratory that advances nanoscale science and technology, with applications in communications, computation, energy, health, the environment and transportation.",
 "northeastern-university-civic-a-i-lab": "A research lab in Northeastern University's Khoury College of Computer Sciences that partners with communities, NGOs and governments on designing human-centred systems that use AI."
}
```

Each replacement's longest copied run is 4 words or fewer, apart from proper names.

## 5. Optional locator overrides (truncated tags)

The proposed locators name the right tag and are acceptable as written. These overrides also record that only the complete part was used. The `checked_locator` in verdicts.jsonl uses them.

```json
{
 "mass-general-brigham-anthony-lab": "homepage <meta property=\"og:description\">, first sentence only (the tag is cut off)",
 "mass-general-brigham-boyce-lab": "homepage <meta name=\"description\">, first sentence only (the tag is cut off)",
 "mass-general-brigham-riella-lab": "homepage <meta property=\"og:description\"> on the landing page https://leoriella.com/ (reached by redirect from the cited URL), complete part only (the tag is cut off)",
 "northeastern-university-civic-a-i-lab": "homepage <meta property=\"og:description\">, complete part only (the tag is cut off)",
 "northeastern-university-williams-laboratory-for-single-molecule-biophysics": "homepage <meta property=\"og:description\">, first sentence and the complete part of the second (the tag is cut off)"
}
```

## 6. Reuse lines

**The 33 new `org-home-*` entries are right.**
- 29 read: "Name, link and a short paraphrased self-description (page meta description) only; no other page text."
- 4 read "(page og:description tag)": riella, civic-a-i-lab, williams single-molecule and self-assembly. These are exactly the 4 new-source lines whose locator names og:description.
- All have source_type official_organization_page, checked_on 2026-12-18 and the title "<Lab>: lab website homepage".
- No id collides, and no URL (normalised) is already registered.

**The 33 reused entries need widening.** Each is cited by its own record only, and each by one line here. There are five kinds; exact new text for each:

| Sources | Current reuse | New reuse |
|---|---|---|
| 22 `lab-loc-*` (all name tag) | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (page meta description) only; no street address, room, phone or other page text. |
| 4 `lab-site-*`: harvard-child-centered-ai-lab, harvard-segel-lab, mass-general-brigham-boyce-lab, mass-general-brigham-the-kleinstiver-lab | Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (page meta description); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| 4 `lab-site-*`: harvard-mckinley-lab, harvard-university-lee-research-group, mass-general-brigham-oh-lab, mass-general-brigham-psychiatry-neuroimaging-laboratory | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media. | Host affiliation restated as an organization ID, and a short paraphrased self-description (page meta description); a short identifying phrase quoted in the locator; no other page text or media. |
| lab-site-mass-general-brigham-anthony-lab (og tag) | same as the row above | Host affiliation restated as an organization ID, and a short paraphrased self-description (page og:description tag); a short identifying phrase quoted in the locator; no other page text or media. |
| lab-site-harvard-university-bellono-lab | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text, contact details or media. | Host affiliation restated as an organization ID, and a short paraphrased self-description (page meta description); a short identifying phrase quoted in the locator; no other page text, contact details or media. |
| org-id-check-mit-jwafs | Official organization or campus name, website, and main location city and state only; no street address, phone or other page text. | Official organization or campus name, website, main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text. |

- **The pattern:**
  - For `lab-loc-*` and `org-id-check-*`, insert ", and a short paraphrased self-description (page meta description)" before " only;" and fold any "and" already in the list into a comma.
  - The `lab-site-*` lines have no " only;". Insert the phrase before the first ";" instead, folding an existing "and" the same way.
  - Say "page og:description tag" for anthony.
- **Timing:** three of the reused sources belong to rejected lines:
  - lab-loc-harvard-university-whipple-lab
  - lab-loc-mass-general-brigham-laboratory-for-sleep-and-digita
  - lab-loc-mit-mtl

  Widen them when 87b lands, or now if 87b follows straight away. The two new sources of rejected lines (org-home-mass-general-brigham-allegretti-lab and org-home-northeastern-university-civic-a-i-lab) are registered only when a line cites them.
- **How:** this is a direct edit to dataset/sources.json; the applier does not change registered entries.

## Files

- review/batches/2026-12-18/87-lab-description-own-site/verdicts.jsonl: 66 lines, in proposal order.
- review/batches/2026-12-18/87-lab-description-own-site/review-notes.md: this file.
