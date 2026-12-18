# Batch 87g: lab `description`, the leftovers from 87f

**Summary.** 14 proposals and 34 holds, covering the 48 leftovers from 87f: the 7 pages read but not reworded, and the 41 labs with no same-site About or Research link. The base is `d6a4f34`, the current HEAD, and all 14 proposed records are `not_researched` there. Each value is one plain sentence starting "A lab". It shares no run of more than 4 words with its page's full text, apart from one proper name noted below. check_proposals.py passes. No git, record or sources.json changes were made.

## What was used
- **4 linked pages from the 7** (Research pages; source `org-page-<id>-about`): makowski, sociotechnical-equity, lewis-laboratory, simbiosys.
- **10 homepage opening paragraphs from the 41:** villani, galloway, fluid-interfaces, ubiwell, lee-parsons, grabowski, sayre, voxx, ghebremichael, cram.
  - Two homepage URLs are already registered and are reused (listed in reused-sources.json): `lab-site-mass-general-brigham-villani-lab` and `lab-site-mass-general-brigham-the-galloway-lab`.
  - The other 8 have new `org-page-<id>-home` sources with the reuse line "(homepage opening paragraph)". Each URL is cited once.
- **Redirects:** two homepage URLs redirect, and their locators name the final URL: ubiwell (to ubiwell.io) and sayre (to sayre.sites.northeastern.edu). The cited URL is the record's `website_url`.
- **Fetches:** these are the 87f copies, fetched with curl at 11:08:05–15 UTC (homepages) and 11:08:30–37 UTC (Research pages), about ten minutes before this batch. They were fetched with a generic User-Agent, all returned HTTP 200, and none carried a challenge marker. No browser was used.

## Rules applied
- **Hosts** are named only where the page names one and it fits `host_organization_id`:
  - ubiwell: Northeastern's Bouvé and Khoury colleges; the host is `northeastern-university`.
  - grabowski: Northeastern's Marine Science Center; the host is `northeastern-university`.
- **No people's names, years or promotion.** For example, "pioneering" is dropped for voxx and the lab head's name for grabowski. Aims stay aims: villani's "aims to" and lee-parsons' "with the goal of".
- **Copied runs:** each value was compared with the page's full visible text, with hyphens both joined and split. Every shared run is 4 words or fewer, except ubiwell's 5-word "Bouvé College of Health Sciences", which is a proper name.
- **Locators** quote the heading over the paragraph. Two do not, because their headings are long: grabowski's heading is a list of fields, and cram's is a long title, so both are described instead.

## Holds (34)
| Reason | Count |
|---|---|
| The homepage has no paragraph readable without scripts, and no About or Research link | 12 |
| Opens with one project or theme | 6 (autonomy, ondrechen, sim-lab, city-science, lopez, and petti's address block) |
| Opens with the field in general or background | 3 (sculpting-evolution, venkatachalam, biomechatronics) |
| About the lab head (biography or first-person welcome) | 2 (aramaki, developmental-neuropsychobiology) |
| Promotion, vision wording, history or goals list | 5 (lifelong-kindergarten, critical-matter, sloan-behavioral, lmp, and chakraborty as too vague) |
| Paragraph under a "Ph.D. Students" heading | 1 (socio-ecological) |
| Later-pass candidates (paragraph not first under its heading, or under a lab-head-name heading) | 5 (nehs, future-sketches, molecular-machines, viral-communications, vision-laboratory) |

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/lab-about87f/
  - tools/values_g.py and tools/gen87g.py are the scripts.
  - home_paras.json holds the extracted homepage paragraphs.
- No page text is stored in this batch folder.
