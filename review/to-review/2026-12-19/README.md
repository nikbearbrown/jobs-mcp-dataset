# Jobs MCP dataset: overnight review queue, December 19, 2026

**Proposals only. Nothing in this folder changes the dataset.** Every line here is a proposer's candidate under [CONTRIBUTING.md](../../../CONTRIBUTING.md). A separate reviewer decides whether it becomes a record.

**Review status (2026-12-19).** All 12 `field_value` lines were reviewed:
- 11 were accepted and applied, as recorded in [review/batches/2026-12-19](../../batches/2026-12-19/review-notes.md).
- mit-csail `focus_areas` is held as needs_evidence.

The 16 `source_only` lines have not been reviewed and are not accepted records. The lines in this folder are kept as the proposer wrote them. `field_value` lines propose an exact value. `source_only` lines name a source that still needs checking. A careers route is not a vacancy.

All batches were written against dataset commit 8b9b1aba. `scripts/check_proposals.py` passes on each JSONL file. That checks format and scope only, not the evidence.

| File | Lines | Kind | Scope |
|---|---:|---|---|
| [01-startup-recruiting-routes.jsonl](01-startup-recruiting-routes.jsonl) | 4 | 3 field_value, 1 source_only | Company `recruiting_routes` |
| [02-startup-recruiting-routes.jsonl](02-startup-recruiting-routes.jsonl) | 4 | 1 field_value, 3 source_only | Company `recruiting_routes` |
| [03-lab-recruiting-routes.jsonl](03-lab-recruiting-routes.jsonl) | 6 | 3 field_value, 3 source_only | Lab `recruiting_routes` |
| [04-named-role-parents.jsonl](04-named-role-parents.jsonl) | 4 | source_only | New roles and their parent occupations, from the pinned O*NET 31.0 Job Titles table |
| [05-certification-renewal.jsonl](05-certification-renewal.jsonl) | 1 | field_value | Azure Administrator Associate renewal interval |
| [07-lab-focus-areas.jsonl](07-lab-focus-areas.jsonl) | 4 | field_value | Lab `focus_areas` from official lab pages |
| [08-degree-program-catalogs.jsonl](08-degree-program-catalogs.jsonl) | 5 | source_only | Degree-program catalog identity and URL |

Each JSONL file has a matching `.md` note with what was checked and what was left unknown. Two further files are not proposals:

- [06-pilot-search-coverage.json](06-pilot-search-coverage.json) and its note: read-only responses from the live pilot (snapshot `jobs-mcp-pilot-2026-12-18-v2`), recording what the served slice could and could not find.
- [09-boston-student-recruiting.md](09-boston-student-recruiting.md): four organization leads (MERL, Symbotic, MIT Lincoln Laboratory, Draper) with public links. Program eligibility quoted there applies to the named program only.

The run summary is [HANDOFF.md](HANDOFF.md). To promote a line, a separate reviewer reopens the cited source, checks the entity, scope and reuse basis, and records a decision. Only accepted lines go into a data change, with regenerated exports and `scripts/check_public_dataset.py` passing. The 2026-12-19 review followed this process.
