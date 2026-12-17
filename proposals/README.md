# Proposals only

This directory defines the intake format. Accepted facts live in `dataset/records/`. Proposals go to a GitHub issue using **Field evidence proposal**, or are handed to a maintainer as JSONL. They are never imported automatically or served to MCP clients.

Use one JSON object per candidate field. Use `source_only` when a promising source still needs checking and `field_value` only for a precise value or supported correction. Preserve an existing record's exact relative path and ID. New entities need a separate identity-resolution proposal, not a guessed ID in a field batch. For corrections cite the exact old value and the new evidence; the reviewer decides. If no value can be verified, leave the dataset unchanged. Don't treat unknown as none, or propose a zero as a placeholder.

The starter slice is **organization legal names**: up to 20 existing organization records with `value_status.legal_name` set to `unknown` or `not_researched`. Use the exact organization’s incorporation record, filing identifying the issuer, or official legal disclosure. EDGAR display name, website brand, funding and employer status are different claims. Continue one slice at a time through organizations, occupations, roles, skills, knowledge, abilities, technologies, experience, degrees/programs, courses and credentials, as the schema and coverage support. Use `source_only` for e.g. a relevant table or registry not yet checked for the exact row.

Validate format locally with `python3 scripts/check_proposals.py my-proposals.jsonl`. This is a syntax and scope check, **not** evidence verification. The reviewer must open each source and verify it.
