# Company Wikidata QID from SEC CIK review notes (batch 72), 2026-12-18

## Summary

I accepted all 38 lines. Each one adds a `wikidata` item to a company's `external_ids`.

- **Each join checks out.** Each CIK is on exactly one Wikidata item, also counting unpadded forms and deprecated statements. Each label names the record's company, and no QID is already on the dataset.
- **The Snowflake hold is right.** Its CIK is on two items, Snowflake Inc. and Castor Maritime.
- **The source entry is acceptable.** "Snapshot" is a loose fit for a live query service. Keeping the raw result in the batch folder would make it true.
- **On check 6.** A P5531 match alone is weaker than batch 51's two-way ROR-plus-Wikidata method. It is enough here because I also checked names, uniqueness at every rank, and that each item is a company that still exists.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state. I did not fetch sec.gov. I used Wikidata only through WDQS, with a generic browser User-Agent. HEAD was `6bc2bdc` when I checked; base is `47d342d`, and none of the 38 records changed in between.

| Lines | Accepted | Needs evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 38 | 38 | 0 | 0 | 0 | 0 |

## Queries (all at https://query.wikidata.org/sparql, 2026-12-18)

| Query | Time (UTC) | Rows | sha256 |
|---|---|---|---|
| `wikidata-query.rq` as given (68 CIKs) | 09:31:09 | 40 | `b3c2752254a54dfca77999d26ca418525e2ea4d09b43a355a9215412a256271e` |
| Wider: padded and unpadded CIKs, P5531 at every rank, P31, CIK count per item | 09:31:12 | 39 items | `8775e3cc…` |
| Second CIKs on Teladoc and CrowdStrike items | 09:31:56 | 4 | — |
| Descriptions, inception, dissolution and official name (P1448) of the 38 items | 09:32:20 | 38 | — |

- **My sha256 for the given query differs from the proposer's.** Theirs is `c6eace05…` at 09:25. The content is the same: 39 CIKs have an item, 40 rows in all, the 38 used rows plus Snowflake's two. Every (item, CIK, label) row equals `wikidata-rows-used.json`. WDQS does not promise a stable row order, so the hash alone cannot be reproduced. (For batch 70 my hash happened to match exactly.)

## Checks

1. **Unique item per CIK.** All 38 pass.
   - Each CIK maps to one item at normal rank, in both the 10-digit and the unpadded form.
   - Two items carry a second CIK: Teladoc (Q20715093) has 0001362953, and CrowdStrike (Q24890758) has 0001837270. No dataset record has either one, and the CIK-to-QID direction used here is still one-to-one. I did not check what those CIKs are, because that would need sec.gov.
2. **The label names the company.** All 38 pass.
   - The labels are brand names or full names: "Amazon", "Nvidia", "AMD", "Teladoc", "Meta Platforms", and so on.
   - 15 items also carry an official name (P1448) equal to the SEC registrant. Examples are "Advanced Micro Devices, Inc.", "NVIDIA Corporation", "CrowdStrike Holdings, Inc.", "Broadcom Inc." and "Amazon.com, Inc.".
   - Every item is an instance of business or public company, or similar, and none has a dissolution date.
   - Broadcom was the one to watch, because old Broadcom Corporation and today's Broadcom Inc. are different registrants. Q790060's official name is "Broadcom Inc.", which matches CIK 0001730168.
   - Twilio and Teladoc items are also typed "website". They are still the company items.
3. **No QID is already on the dataset.**
   - None of the 38 QIDs is on any record's `external_ids`, and none appears anywhere in any record file. The dataset now has 33 other QIDs, all from batch 51.
   - No other record shares any of these CIKs.
4. **current_value matches HEAD.** For all 38, `external_ids` at HEAD equals `current_value`: the single `sec_cik` entry. `value_status.external_ids` is `populated`. The apply script appends the new item and skips exact duplicates.
5. **Source entry `wikidata-query-service`.**
   - The ID and URL are unused, and no `sources.json` entry has a wikidata URL.
   - **Reuse line: good.** Wikidata's structured data is CC0. The line limits use to item IDs, English labels, P5531 and P856, which also covers batch 70 if it cites this source.
   - **Type: acceptable, not exact.** `public_registry_snapshot` is the nearest existing type, and the scripts do not enforce a list. ROR is a versioned, hash-checked dump; WDQS is a live service whose rows change and whose result hash does not reproduce.
   - Two fixes would make "snapshot" true:
     - keep each citing line's query time and result hash in `release_or_version` (they already are);
     - save the raw result JSON in the batch folder next to `wikidata-query.rq`. It is small and CC0.
   - Per Bear's data-versions rule, a copy may also belong under `<research-cluster>` with URL, date, sha256 and licence.
6. **Is P5531 alone enough?**
   - **It is weaker than batch 51's method.** Batch 51 had two independent directions: ROR's curated record lists the QID, and the Wikidata item's P6782 points back to that ROR ID. Here the link runs one way only, because SEC data does not list QIDs. Wikidata CIKs can be wrong: Snowflake's CIK also sits on Castor Maritime's item.
   - **Uniqueness alone is not enough.** A wrong CIK on a single item would still look unique.
   - **What closes the gap,** all checked here for all 38 lines:
     - uniqueness at every rank and in both CIK forms;
     - a label or official name that matches the record's SEC name;
     - the item is a company and has no dissolution date.
   - For the 25 records also in batch 70, the item's official website names the company, which adds a third leg.
   - **For future crosswalk batches,** I suggest recording these checks in the locator or evidence summary: the item's P1448 when present, the wider uniqueness query, and any extra CIKs on the item.

## Holds

- **Snowflake (`sec-1640147`): right.** Q22078063 "Snowflake Inc." and Q124040368 "Castor Maritime" both carry 0001640147 at normal rank. The Castor Maritime statement looks like a Wikidata error, but the join is ambiguous either way.
- **CIKs not proposed because Wikidata has no item:**
  - The given query has 68 CIKs. Besides the 38 proposed and Snowflake, 29 have no truthy item, and the wider query finds none for 28 of them.
  - The 29th is DigitalOcean (`sec-1582961`). Q5275937 ("Digital Ocean") carries its CIK only at **deprecated** rank, so leaving it out is right.

## For the applier

- Apply all 38 lines with `new-sources.json` as it is.
- If batch 70's accepted lines gain a second evidence item citing `wikidata-query-service`, apply this batch first so the source is registered.
