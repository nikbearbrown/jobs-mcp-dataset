# Contribute evidence to the Jobs MCP dataset

**Suggest → independently verify → update.** A suggestion is not an accepted fact.

1. **Proposer:** Choose one entity family and one field per batch. Start from the [manifest](dataset/manifest.json), [coverage](dataset/coverage.json), and [record schema](dataset/record.schema.json). Use a prompt below. Submit the output through the GitHub **Field evidence proposal** issue template or hand the JSONL to a maintainer. Do not open a data-changing PR as a proposer. Do not submit secrets, personal details, restricted links, raw files or evidence copied without permission.
2. **Separate reviewer:** Reopen the original evidence independently, verify exact entity, scope, dates, reuse rights, and proposed JSON value, and check existing values. Mark each line accepted, needs-evidence, conflict, rejected, or duplicate. Keep ambiguous and conflicting items out of accepted records; never let search output write straight into the dataset.
3. **Update:** The reviewer may prepare a PR from the current main branch, containing only accepted changes, eligible source references, regenerated JSONL, manifest and coverage, and a review receipt referencing the proposal issue. A maintainer reviews the diff before merge. This policy does not authorize merging any pending proposal or change GitHub permissions.

[Proposal format and starter slice](proposals/README.md) · [Copyable prompts](prompts/) · [Field-by-field plan](review/PASSES.md)

## Data and reuse

Source evidence and reuse terms are recorded by source in `dataset/sources.json`; follow the terms for each input. Public access to this repository does not grant rights to third-party source material. This data is a research reference, not live vacancy inventory or employment verification.
