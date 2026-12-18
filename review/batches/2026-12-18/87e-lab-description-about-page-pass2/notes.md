# Batch 87e: lab descriptions from About or Research pages, pass 2

Base commit: `9b16a5fb580c3daf5dffe42e1ef9e35743ce24a1`. Proposer run 2026-12-18, 11:08–11:13 UTC (06:08–06:13 EST).

## Summary

- Targets: the 146 record ids in 87e-targets.json. All 146 were still `not_researched` with a null description at this base.
- **Proposed: 42 lines**, each from the lab's own About or Research page opening paragraph, reached from a same-site link on the lab homepage. 42 new `org-page-<id>-about` sources; 0 reused.
- **Held: 104.** 27 had no same-site About, Research or Overview link; 15 had a linked page with no paragraph text readable without scripts; 62 had a readable page that was not proposed (a topic or disease introduction, one study, a mission line, a figure caption, a biography, a donor note or placeholder text, or not reworded within the time limit).
- The 9 labs found usable but not reworded in 87d are all proposed here: Battelli, Stephenson, Aguirre, Lane, Spiegelman, Chowdhury, Van Allen, Parry and Shapiro.

## Method

Same as 87d. Each homepage and its linked page were fetched with curl and a generic browser User-Agent (no contact details in any header). No browser, no sec.gov, no amazon.com. No page showed a bot check. Values start with "A" or "An", run 11 to 25 words, name no people, carry no promotion or years, and keep aims as aims. A host is named only where the page names it, and none contradicts `host_organization_id`.

Copy check: the longest shared word run with the page's opening paragraphs was measured strictly (hyphens split). Runs of 5 or 6 words remain only where they are proper names or subject terms: Hale Center for Pancreatic Cancer Research (Aguirre), Harvard Graduate School of Education (Gaab), estrogen receptor-positive breast cancer (Shapiro), B-cell lymphomas and leukemias (Murakami). All others are 4 words or fewer.

No page text is pasted in these files. The reviewer can fetch each page from its source URL. No URL is cited twice.

`python3 scripts/check_proposals.py` passes on proposals.jsonl.
