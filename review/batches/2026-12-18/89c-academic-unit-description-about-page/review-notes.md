# Batch 89c review: academic-unit `description` from the unit's About page

**Verdict: all 22 accepted.** No rejections, so no replacement values are needed. One source should be retitled before applying: `org-page-mit-global-languages-about` is the Mission page, but its title and reuse line say "About page". The exact text is below. HEAD moved during the review, but none of the 22 records was touched (details below).

## What I checked
- **Fetching.** I re-fetched all 22 cited pages with curl and a generic browser User-Agent, between 11:07:00 and 11:07:12 UTC on 2026-12-18. I sent no contact headers, used no browser and did not fetch sec.gov. Every page returned HTTP 200 with no redirect and no CAPTCHA or bot check. I also re-fetched the Global Languages homepage, at 11:09:30 UTC (HTTP 200).
- **Same site.** Each page sits on the record's own `website_url` site. For Tufts, `as.tufts.edu/<dept>/about` is under the record's `as.tufts.edu/<dept>`.
- **Cited paragraph.** I found each cited paragraph under the heading its locator names. In each case it is the first prose paragraph under the main heading (h1), or under the first section heading below it. Every clause of every value is supported by that paragraph alone. The only names added are the unit's or university's own name, as the page gives it.
- **Copied runs.** I compared each value with the page's visible text plus its meta tags, under two normalizations: hyphenated words joined into one, and hyphens split. The longest shared run is 4 words. Each 4-word run is either a subject term or proper name, or a short frame ("a wide range of", "is to understand how", "to be civic leaders"). Each line's reason names its longest run.
- **Content rules.** No value has a founding year, ranking, head count, person's name or promotional word. Missions and commitments stay aims ("whose mission is", "aims to"). No value has a street, room, ZIP, phone or email address, and neither does any other batch file.
- **Record state.** HEAD moved during the review: 1661c08 → c7b259a (26 labs) → 9b16a5f (8 research institutes). None of the 22 record files changed between base 61a2170 and HEAD 9b16a5f. Each still has `description` null and `value_status.description` = `not_researched`.
- **Sources.** No cited URL is registered in `dataset/sources.json` at HEAD, after normalizing scheme, `www.` and trailing slashes. No source id is registered either. Each URL is cited once, and `check_proposals.py` passes (22 lines).

## Points the coordinator asked about
- **mit-hst:** accepted. The page calls HST an "interdisciplinary educational program", and the record is that program, so calling it a program describes the unit itself. The record's `subtype_details.unit_kind` is `department`, taken from targets.csv, and the page does not support that. This does not affect the description, but `unit_kind` is worth a separate look.
- **bu-cas:** accepted. The page's title is "Arts & Sciences", and the word "college" appears nowhere on it. So "unit" is the correct choice.
- **harvard-hms-hcp:** accepted. The page says HCP "has the … ability" to foster careers and to build research ties: a present capability, not an aim and not a result. "Positioned to support" keeps it a capability, and the "rare" and "one of the few" wording is dropped.
- **tufts-biology:** accepted. The first sentence describes biology as a field, so leaving it out is right. The value rests only on the second sentence ("is dedicated to providing …").
- **bu-cas and harvard-seas (tagline first):** accepted. In both, the tagline is a separate short block directly under the heading, and the value uses only the prose paragraph after it. The locators say so.
- **mit-global-languages:** accepted. On the homepage, the only About link (nav text "About") points to `https://languages.mit.edu/mission/`, so this page is the unit's About target. The value uses only the opening paragraph under the h1 "Our Mission".

## Source edits to make before applying
For `org-page-mit-global-languages-about` in new-sources.json, keep the id, URL and source_type, and change these two fields:
- title: `Global Languages: unit website Mission page (linked as About from the homepage)`
- reuse: `Name, link and a short paraphrased self-description (Mission page opening paragraph) only; no other page text.`

The other 21 reuse lines are correct as written. For bu-cas and harvard-seas, "About page opening paragraph" is still accurate, because the tagline is not used.

## Optional, not required
- **tufts-epcshd:** the value reads "studies the lives of … through applied research and learner-centered teaching". The page says the department is committed to understanding those lives and is dedicated to applied research and learner-centered teaching. Studying through teaching stretches the page a little. A closer wording, with no run over 3 words: `A multidisciplinary department devoted to understanding the lives of children, families, youth and communities, with a focus on applied research and learner-centered teaching.`
- **tufts-math and mit-literature:** both follow their paragraph's sentence order closely. They pass the 4-word rule, so I accepted them as written.

## Scratch
- Folder: <scratch>/reviewer-89c/
- Contents:
  - pages/: the 22 fetched pages, extracted text, and meta.tsv
  - home/: the Global Languages homepage
  - compare.txt: paragraph-against-value comparison
  - changed.txt: files changed between base and HEAD
