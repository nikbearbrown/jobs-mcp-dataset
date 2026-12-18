# Batch 31d: lab `subtype_details.host_organization_id` from the labs' own pages

**Summary.** I propose 7 hosts and hold 2 of the 9 leads in next-batch-targets.json (`then_lab_host_leads`). The base is `16d4fe5` (current HEAD). All nine records have a null host and status `not_researched` there. check_proposals.py passes. No git, record or sources.json changes were made.

**Before applying: all 7 reuse lines need widening.** Every line reuses the exact-URL source registered for that lab's description tonight; they are listed in reused-sources.json, and new-sources.json is `{}`. None of those reuse lines covers "host affiliation restated as an organization ID". Today they cover only a paraphrased self-description, plus city and state for the lab-loc entries. The seven sources are:
- `org-page-mass-general-brigham-surgical-planning-laboratory-spl-about`
- `org-page-mass-general-brigham-elia-lab-home`
- `lab-loc-mass-general-brigham-miyamoto-lab`
- `lab-loc-harvard-university-whipple-lab`
- `org-home-mass-general-brigham-brain-modulation-lab`
- `lab-loc-harvard-fishman-lab`
- `lab-loc-mass-general-brigham-laboratory-for-sleep-and-digita…` (the full id is in reused-sources.json)

## Method (batches 22 and 31)
- **Fetching:** each lab's cited page was fetched with curl and a generic User-Agent at 11:38:48 UTC. All returned HTTP 200, and none redirected except digital-reskilling (a trailing slash; that lab is held). I used no browser.
- **What counts:**
  - A host is proposed only where the page names the institution as the lab's own home: a statement about the lab ("a research laboratory in", "part of", "laboratory at", "re-established at") or the lab's own header.
  - The lab head's appointment alone does not count.
  - Each locator quotes a phrase of at most 8 words, and a script check confirmed each phrase is in the page text.

## Proposals
| Record | Host | Basis |
|---|---|---|
| surgical-planning-laboratory-spl | brigham-and-womens-hospital | About paragraph: a lab in BWH's Department of Radiology |
| elia-lab | massachusetts-general-hospital | Homepage: the lab is part of MGH's Center for Cancer Research and Department of Radiation Oncology |
| miyamoto-lab | massachusetts-general-hospital | Affiliation line under the lab name: MGH and HMS |
| whipple-lab | harvard-university | "The Whipple laboratory at Harvard University" |
| brain-modulation-lab | massachusetts-general-hospital | Re-established at MGH; page title "MGH Neurosurgery" |
| fishman-lab | harvard-university | The lab's page on the HSCRB department site; HSCRB is joint between Harvard FAS and HMS |
| laboratory-for-sleep-and-digital-health | massachusetts-general-hospital | Lab header: MGH · HMS |

**Lines to look at:**
- **Miyamoto and LSDH:** their headers name the hospital and Harvard Medical School together. I recorded the hospital, following the batch 31 Shin convention, and flagged each in `ambiguity`. Hold them if hospital plus HMS counts as two homes.
- **SPL:** the site header also lists HMS, but the paragraph itself names BWH.
- **Fishman:** this rests on the department site's lab page, not a sentence. The bio mentions of MGH are about the lab head.

## Holds (2)
- **allegretti:** BWH appears only as the lab head's workplace. Batch 87 rejected the same placement.
- **digital-reskilling:** Harvard appears only in the site chrome (the HBS AI Institute site and footer). No sentence or lab header names the lab's home.

## Files
- **Scratch folder:** <scratch>/host31d/
  - pages/ holds the fetched pages.
  - meta.tsv holds the fetch metadata.
  - tools/gen31d.py is the script.
