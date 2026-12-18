# Batch 89e: academic-unit `description` from the unit's own About page (pass 2)

**Summary.** 8 proposals and 30 holds, covering the 38 ids in 89e-targets.json. The base is `428274a` (current HEAD), and all 38 records are `not_researched` there. Each value is one plain sentence starting "A" or "An", paraphrased from the unit's own About-type page. No value shares a run of more than 4 words with its page, apart from the proper names noted below. Each line has a new `org-page-<id>-about` source; no URL was already registered, so reused-sources.json is `{}`, and each URL is cited once. check_proposals.py passes. No git, record or sources.json changes were made.

## Method (89c method)
- **Fetching:**
  - I fetched the 38 homepages with curl and a generic User-Agent between 11:32:19 and 11:32:22 UTC, all HTTP 200.
  - From them I took the unit's own same-site About, Overview or Mission link, and fetched those 21 pages between 11:32:36 and 11:32:37 UTC.
  - 20 returned HTTP 200. harvard-government's link returned 404 and is held.
  - No page carried a challenge marker, and no browser was used.
- **Locators** name the page, the paragraph's position and its heading:
  - harvard-gsd: the paragraph follows a one-word "About" label.
  - harvard-hms-immunology: the department's "Welcome" page, linked from its homepage as "About".
- **Reading:** the six BU pages are read from their `<p>` elements with a regex. My tag-stack parser missed them, as it did the Squarespace pages in 87j.
- **Rules (reviews of 83d, 87j, 89 and 89c):**
  - No rankings, years, head counts, people's names or promotion. Dropped wording includes "top-ranked", "recognized leader", "pioneering", "strong research reputation", "change the world", the GSD founding year, BC Physics's head count, and BC Math's count of majors.
  - Missions and intended effects stay aims ("whose mission is", "works on"). harvard-gse's "who widen learners' opportunities" sits inside "whose mission is".
  - Parents are named only where the page names them: Boston College, Harvard, and BU's Chobanian & Avedisian School of Medicine. harvard-hms-dbmi's paragraph does not name HMS, so the value does not either.
- **Copied runs:** each value was checked against the page's full visible text, plus a regex text pass, with hyphens both joined and split.
  - Four values share a run of more than 4 words, and each of those runs is a proper name:
    - harvard-gse: "Harvard Graduate School of Education"
    - harvard-gsd: "Harvard Graduate School of Design"
    - bu-gms: "Chobanian & Avedisian School of Medicine"
    - bu-wheelock: "College of Education & Human Development"
  - Every other run is 4 words or fewer.

## Holds (30)
- **Only the parent's About page is linked (17):**
  - 5 Questrom departments link to Questrom's.
  - 4 BU College of Engineering departments link to ENG's.
  - 2 BU School of Public Health departments link to SPH's.
  - 2 Dana-Farber departments link to the institution's, and 1 to a giving page.
  - harvard-hbs-marketing links to HBS's.
  - harvard-seas-applied-math links to SEAS's.
  - harvard-hsph-molecular-metabolism links to the school's Mission page.
- **Opening is promotional, generic or vague (9):** bc-chemistry, bc-biology, bc-computer-science, bc-sociology, bu-questrom, bu-eng, harvard-eps, harvard-hsph-environmental-health, and harvard-hbs (which also opens with its founding year).
- **Not a description (2):**
  - bc-psychology-neuroscience: curriculum philosophy.
  - bu-sph: diversity statement.
- **No usable page (2):**
  - bu-bme: no text in the HTML.
  - harvard-government: About link returns 404.

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/au-about89e/
  - home/ and about/ hold the fetched pages.
  - *_meta.tsv hold the fetch metadata.
  - links.json and paras.json hold the extracted links and paragraphs.
  - tools/values.py and tools/gen89e.py are the scripts.
- No page text is stored in this batch folder.
