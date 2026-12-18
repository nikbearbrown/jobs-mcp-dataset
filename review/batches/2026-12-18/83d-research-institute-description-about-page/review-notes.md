# Review notes: batch 83d, research institute `description` from About pages

Independent review, 2026-12-18. HEAD is now `61a2170`. The two commits since base `8eb5392` (`f2d9eba`, `61a2170`) changed only academic units, receipts and batch 89b. None of the 28 target records changed.

## Summary

- **Accepted: 20.** Two of them need the locator overrides below: mit-cis and mit-imes.
- **Rejected: 8**, each with an exact replacement:
  - **Six for a year that belongs in `founded_on`:** boston-municipal-research-bureau, mass-taxpayers-foundation, northeastern-kostas, lincoln-institute, mit-ceepr and ragon. ragon also gets "run jointly by" softened.
  - **One for an aim stated as fact:** harvard-gse-digital-thriving.
  - **One for both:** mit-cs3.
- **No line is blocked.** Every page returned HTTP 200 with real content. None was a bot or challenge page.
- **Reuse line:** accurate for 16 sources. Exact narrower texts for the other 12 are given below.

Model agreement is not validation. Every verdict below comes from my own fetch and reading of the page.

## Method

1. **Fetch.** I fetched all 28 cited URLs myself, once each, with curl at 10:59:32 to 10:59:52 UTC. Each request used a generic browser User-Agent and followed redirects; there was no browser use and no sec.gov.
   - All 28 returned HTTP 200 with no redirect, at the cited URL.
   - One page matched a challenge-marker search: digital-thriving, whose match was an "access denied" string in a file-upload translation table. That is not a gate.
   - 21 html sha256 prefixes match the proposer's log. The other 7 differ: hks-ash, clp, wellman, ceepr, hms-bioethics, wyss and ragon. Their cited paragraphs are present and match the proposer's description, so the differences are dynamic page parts.
2. **Reading.** I parsed the pages with `python3 -I` in my own scratch folder. For each line I found the cited heading and paragraph, and checked that it supports every clause.
3. **Copying check.** I measured the longest shared word run against the whole page text, not only the cited paragraph, so it is a stricter count.
4. **Same site.** Every page is on the same host as the record's `website_url`; `bmrb.org` and `www.bmrb.org` count as the same host.
5. **Field state at HEAD.** All 28 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
6. **Sources.**
   - None of the 28 new source IDs is registered at HEAD.
   - None of their URLs is registered either, ignoring `www.` and a trailing slash. An empty `reused-sources.json` is right.
7. **Shape.** `scripts/check_proposals.py` reports "28 candidate lines pass format checks".
8. **Hosts.** Every host named in a value fits the record's `host_organization_id`, or that field is unset:
   - CBMM names Harvard only as a managing partner.
   - Wellman names Mass General Brigham and MGH, and its record host is massachusetts-general-hospital.
   - HMS is part of harvard-university.
   - ragon has no host and names its three parent institutions.

## Rejections, with exact replacements

| Record | Problem | Exact replacement |
|---|---|---|
| boston-municipal-research-bureau | "founded in 1932" (founded_on) | A research organization that studies Boston city government and advocates for stability in its tax policy, services and public education. |
| harvard-gse-digital-thriving | The mission ("Our mission is to create … resources that help people … thrive") is stated as an effect | A Harvard Graduate School of Education center for research and innovation, based at Project Zero, that aims to help people, especially young people, thrive amid technology. |
| mass-taxpayers-foundation | "founded in 1932" (founded_on) | A nonpartisan research organization that analyzes tax, fiscal and economic policy at the state and local level in Massachusetts. |
| northeastern-kostas | "set up in 2014" (founded_on) | A nonprofit research institution wholly owned by Northeastern University that works on national security problems. |
| lincoln-institute | "dating to 1946" (founded_on) | A private nonprofit operating foundation that researches land use, taxation and stewardship and recommends nonpartisan approaches to land issues. |
| mit-cs3 | "launched in 2024" (founded_on), and the page's purpose statement is stated as fact | An MIT School of Science center whose purpose is to advance sustainability science and to support decision-makers in industry, government and civil society. |
| mit-ceepr | "active since 1977" (founded_on) | An MIT center that studies energy and environmental policy and works closely with industry partners. |
| ragon | "founded in 2009" (founded_on); "run jointly by" overstates the page's "collaborative effort of" | A joint institute of Mass General Brigham, MIT and Harvard that aims to harness immunity to prevent and cure disease. |

Each replacement is the proposed sentence with only the fix applied. Copying check of the replacements, against the whole page:
- The longest run is 4 words or fewer, except two that are proper names:
  - digital-thriving: "Harvard Graduate School of Education".
  - ragon: the institute's own full name ("… Institute of Mass General Brigham, MIT and Harvard").
- mit-cs3: "purpose is to advance" and "support decision-makers in" are 4 words each.

