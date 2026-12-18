# Batch 89c: academic-unit `description` from the unit's own About page

**Summary.** 22 proposals and 64 holds. Together they cover the 86 records that batch 89 held because the homepage had no description tag (60) or only a school or university default tag (26). The four 403 sites were not in that set. All 86 records are still `not_researched` at base `61a2170`. That commit (89b) touched only five other records and sources.json, and none of my URLs or source ids clash with it. Every value is one plain sentence starting "A" or "An", paraphrased from the opening paragraph of the unit's own About page. None copies a run of more than 4 words from anywhere on its page. Each line cites a new `org-page-<id>-about` source; no About URL was already registered, so reused-sources.json is `{}`. Every URL is cited once. check_proposals.py passes.

## Method
- I found the About link in each unit's saved homepage from batch 84. It had to be on the same site, with link text or path containing about, overview, mission or "who we are". I used it only when it was the unit's own page, not the parent school's or university's.
- I fetched 45 About pages with curl and a generic browser User-Agent, between 11:00:27 and 11:00:32 UTC. All returned HTTP 200, and only one redirected (a trailing slash; that page was not used). I used no browser and no contact headers, and saw no CAPTCHA or bot check.
- Each value comes from the first paragraph under the page's main heading. The locator names the heading. Two pages (bu-cas, harvard-seas) have a one-line tagline before the paragraph, and their locators say so. For mit-global-languages, the homepage's "About" link goes to its Mission page, and the locator says that too.
- Dropped from the values: rankings, "premier" and "world-class" claims, head counts, founding years and people's names. Mission statements stay aims ("whose mission is", "aims to"). Spelling is US throughout.
- Copied-run check: each value was compared with the full visible text of its page, under two normalizations: hyphenated words joined into one word, and hyphens split into separate words. The longest shared run is 4 words. Runs of exactly 4 are subject terms or names, such as "materials science and engineering", "medical science and engineering", "political theory and philosophy", "mathematical and computational sciences" and "Schwarzman College of Computing", or short frames such as "a wide range of" and "to be civic leaders".

## For the reviewer
- **mit-hst:** the page calls the unit a program, and the record's unit is that program, so no program is being called the unit. The partner hospitals appear only in the second paragraph, so they are left out.
- **bu-cas:** the paragraph never says "college", so the value says "unit".
- **harvard-hms-hcp:** the page states an ability ("rare ability … to foster"). The value says "positioned to support", so it does not claim a result.
- **tufts-biology:** the paragraph's first sentence is about biology as a field. It is left out so that two separate statements are not joined.
- **harvard-hms-bcmp:** the paragraph does not name HMS, so the value does not either.

## Holds (64), as listed in held.json
- **40 have no unit-owned About page linked from the homepage:**
  - 9 Harvard Business School units link only to HBS's About pages.
  - 9 UMass Boston units link only to the university's About page.
  - 6 Brandeis departments link only to the university's About page.
  - 4 BU School of Public Health departments link only to the school's About page.
  - 3 Tufts medical-school departments link only to the school's About page.
  - 9 homepages have no About, Overview, Mission or "Who we are" page link at all.
- **6 About pages gave no self-description paragraph to a scripted read:** bu-cds, bu-dental, harvard-hms-neurobiology, mit-aeroastro, mit-dusp, mit-economics. They may render their text by script or in non-`<p>` blocks. They are worth a second look, perhaps with a browser.
- **8 open with something other than a self-description:**
  - slogans only: bu-camed, bu-pardee, mit-cee
  - staff and inclusion: bu-sargent
  - history and people's names: harvard-hms-cellbio
  - a contact note and a journal: mit-history
  - a diversity statement: tufts-gsbs
  - a commitment statement: tufts-as
- **4 are promotional or generic:** harvard-hls, mit-school-of-engineering, bu-ppb, and bu-vim (a welcome; the research description is in the second paragraph).
- **3 open by describing the field rather than the unit:** mit-anthropology, tufts-anthropology, tufts-sociology.
- **tufts-engineering** gave no paragraph to a scripted read.
- **tufts-commhealth** stresses the program's age and size, so it was held.
- **tufts-medicine was not attempted:** its own About link was found but not fetched in this batch.

## Files
- Scratch: <scratch>/au-about89c/
  - pages/: About pages
  - meta.tsv: URL, code, UTC time, sha256
  - links.json, paras.json
  - tools/values.py, tools/gen89c.py, tools/runcheck.py
- No page text is stored in this folder.
