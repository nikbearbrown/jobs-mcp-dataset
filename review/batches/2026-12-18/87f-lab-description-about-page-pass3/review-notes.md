# Review notes: batch 87f, lab `description` from About and Research pages (pass 3)

Independent reviewer, 2026-12-18.

## Result

- **All 17 lines accepted.**
- **One source-text fix before applying:** the new `org-page-northeastern-university-kimbro-lab-about` entry needs its reuse line to name the heading statement as well as the paragraph. The exact text is below.
- **Locators:** no override is needed.

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The base is `9b16a5f`, and HEAD is now `627eb16`. After `f62d583` came `627eb16` (89d, a Tufts academic unit).
- **What changed since the base.** `9b16a5f..627eb16` changes academic units, indexes, `sources.json` and receipts only. It touches none of the 17 records, and none of the 17 new source IDs or URLs has been registered since.
- **Field state.** At HEAD all 17 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "17 candidate lines pass format checks".
- **Schema.** All 17 records validate against `dataset/record.schema.json` in memory, with the value and evidence written in.
- **Sources.** Each cited URL matches exactly one entry, in `new-sources.json`. No exact, www or trailing-slash duplicate is registered, and `reused-sources.json` is empty.

## Fetches

- **Method.** I fetched each cited page once with curl, at 11:12:19–21 UTC:
  - generic desktop Chrome User-Agent, no contact details;
  - a new, empty scratch folder;
  - no browser, no sec.gov.
- **Results.** All 17 returned HTTP 200 at their own URL with no redirect. None had a challenge marker (`sgcaptcha`, "Just a moment", `cf-chl` or "verify you are human").
- **Reading.** I read each page's headings and paragraphs, skipping navigation, header, footer and scripts. The text each locator names is on the page and supports the value.

## The close checks

- **kimbro-lab: accepted.**
  - The lab's own one-sentence self-description is set as the page's heading. The paragraph directly under it gives the method: large-scale monitoring of patterns, then focused experiments on their causes.
  - Combining the two is faithful, and the locator says so.
  - The new source's reuse line names only the opening paragraph. Before applying, change `org-page-northeastern-university-kimbro-lab-about` to:
    **"Name, link and a short paraphrased self-description (Research page opening statement and the paragraph under it) only; no other page text."**
- **mit-ibm-lab: accepted.**
  - The paragraph defines the lab as a collaboration of researchers from MIT and IBM.
  - Naming them says who does the work. It does not name a host, so it fits `host_organization_id` mit; IBM is a partner, not a host claim.
  - Dropped: "strategic", "deep expertise", and the "reimagine … the next era of computing" sentence.
  - The locator's heading is promotional ("A Premier Academia-Industry Collaboration…"), but it only points to the place on the page; none of its wording is in the value.
- **Surgical Planning Lab: accepted.**
  - The paragraph says the lab is "a research laboratory in the Department of Radiology" of Brigham and Women's Hospital.
  - "A radiology research lab" names the field, not a host, so it does not conflict with the null `host_organization_id`.
  - Lead for a separate line: the same paragraph could support `host_organization_id` = `brigham-and-womens-hospital`, which is an existing record.
- **mit-nrl: accepted.**
  - Dropped: the 6 MW rating, "high performance", "second largest", "the only one located on the campus of a major research university", and "long and distinguished".
  - "Has supported" becomes "supports", for a facility that still operates.
  - The value keeps the interdepartmental-center status, the research reactor and the research areas.
- **okeke: accepted.**
  - The page writes "NETs formation" and never expands it.
  - The value keeps the page's term as "NET formation" and rightly does not expand it from outside knowledge; the proposer's expansion appears only in the ambiguity note.
  - The goal stays an aim, and the list of conditions is trimmed.

## Other lines

- **No people's names, years or promotion in any value.**
- **Aims stay aims:** kwon, reproduce, CORE (its claimed influence is softened to an aim), lewis and okeke.
- **Hosts.** Only mit-ibm and SPL mention an institution, both covered above. dang-lab's host is null, and its value names none.
- **Wording changes:**
  - rao: "murine" becomes "mouse".
  - lewis: "accelerated fMRI" becomes "fast fMRI", the term the same paragraph uses.
- **Copied runs.** I measured them in lowercase, with punctuation removed and hyphenated words split. Every run is 4 words or fewer; the 4-word runs are subject terms or plain phrases:
  - "computation and image analysis"
  - "MIT and IBM researchers"
  - "algorithms and quantum computing"
  - "an interdepartmental center that"
  - "geochemistry and environmental studies"
  - "how they function and"
  - "supporting and undermining democracy"
  - "two dimensional quantum materials"
  - "how degraded viewing conditions"
  - "studies large complex and"
  - "human neural circuit activity"
  - "multimodal imaging and analysis"
  - "conditions such as stroke"

## Reuse lines

- **16 new entries:** "Name, link and a short paraphrased self-description (<page> opening paragraph) only; no other page text." is right as written. Each names the page used: About, Research or Our Mission.
- **The kimbro entry:** change it as above.
- **All 17** have `source_type` `official_organization_page` and `checked_on` 2026-12-18.
