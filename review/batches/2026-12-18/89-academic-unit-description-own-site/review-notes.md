# Review notes: batch 89, academic-unit `description` (own homepage tags)

Independent reviewer, 2026-12-18.

## Result

- **32 accepted.**
- **5 rejected, each with an exact replacement:** harvard-hsph-hpm, brandeis-psychology, tufts-immunology, tufts-vet-idgh and bc-engineering.
- **Reuse lines.** The 18 reused org-page entries need widening; the exact text is below. The 19 new org-home entries are fine as written.

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The proposals' base is `3d6cf05`, and HEAD is now `8eb5392` (87c, lab descriptions).
- **What changed since the base.** `3d6cf05..8eb5392` touches none of the 37 records and none of the 18 reused sources. None of the 19 new IDs or URLs has been registered since.
- **Field state.** At HEAD all 37 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "37 candidate lines pass format checks".
- **Schema.** All 37 records validate against `dataset/record.schema.json` in memory, with the value and evidence written in.
- **Sources.**
  - Each cited URL matches exactly one entry across `sources.json` and `new-sources.json`.
  - The 19 new IDs are unused, and their URLs have no exact, www or trailing-slash duplicates.
  - The 18 `reused-sources.json` IDs carry the cited URLs.
- **Website URLs.** For northeastern-economics, -sccj and -socant, the record's `website_url` has no trailing slash while the cited URL has one. The cited URL is the registered org-page URL.

## Fetches

I fetched each URL once with curl, between 10:54:24 and 10:54:26 UTC:
- a generic desktop Chrome User-Agent with no contact details;
- into a new, empty scratch folder;
- no browser, and no sec.gov.

Results:
- All 37 returned HTTP 200.
- Only tufts-dental-bcts redirected, once, to the landing page that its locator names.
- No page was a challenge page: no "Just a moment" and no CAPTCHA page.
- Every tag the proposals use is present. 36 use `name="description"`; mit-philosophy uses `og:description`.

## The close checks

- **bc-engineering: rejected, with a fix.**
  - The tag describes the Human-Centered Engineering program, and the value calls the unit "an engineering program". The record is the Department of Engineering.
  - The same page makes the program the department's major: it names the chair of the Department of Engineering, and it says the program is housed in the Morrissey College.
  - Replacement: **"A department offering the Human-Centered Engineering program, which pairs engineering fundamentals with service experiences and project-based learning in a liberal arts setting."**
  - If the link from department to program should rest on more than the department's own homepage tag, hold the line instead. That would match the proposer's own reason for holding other lines ("a degree programme … described rather than the department").
- **northeastern-public-health: accepted.**
  - The tag's "Department of Health Sciences" is an older name for the same unit. The same page's title and heading say "Department of Public Health and Health Sciences", which matches the record.
  - The value does not carry the name.
- **tufts-immunology: rejected, with a fix.**
  - The aim is correctly kept as an aim. The problem is "developing targeted therapies": it turns the tag's "targeted development of novel therapeutics" (focused development) into the medical term "targeted therapies".
  - "centre" should also be "center": only 1 of the 1,428 existing descriptions uses "centre".
  - Replacement: **"A department with basic and translational research programs relevant to human disease, which aims to become a center for research on inflammation and for developing new therapies to treat and prevent immune-mediated diseases."**
- **mit-philosophy: accepted.**
  - The og tag is the About text, cut off in the middle of a list.
  - The value uses only the complete first sentence and the complete "standard fare" list (ethics, language, mind, metaphysics), and covers the cut with "among other areas".
  - Not naming MIT is right: the tag does not name it, and the record's host is `mit`.
  - The copied run is the department's name plus "half of the".
- **tufts-vet-idgh: rejected; a year does not belong in the description.**
  - Descriptions carry type, subject, place and parent. In batch 86, launch dates were dropped from company descriptions.
  - The record's `founded_on` is null, so the prose would hold a date that the structured field lacks.
  - Replacement, without the year: **"A department that takes a multidisciplinary approach to the health of animals, people and the global ecosystem, with expertise in wildlife, conservation and international medicine and in population health."**
  - If the year is wanted, propose `founded_on` = 2013 separately, citing this tag ("established in 2013").
- **mit-sloan: accepted.**
  - The tag reads like an encyclopedia lead, but it is the school's own homepage tag. It is factual and has no promotion.
  - The value keeps only the type, parent, place and degree levels.
  - The 9-word run is "of the" plus two proper names.
- **Dropped claims: all fine and accepted.**
  - bc-carroll: "among the world's leading business schools" and "rigorous, transformative".
  - mit-meche: "world-class", "pushes boundaries" and "creative solutions". The "original six courses" fact is kept from the tag.
  - harvard-radcliffe: "one of the world's leading centers".
  - harvard-hsph-epidemiology: "at the forefront" and "leading".
  - northeastern-socant: "Apply now!".

## Other rejections

- **harvard-hsph-hpm.** "health care systems safer, more efficient and" copies 7 words of the tag, and they are not a name. The proposer's count missed it.
  - Replacement: **"A department at the Harvard T.H. Chan School of Public Health that works to improve the safety, efficiency and equity of health care systems."**
  - The only run over 3 words is the school's name.
- **brandeis-psychology.** "whose small classes cover applied as well as basic psychology" joins two separate statements in the tag. Majors study both basic and applied areas; small classes give them chances to work with the faculty. The tag does not say the small classes cover both.
  - Replacement: **"A Brandeis University psychology department focused on basic scientific research, whose majors cover both the basic and applied sides of the field."**
  - The longest run is "on basic scientific research" (4 words).

Each replacement keeps the proposal's locator.

## Copied runs

I measured runs in lowercase, with punctuation removed and hyphenated words split; that split makes my counts a little higher than the proposer's.
- **Runs over 4 words on accepted lines are all proper names:**
  - the Harvard T.H. Chan School of Public Health (epidemiology, nutrition, sbs);
  - the Department of Linguistics and Philosophy (mit-philosophy);
  - the Massachusetts Institute of Technology and Cambridge, Massachusetts (mit-sloan);
  - the Tufts University School of Dental Medicine (tufts-dental-bcts).
- **mit-meche:** "analysis with hands-on discovery" is 5 words with the hyphen split, and 4 when "hands-on" counts as one word.

## Reuse lines

- **18 reused `org-page-<id>-home` entries.**
  - For 17 of them, change "Name, link, and the unit's city and state only; no street address, room, other page text or contact details." to:
    **"Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details."**
  - For `org-page-mit-philosophy-home`, use the same text with "(page og:description tag)" in place of "(page meta description)".
  - Widen the reused lines of the accepted records with this apply: 16 of the 18. Widen `org-page-brandeis-psychology-home` and `org-page-harvard-hsph-hpm-home` when their replacements are applied.
- **19 new `org-home-<id>` entries.** "Name, link and a short paraphrased self-description (page meta description) only; no other page text." is right. Every new-entry line uses `name="description"`.
  - Title, `source_type` and `checked_on` have the same shape as the batch 83 org-home entries.
  - `org-home-tufts-dental-bcts` registers the cited URL, before the redirect, which is correct; the locator names the landing page.
  - For the three rejected lines on new sources (tufts-immunology, tufts-vet-idgh, bc-engineering), register their entries when the replacements are applied.

## Evidence locators

`checked_locator` in each verdict line is the proposal's locator, unchanged.
