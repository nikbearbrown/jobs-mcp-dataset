# Review notes: batch 33, occupation `external_ids` (scheme `onet_soc`)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working files or the proposer's copy of the archive. I wrote my own checking code and ran it with `python3 -I`. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order. This review changed no dataset records, sources, receipts, scripts or git state.

## Result

| Verdict | Count |
|---|---|
| accepted | 1016 |
| needs_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

All 1016 lines are accepted. Each line adds one item to an occupation record's `external_ids`: `{scheme: "onet_soc", identifier: "<O*NET-SOC code>", jurisdiction: "US"}`. Every code and title matches a row of O*NET 31.0 `Occupation Data.txt`. The batch covers all 1016 rows of that file exactly once and all 1016 top-level occupation records exactly once.

One line has a provenance note but no problem: `web-and-digital-interface-designers`. That record's `facts.classification` is cited to `onet-interface-designers` (the O*NET OnLine page), not to `onet-31`. The new item is cited to the `onet-31` row, which I checked directly, so the line stands.

## Source as reopened

- Archive: `db_31_0_text.zip`, 13,183,034 bytes, from two routes:
  - copied read-only from `<research-cluster>/onet/31.0/db_31_0_text.zip`;
  - downloaded again from https://www.onetcenter.org/dl_files/database/db_31_0_text.zip on 2026-12-18.
- Both copies have SHA-256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. That matches the proposals' `release_or_version`, the cluster README, and the expected value.
- Member read: `db_31_0_text/Occupation Data.txt`, SHA-256 `63e6029d3d30ff5c7cf39b5304a733b77a409e01c65ae7095fe92f6d18d74a66`. It is UTF-8 with CRLF line ends. The header is `O*NET-SOC Code`, `Title`, `Description`.
- Rows: 1016, each with 3 tab-separated cells. There are no duplicate codes, and every code has the `NN-NNNN.NN` form. No title has leading, trailing or doubled spaces, and every title is ASCII.

## Rights

