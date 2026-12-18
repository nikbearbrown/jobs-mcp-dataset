# Batch 89e review: academic-unit `description` from About-type pages (pass 2)

**Verdict: all 8 lines accepted.** I am not rejecting any line, so there are no replacement values. No source edits are needed either.

## Checks
- **Fetching.** I re-fetched all 8 cited pages on 2026-12-18 with curl and a generic browser User-Agent, between 11:35:13 and 11:35:17 UTC. Each returned HTTP 200, with no redirect and no bot check. I used no browser and sent no contact headers.
  - I also fetched two homepages:
    - The bu-wheelock record's website_url, https://www.bu.edu/sed/, redirects in 2 hops to https://www.bu.edu/wheelock/.
    - The immunology homepage's two "About" nav links both go to /welcome.
- **Same site.** Each page is on the unit's own site, under the record's website_url path:
  - The BC pages sit at `.../departments/<dept>/about.html`.
  - Wheelock's sits on the site that its website_url redirects to.
- **Support.** Every clause of every value is in the cited paragraph. The parent is named only where the paragraph names it:
  - Boston College in bc-physics and bc-math.
  - Harvard in the GSE and GSD names.
  - BU's Chobanian & Avedisian School of Medicine in bu-gms.
  - Boston University in bu-wheelock.
- **Copied runs.** I checked each value against the page's visible text and meta tags, with hyphenated words both joined and split. Every run over 4 words is the unit's own proper name:
  - "Harvard Graduate School of Education" (5)
  - "Harvard Graduate School of Design" (5)
  - "Chobanian & Avedisian School of Medicine" (6)
  - "college of education and human development" (6)

  The 4-word runs are names or subject terms: "Boston College mathematics department", "number theory representation theory", "urban planning and design" and "PhD and master's programs". Every other run is 3 words or fewer.
- **Content rules.**
  - No value has a year, ranking, head count, person's name or promotional word.
  - Missions stay missions (immunology, gse).
  - No batch file has a street, room, ZIP, phone or email.
- **Record state.** HEAD is d4e9d3d. Since base 428274a, 724295f changed labs and d4e9d3d added the handoff and queue. None of the 8 records was touched. Each still has `description` null and `value_status.description` = `not_researched`.
- **Sources.** No cited URL is registered after normalizing, and no source id is registered. Each URL is cited once, and `check_proposals.py` passes. Each reuse line names its page and paragraph: About, About DBMI, Welcome (mission paragraph), About (mission paragraph) or About first full paragraph.

## Points the coordinator asked about
- **harvard-gsd.** Accepted. The bare "About" `<p>` label before the paragraph is not prose. The value uses only the paragraph after it. The year 1936 is not in the value. "Pioneering" and the aim clause about making "a resilient, just, and beautiful world" are dropped.
- **harvard-hms-immunology.** Accepted. I confirmed that the homepage's "About" link points to /welcome. The source's title and reuse line already say "Welcome page", so no change is needed.
- **Long name runs.** Accepted in all four cases. Each long run is exactly the unit's own name and nothing more; no surrounding words are copied.
- **harvard-gse, "who widen learners' opportunities and outcomes".** This phrase depends on "whose mission is to train …", so it describes the leaders the school aims to train. It does not claim a result, and it stays an aim.

## Scratch
- Folder: <scratch>/reviewer-89e/
- pages/ holds the 8 fetched pages, with meta.tsv.
- home/ holds the two homepages, with meta.tsv.
