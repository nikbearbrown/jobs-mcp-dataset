# Jobs MCP overnight handoff — 2026-12-20

## Decision needed from Nik: none right now

You already approved publishing the branch. The 21 proposals are on GitHub for independent review. Nothing was merged or deployed.

### Questions for the reviewer

1. Are the eight recruiting links owned by the right department, and what hiring do they cover? Start with MIT MechE: does the faculty recruiting page replace a student career guide?
2. Do the four location sources identify actual unit offices rather than mailing addresses or shared campuses? Does Tufts Computer Science’s source establish Medford specifically?
3. Does the Brandeis link point to the Biochemistry department rather than the undergraduate major?
4. Can `catalog_version` describe the cited term archive, or must it describe the Bulletin in `catalog_url`? If the rule requires the Bulletin, leave all seven labels unknown until a pinned Bulletin edition is verified. If the rule is silent, flag that specific policy decision for Nik.
5. Does Microsoft’s official Azure Administrator Associate page confirm renewal every 12 months, separate from any exam schedule?

Record accept, revise, or hold for each proposal with a reason and source. Bring Nik only an unresolved policy choice or a specific action that needs his approval.

Status: 21 precise proposals on this branch, no accepted dataset or production changes. Primary organizational pages were opened; a separate reviewer still needs to reopen and adjudicate the proposals under CONTRIBUTING.md. Batch files are separated by family and field.

- Four academic unit headquarters candidates: BU Electrical & Computer Engineering, MIT DUSP, Tufts Computer Science and Tufts Biomedical Engineering. Their cited pages tie the city to a named physical location. Double check actual Medford locality for Tufts CS before accepting.
- One academic unit website correction: Brandeis Biochemistry department index, rather than the undergraduate major page.
- Held: BU Mechanical Engineering Contact calls its block a mailing address, not by itself enough; look for office directions or an exact building entry. HST and Khoury have multiple campuses; establish the main administrative office rather than assigning all records their first campus. Northeastern Movement Neuroscience Lab: the official institute directory still points to the legacy Tunik lab; the proposed migration target returned unavailable on direct verification. Leave unchanged unless the destination itself is accessible and matches the lab.
- Next: independently review all six batch files; prioritize the four office candidates and Brandeis correction. For further new evidence, look for unit-specific research hiring routes from the official department navigation and distinguish a department route from a university-wide jobs list.
- Do not infer vacancies, merge, or deploy from these proposals. Keep the baseline dataset and production distinct.

Second checkpoint: three official academic-unit recruiting pages, two upgrades from unchecked routes (BU ECE and MechE) and one department-level route (Tufts BME), preserving its shared parent route. None are treated as currently open jobs. Harvard SEAS already has its official hiring page, so no duplicate was proposed.

Third checkpoint (02:00 Eastern review run): five MIT unit recruiting routes. Four department-owned pages were promoted from unchecked route candidates in the proposal (Biological Engineering, Biology, EECS and Mathematics); MechE's existing careers page is a student career guide, so its proposed replacement is the unit's actual faculty recruiting page. Preserve distinctions between staff, academic, and joint routes. None of these proposals are claims about open requisitions. The five original unit pages and MechE's old link were reopened. Next: an independent reviewer should check the five routes and register the exact URLs in the source registry before a maintainer applies anything. Continue in another sparse family after this scoped set.

Fourth checkpoint (04:00 Eastern review run): seven MIT course catalog-version candidates from the official term-labeled Course 6 archive. All seven exact subject headings were checked, including the 6.1200J cross-list marker. This is a version label for the cited term-specific source only. If catalog_version must always refer to the separate live Bulletin in catalog_url, keep it unknown until a pinned Bulletin edition is validated. Held: the official 6.1210 and 6.1910 prerequisites include alternatives and/or instructor permission; do not convert them into a flat list of mandatory course IDs. Reviewer should evaluate scope before applying any of the seven proposals.

Fifth checkpoint (06:00 Eastern review run): one credential metadata candidate. Microsoft Learn's credential-specific Azure Administrator Associate page lists renewal every 12 months. Proposed one year, matching the existing certification schema convention; not an exam schedule. The exact named official page was reopened after discovery. No accepted dataset changes. Next highest-value review: the eight scoped departmental recruiting routes, starting with the MIT MechE student-guide replacement and the two verified BU routes.

## 08:00 Eastern handoff

Overnight queue: 21 candidate field updates to existing records (8 recruiting routes, 4 unit headquarters, 1 unit website, 7 course catalog-version labels, 1 certification renewal interval). Batch checkpoints: c09409e, 2a61386, bd47048, a902b57, and 9e51680. All 21 passed proposal format checks; the accepted dataset and indexes are unchanged relative to ea03118. Baseline validation passed with 3,420 records, 23 blank templates, and 1,683 evidence sources. At 08:00 this queue was local. Nik later approved publishing the review branch only. No PR, merge, or deployment followed.

Earlier public work: 25 lab headquarters were filled before this run, increasing coverage from 311 to 336 of 511 labs. The Worker health endpoint returned the v3 snapshot, jobs-mcp-pilot-2026-12-18-v3. The coverage tool request timed out, so do not infer that those newer GitHub location fields are served. Next: separately review the eight department recruiting routes, then revisit the withheld headquarters and the course catalog-version scope before applying changes.