- The archive's own `Read Me.txt` says the O*NET 31.0 Database content is licensed under CC BY 4.0.
- The O*NET licence page (https://www.onetcenter.org/license_db.html, read 2026-12-18) says the CC BY 4.0 licence covers the downloadable files on the O*NET Database and Database Releases Archive pages. Its exceptions cover the Career Exploration Tools and other website content, not the database files. It asks that attributions name the exact version, for example "O*NET 31.0 Database".
- The batch reuses only codes and titles. The existing `onet-31` entry in `dataset/sources.json` already carries the USDOL/ETA attribution, the CC BY 4.0 basis and the version number. The proposals' `reuse_basis` ("O*NET CC BY 4.0; occupation code only") is correct.
- The licence page now names release 31.1, so 31.0 is no longer the current release. This batch, like the records' `facts.classification.release`, is pinned to 31.0. That is consistent, but I did not check whether 31.1 changes any code.

## Method

My script, `review33.py`, ran these checks on every line:

1. **Archive hash:** SHA-256 of the zip, compared with the expected value.
2. **Proposal shape:** validation against `proposals/proposal.schema.json` with format checking. Also:
   - `record_family` is `occupation`, `field_path` is `external_ids`, and `kind` is `field_value`;
   - `record_path` has the form `dataset/records/occupations/<slug>/record.json` (not a `roles/` subfolder), and the slug equals `record_id`.
3. **Source row:** the identifier is a row of `Occupation Data.txt`. The locator equals `Occupation Data.txt: <code> | <exact title>` character for character. The source URL equals the `onet-31` URL, and `release_or_version` names 31.0 and the archive hash.
4. **Target record:**
   - `entity_id` equals `record_id`, and `record_type` is `occupation`;
   - `facts.classification.value` is `{taxonomy: "O*NET-SOC", code: <identifier>, release: "31.0"}`, with status `populated`;
   - `display_name.value` equals the O*NET title exactly;
   - `external_ids` is `[]` and equals `current_value`;
   - `value_status.external_ids` equals `current_status` (`not_researched` in all 1016).
5. **Base commit:** all 1016 lines use `base_commit` `bbf4dca`. That was HEAD when I started. During the review, HEAD moved to `aaf73b5`, "Add careers routes for 7 universities and 8 healthcare organizations".
   - `git diff --name-only bbf4dca aaf73b5 -- dataset/records/occupations` lists no files, either outside or inside `roles/`.
   - The `onet-31` entry in `sources.json` is unchanged.
   - I re-ran the full check at `aaf73b5` and got identical verdicts.
   - `git status` shows no uncommitted changes under `dataset/records/occupations`.
6. **Item shape:** each item has exactly `scheme`, `identifier` and `jurisdiction`.
   - The scheme is `onet_soc`, which is in the occupation `external_ids` enum.
   - The identifier matches `^\d{2}-\d{4}\.\d{2}$`, the same pattern as `facts.classification.value.code`.
   - The jurisdiction is `US`.
   - I rebuilt each item as the apply script's append mode would, adding `evidence: [{source_id: "onet-31", locator}]` and `review_status: "source_checked"`. I validated it against the occupation `external_ids` item schema. I also validated the whole record with the item appended and `value_status.external_ids` set to `populated` against `dataset/record.schema.json`. All 1016 pass. As a control, the same validator rejects an item with a bad scheme and an item with no evidence.
7. **Coverage and uniqueness:**
   - the set of identifiers equals the set of 1016 codes in `Occupation Data.txt`, with none missing, none extra and none repeated;
   - record IDs and paths are unique;
   - the 1016 paths are exactly the 1016 top-level occupation records;
   - no record in the dataset already has an `onet_soc` or `soc` item.
8. **Second parse:** a separate script, `crosscheck33.py`, read the member from the downloaded copy using the `csv` module. It confirmed all 1016 (code, title) pairs from the locators. It also searched the raw bytes for each `\n<code>\t<title>\t`, and every one occurs exactly once.

The repository's own `scripts/check_proposals.py` also passes: 1016 lines pass the format checks.

Scripts and output are in a scratch folder that is not part of the repository: `<scratch>/reviewer-33/code/` and `<scratch>/reviewer-33/out/`.

## Jurisdiction

Existing `external_ids` use `jurisdiction: "US"` for U.S. national registries: `ipeds` (8 items) and `sec_cik` (69). They use `null` for global or internal schemes: `ror` and `work_lexicon`. O*NET-SOC is a U.S. Department of Labor taxonomy, so `"US"` follows the IPEDS convention.

## Judgement on the open design points

**Is `onet_soc` in `external_ids` a proper key, given that `facts.classification` already holds the code?** Yes, in my view it is a proper key and not a misuse of the field.

- The schema lists `onet_soc` as a scheme for occupation `external_ids`. `external_ids` is the one identifier interface that is the same across record families, so a consumer can resolve "O*NET-SOC 15-1252.00" the same way it resolves an IPEDS UNITID or an SEC CIK.
- These occupation records are O*NET-SOC occupations: one record per O*NET-SOC code, in a checked one-to-one match. So the code identifies the record itself, which is what an external ID should do.
- `facts.classification` is a different statement: which taxonomy and release the occupation belongs to. Keeping both is redundant, but the redundancy does a job.
- The cost is that the two copies could drift. Organizations keep their IPEDS and CIK numbers only in `external_ids` and in evidence locators, so this batch starts a new pattern where the same value sits in both a fact and an external ID.
- I suggest that `check_public_dataset.py` later assert that any `onet_soc` item equals `facts.classification.value.code`, or that the repository document which copy is authoritative.
- The item has no release field, so it relies on its `onet-31` evidence to pin the taxonomy version. If a later O*NET release renames or splits a code, both copies need updating together.

**Should a SOC 2018 `soc` item (the code without `.NN`) also be added?** No, not in `external_ids`.

- In 31.0, the 1016 O*NET-SOC codes collapse to 867 SOC codes. 76 of those SOC codes are each shared by two or more O*NET-SOC codes, 225 records in all. For example, 15-1211.00 and 15-1211.01 would both get `soc 15-1211`.
- A shared value is not an identifier of the record. On a `.01` child it would also wrongly say that the child is the whole SOC detailed occupation.
- Even on the 791 records where the SOC code is unique, the value adds nothing: it is the first seven characters of a code the record already holds. I did not check those seven characters against the BLS SOC 2018 list.
- If a SOC join key is needed, for example to join BLS OEWS or Employment Projections data, it is better derived from `facts.classification.value.code` at query time, or recorded as a crosswalk relation that states the match type (exact versus narrower).
- This is a view only. Nothing is proposed here.
