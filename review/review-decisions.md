# Schema review decisions for pass 01

[Claude Code audit](claude-code-schema-audit.md). The audit covered the generated contracts and validators, not the record data or deployed service.

- **No automatic precedence.** This pass only adds previously absent identity records. Exact CIK, same stable ID, or matching normalized name/alias blocks insertion and creates a hold in the receipt. A name match cannot merge records. No edit to an existing record is permitted. A priority order would not resolve conflicting statements about different effective dates, scopes or legal entities.
- **Subtype gap.** Keep the existing public academic-unit and healthcare-organization records intact. The older draft cannot model them yet. Do not project those types through that draft; align the templates before a cross-family importer.
- **Status, evidence and IDs.** Use a complete company template; set only evidenced values. Verify exact CIK and reviewed wrappers, prohibit candidate or disputed claims in this pass, require non-null record IDs in the validator, and regenerate counts. Preserve the ability to start a blank template without an ID. A future split should publish separate complete-record and blank-template contracts so a schema-only client cannot mistake a draft for a record.
- **Per-pass provenance.** Use dated receipts, pinned inputs and exact SEC CIK locators. Do not invent an extraction date for older evidence or rewrite the evidence schema before a narrowly scoped import. The receipt is not a release approval.
- **Later:** add structured conflict evidence and serving release gates before merging competing sources or exposing working material publicly. Do not conflate active job postings, registrants and employers.
