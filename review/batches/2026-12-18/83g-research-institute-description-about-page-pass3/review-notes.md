# Review notes: batch 83g, research-institute `description` (About page or homepage, pass 3)

Independent reviewer, 2026-12-18. HEAD `16d4fe5`; base `d4e9d3d`. The two commits in between touch academic units only, not these 16 records or their sources.

## Executive summary

- **14 accepted, 2 rejected**, each rejection with an exact replacement.
- **One locator corrected.** northeastern-barnett is accepted with a corrected `checked_locator`.
- **Eight reuse lines to widen before applying.** The exact texts are below.
- **No changes needed:**
  - The 8 new sources are correct.
  - Their IDs and URLs are not registered.
  - Each URL matches exactly one entry.

## Rejected (exact replacements)

| Record | Problem | Replacement value |
|---|---|---|
| tufts-hitachi | Two copied runs of 5 words that are not proper names: "global exchange of ideas on" and "innovation and technological change and". | A center of Tufts University's Fletcher School of Law and Diplomacy whose mission is to sponsor research and teaching and to encourage the worldwide exchange of ideas on how innovation and technological change are managed and on furthering economic and financial integration. |
| tufts-leir | Calls the unit "A center". It is the Leir Institute, and the page calls itself an institute. | An institute whose mission is to help practitioners and policymakers find more sustainable and fairer ways of responding to migration and the forces behind it, using a human security approach. |

- **Copied runs in the replacements:** apart from the school name, the longest runs are 4 words.
- **Sources and locators:** both replacements keep the proposal's source and locator.

## Accepted with a locator change

**northeastern-barnett.** The value follows the core-mission paragraph. That paragraph is the first one in the main content, after the in-page menu. The page header comes above it, with the h1 and a separate "center of excellence" paragraph, so the proposal's locator ("opening paragraph (no heading above it)") could send a reader to the wrong paragraph.

`checked_locator`: `Homepage, first paragraph of the main content, after the page header and the in-page menu (begins "The core mission of the Barnett Institute")`

## Reuse lines to widen in sources.json (exact text)

| Source | New `reuse` |
|---|---|
| org-page-mit-sloan-gcfp-location | Main location city and state, host-organization statement, and a short paraphrased self-description (About Us page Mission paragraph) only; no street address, phone or other page text. |
| org-page-mit-sloan-climate-policy-location | Main location city and state, host-organization statement, and a short paraphrased self-description (homepage opening mission paragraph) only; no street address, phone or other page text. |
| org-page-northeastern-barnett-location | Main location city and state, and a short paraphrased self-description (homepage core-mission paragraph, first in the main content) only; no street address, phone or other page text. |
| org-page-umass-boston-csr-location | Main location city and state, and a short paraphrased self-description (homepage opening paragraph) only; no street address, phone or other page text. |
| org-page-umass-boston-cpct-location | Main location city and state, and a short paraphrased self-description (homepage opening paragraph) only; no street address, phone or other page text. |
| org-page-umass-boston-cpm-location | Main location city and state, host-organization statement, and a short paraphrased self-description (homepage opening paragraph) only; no street address, phone or other page text. |
| org-page-umass-boston-gaston-location | Main location city and state, and a short paraphrased self-description (homepage opening paragraph) only; no street address, phone or other page text. |
| org-page-umass-boston-cwppp-location | Main location city and state, host-organization statement, and a short paraphrased self-description (homepage opening paragraph) only; no street address, phone or other page text. |

- **Why the MIT lines now name a host statement:** the "An MIT center" values state the host.
- **CPM and CWPPP:** these already had a host statement, which is kept.
- **Titles:** the titles still end "(location)". That is optional to change.

## Checks

- **Fetch.**
  - I fetched the 16 proposal URLs with curl at 11:38:42–46 UTC. I used a generic User-Agent and a new, empty scratch folder.
  - All returned HTTP 200 with no redirect.
  - There was no challenge marker, and no browser was used.
  - Page titles confirm the Tufts About, Mission and GDAE Overview pages, including tufts-css `?page_id=24` ("About") and the tufts-leir Mission page whose URL ends /about/.
- **Field state.**
  - At HEAD, all 16 records have `description` null, empty evidence and `not_researched`.
  - Each record validates against the schema in memory with the value inserted.
  - `check_proposals.py` passes.
- **Hosts.** Each named host fits `host_organization_id`:
  - MIT for gcfp and climate-policy (`mit`);
  - Tufts for hitachi (`tufts-university`);
  - UMass Boston for cwppp (`umass-boston`).
  - The other values name no host.
- **Dropped years.**
  - tufts-css drops the founding year that opens its paragraph.
  - Gastón drops its founding year.
  - Green Chemistry's year is in the next paragraph and is not used.
  - No value has a year.
- **Aims and promotion.**
  - Missions stay missions, and "works to" and "works toward" stay aims.
  - Promotion is dropped: "catalyst", "innovative", "unique", "trusted", "unparalleled", "cutting-edge", "center of excellence" and "growing".
- **Copied runs.** I checked against all parsed page text.
  - **Proper names:** the only runs over 4 words are the school names "Fletcher School of Law and Diplomacy" (6) and "McCormack School of Policy and Global Studies" (7). Both are proper names, which is fine.
  - **Hitachi:** it was the only value with other 5-word runs, so it is rejected above.
- **Minor, accepted.** Gastón's "the state's" follows the page; the same paragraph names Massachusetts.

Scratch folder: `<scratch>/reviewer-83g/`. It holds:
- `dl/`: the fetched pages;
- `paras.json`: the parsed paragraphs;
- `runs.json`: the runs for the proposals;
- `r2/runs.json`: the runs for the replacements;
- `fix.json`: the replacements.