The existing locators fit all eight replacements.

## Locator overrides (apply with `--locator-override`)

These are required for the two accepted lines below. The value is right but the locator names the wrong paragraphs.

```json
{"mit-cis": "About page, \"About\" opening paragraph and \"Programs & Priorities\" paragraph",
 "mit-imes": "About page, first two paragraphs under \"About IMES\""}
```

- **mit-cis.** The second paragraph is "Mission", which the value does not use. The country and area programs come from the third paragraph, "Programs & Priorities".
- **mit-imes.** Almost all of the value comes from the second paragraph. The first gives only "MIT".

## Lines the coordinator asked about

- **Two-paragraph values.**
  - edgerton, orc, wyss, lincoln and wellman: both cited paragraphs are needed and support the value.
  - digital-thriving: rejected for the aim (above).
  - cis: rejected locator, fixed by the override above.
- **Mission-style sources.**
  - hks-ash: the same page also states the mission as present activity. The ideas and practices for equal, inclusive, multiracial and multiethnic democracy are a concrete subject, not a slogan. "Working on" is fine. Accepted.
  - harvard-hms-bioethics: "works to build ethics into" keeps it as an aim. Accepted.
    - The value swaps the page's pairing: it says "medical education, professional training", where the page says "medical training … professional education". The meaning is the same.
    - Optional exact wording: "A Harvard Medical School center that works to build ethics into medical training, professional education, and laboratory and clinical research."
- **Pages other than /about.**
  - mit-cs3: `/centers-purpose`, the "Our Purpose" page.
  - mit-cctr: `/who-we-are`.
  - mgh-wellman: `/about_us`, headed "Who We Are".
  - All three are the institute's own self-description page on its own site.
- **Renderings.** All three are faithful:
  - mass-taxpayers-foundation: "Massachusetts" for "the state" and "the Commonwealth".
  - mit-dcm: "stand-alone" for "free-standing", and "answering to" for "reports directly to". "Vice President for Research" is a title, not a person's name.
  - ragon: "harness immunity" for "harness the immune system".
- **Other notes.**
  - mit-ccse: the value matches the line directly under "About CCSE", not the general definition of the field below it. Accepted.
  - mit-ssrc: the longest run is 5 words against the whole page, but 4 against the cited paragraph, and it is subject terms. Accepted.
  - mit-cis: its 9-word run is the list of world regions (proper names).
  - mit-imes: its 5-word run ("biomedical engineers and clinician-scientists") is subject terms.

## Reuse line

The proposed text, "Name, link and a short paraphrased self-description (About page opening paragraph) only; no other page text.", is accurate for 16 sources:
- bmrb, cbmm, cre, dcm, hks-ash, mass-taxpayers, kostas, ccse, ssrc, cspa, forsyth, ceepr, hms-bioethics, cyber, ragon and iglp.
- For clp, the "Mission" paragraph is the first content paragraph, so the generic text is acceptable there too.

For the other 12, the parenthesis names the wrong page or too little of it. Exact texts:

| Source ID | `reuse` |
|---|---|
| org-page-mit-edgerton-about | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |
| org-page-harvard-gse-digital-thriving-about | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |
| org-page-mit-orc-about | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |
| org-page-mit-imes-about | Name, link and a short paraphrased self-description (About page opening two paragraphs) only; no other page text. |
| org-page-wyss-about | Name, link and a short paraphrased self-description (About page opening paragraph and "Our Mission" paragraph) only; no other page text. |
| org-page-lincoln-institute-about | Name, link and a short paraphrased self-description (About page "Who We Are" and "Mission" paragraphs) only; no other page text. |
| org-page-mit-cis-about | Name, link and a short paraphrased self-description (About page "About" and "Programs & Priorities" paragraphs) only; no other page text. |
| org-page-mgh-wellman-about | Name, link and a short paraphrased self-description (About Us page, "Who We Are" opening two paragraphs) only; no other page text. |
| org-page-tufts-hnrca-about | Name, link and a short paraphrased self-description (About page "About the Center" paragraph) only; no other page text. |
| org-page-mit-cctr-about | Name, link and a short paraphrased self-description (Who We Are page opening paragraph) only; no other page text. |
| org-page-mit-cs3-about | Name, link and a short paraphrased self-description (Our Purpose page opening paragraph) only; no other page text. |
| org-page-harvard-hls-clp-about (optional) | Name, link and a short paraphrased self-description (About page "Mission" paragraph) only; no other page text. |

Optional title fixes:
- org-page-mit-cctr-about: "Center for Clinical and Translational Research: Who We Are page".
- org-page-mit-cs3-about: "Center for Sustainability Science and Strategy (CS3): Our Purpose page".

## Not checked or changed

- **The 20 held lines in `held.json`:** not reviewed. That includes mit-cisr, whose status question is the coordinator's.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`. No page text is stored here beyond short quoted phrases.
- **Scratch folder:** `<scratch>/reviewer-83d`.
