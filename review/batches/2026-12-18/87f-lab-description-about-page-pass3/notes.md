# Batch 87f: lab `description` from each lab's own About, Research or Overview page (pass 3)

**Summary.** 17 proposals and 120 holds, covering all 137 record ids in 87f-targets.json. The base is `9b16a5f` (current HEAD), and all 137 records are `not_researched` there. Each value is one plain sentence starting "A lab", paraphrased from the opening paragraph of a page that the lab's own homepage links to. No value shares a run of more than 4 words with its page's full text. Each line cites a new `org-page-<id>-about` source: none of the URLs is registered, so reused-sources.json is `{}`, and each URL is cited once. check_proposals.py passes. No git, record or sources.json changes were made.

## Method (as in 87d)
- **Homepages:** the 137 `website_url` pages were fetched with curl between 11:08:05 and 11:08:15 UTC, all HTTP 200. Requests used a generic desktop Chrome User-Agent with no contact headers. No browser was used, and no page carried a challenge marker (cf-chl, "just a moment", sgcaptcha, "verify you are human").
- **Linked pages:** a standard-library parser listed same-site links inside the lab's own path. About, Overview, "Who we are" and Mission links ranked first, then Research links. 96 homepages had one. Those 96 pages were fetched between 11:08:30 and 11:08:37 UTC, all HTTP 200 at their own URL.
- **Reading:** the first paragraph of 120 or more characters, outside nav, header and footer, was read along with the heading above it. The locator names the page and that heading, or says there is none.
- **Values:**
  - They say what the lab studies, with no people's names, no years and no promotion; aims stay aims ("aims to", "with the aim of", "whose mission is").
  - A host is named only for mit-ibm-lab ("MIT and IBM researchers"), because the paragraph defines the lab as that collaboration; its `host_organization_id` is `mit`.
  - The Surgical Planning Lab's page names a hospital radiology department. The value says "radiology" but names no host, because the record's host is null.
- **Copied-run check:** each value was compared with the page's full visible text, with hyphens both joined and split. The longest shared run is 4 words. Those runs are subject terms ("human neural circuit activity", "computation and image analysis") or plain frames ("an interdepartmental center that", "conditions such as stroke").

## Lines to look at
- **kimbro-lab:** the lab's one-sentence self-description is set as the Research page's heading, so the value uses that heading plus the method paragraph under it. The heading is a long sentence, so the locator describes it rather than quoting it.
- **mit-nrl:** the value drops the reactor power, size and "only one" claims. "Supports" stands in for the page's past-tense account of what the lab has supported.
- **okeke-laboratory:** "NET formation" is the page's own term.

## Holds (120)
| Reason | Count |
|---|---|
| No same-site About, Research or Overview link inside the lab's site (homepage opening not checked in the time box) | 41 |
| Linked page has no paragraph of 120+ characters readable without scripts | 36 |
| Linked page opens with one project, the field in general, the lab head, staff bios, a placeholder, a contact block, promotion, a programs list, or a different office | 36 |
| Fetched and read but not reworded in the time box (later-pass candidates: mit-chakraborty-lab, autonomy-and-intelligence-laboratory, lewis-laboratory, makowski-lab, ondrechen-research-group, simbiosys-lab, sociotechnical-equity-and-agency-lab) | 7 |

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/lab-about87f/
  - home/ and about/ hold the fetched pages.
  - home_meta.tsv and about_meta.tsv hold the URL, HTTP code, UTC time and sha256 of each fetch.
  - links.json and paras.json hold the extracted links and paragraphs.
  - tools/values.py, tools/gen87f.py and tools/runcheck.py are the scripts.
- No page text is stored in this batch folder.
