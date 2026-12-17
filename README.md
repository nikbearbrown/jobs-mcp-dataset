# Jobs MCP Dataset

Public research dataset for evidence-backed, machine-readable Jobs MCP records. This repository does not deploy a server, publish a job feed, or accept personal profiles.

- [Actual JSON records](dataset/records/) and [bulk JSONL](dataset/records.jsonl)
- [Record counts and paths](dataset/manifest.json), [coverage by field](dataset/coverage.json), and [sources](dataset/sources.json)
- [Working record contract](dataset/record.schema.json) and [blank templates](dataset/templates/)
- [Broader draft contract](schemas/review-record-v0.2.schema.json) and [review templates](schemas/review-templates/); these are for schema review, not the serving contract.
- [Field-by-field plan](review/PASSES.md)

The source is pinned to the existing [public dataset](https://github.com/nikbearbrown/jobs-humanitarians-ai/tree/d16542f22bb03626d40b7a7e054f64c82823bf7f/dataset) and the [private review schema and records](https://github.com/nikbearbrown/jobs-mcp-review/tree/de1fea4171a9ccc51dd69267434788b6dea5291f/review-data/v0.2). This working repository adds only explicitly mapped, source-checked fields. Search leads, candidate relations, private notes and unreviewed links stay in their source workspaces. See individual receipts for precisely what entered the dataset and what was held.

## Validate

```sh
python3 -m pip install jsonschema
python3 scripts/check_public_dataset.py
```

See [Contributing](CONTRIBUTING.md) to propose source-backed field values. Use the [research prompts](prompts/) for Claude Code, Grok, Muse and independent review. Proposals are separate from accepted records.
