# Jobs MCP overnight handoff | Dec 19, 2026, 8 a.m. ET

Local branch: review/2026-12-19-overnight; upstream base 8b9b1aba3ef9ed963147ef97769ce37dddd2df6c. Evidence checkpoints 9dd17f32 through 05658056. There are seven JSONL batches with 28 proposals (12 exact field candidates, 16 source-only) plus the separate pilot audit and four Boston student recruiting leads. No accepted dataset files changed. Nothing pushed, merged or deployed in this run.

| Batch | Count | Scope |
|---|---:|---|
| 01–02 | 8 | Startup recruiting routes: 4 exact, 4 source-only |
| 03 | 6 | Lab recruiting routes: 3 exact, 3 source-only |
| 04 | 4 | Named-role parent links from the pinned O*NET 31.0 Job Titles table; source-only |
| 05 | 1 | Azure Administrator Associate renewal; exact candidate |
| 07 | 4 | Lab focus areas from official lab pages; exact candidates |
| 08 | 5 | Official MIT/Northeastern degree-program catalog leads; source-only |

Batch 06 captured the live pilot v2: 1,066 organizations served, 230 with careers routes, 598 with locations, only 2 with searchable topic tags. No current vacancies, role/occupation details, or sponsorship eligibility served. Data science returned no match in the pilot, not proof there are no opportunities. Batch 09 separately collected MERL, Symbotic, MIT Lincoln Laboratory and Draper student recruiting evidence.

Validation: check_proposals.py passed all 28 rows, format and scope only. check_public_dataset.py passed: 3,420 JSON records, 23 templates, 1,664 sources; JSONL matches. git diff --check passed. Pending independent reviewer decisions and promotion into accepted data.

Next: reopen and review the three exact lab recruiting candidates in Batch 03, then Batch 07 and verify the server projection. Keep time-limited postings separate from durable recruiting routes; check destination/ownership for source-only recruiting links; check O*NET title duplicates across parents; verify degree campus variants. Only promote and push verified records after regenerating exports and rerunning checks.
