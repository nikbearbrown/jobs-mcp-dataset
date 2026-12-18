# Batch 96 review notes: university headquarters by physical locality, 2026-12-18

## Summary

I accepted the one line in this batch: `boston-college` `headquarters_area` = Newton, Massachusetts, US.

Two changes are needed before it is applied:

- **Register the new source.** `census-geocoder-2026-12-18` is not in `dataset/sources.json` yet. Its reuse line needs a small tightening; the text is below.
- **Widen the `ipeds-hd2024` reuse line.** The widening must also name COUNTYNM, which the locator quotes. The text is below.

I also suggest a more precise extra-evidence locator, below. The current one is accurate, but it does not name the endpoint path.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I changed no records, sources, receipts, scripts or git state.

| Lines | Accepted | Rejected | Conflict | Needs more evidence |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 |

## Method

I made all my own downloads into a new scratch folder, starting at 17:45 UTC on 2026-12-18.

- **Downloads.** I used curl with a generic browser User-Agent, with no email or contact detail in any header.
- **Reading the files.** I extracted the archives into a new empty subfolder and read them with `python3 -I`, using the standard library only. I parsed the dictionary `.xlsx` as XML with `zipfile`.
- **Repository state.** Branch `dataset/2026-12-18-lab-later-paragraph` is at HEAD `906f9034`. This is the proposal's base commit, and it equals `origin/main`.

## What I found

### 1. IPEDS HD2024

- **`HD2024.zip`**: HTTP 200, 1,088,372 bytes, sha256 `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345`. This matches the proposal and batch 02.
- **`HD2024_Dict.zip`**: HTTP 200, 140,379 bytes, sha256 `a68c38003a9e56b1b5f444377540d5120d86cecc35855f84f1393480b862487d`. This also matches.

Row UNITID 164924 in `HD2024.csv`:

| Field | Value |
|---|---|
| INSTNM | Boston College |
| ADDR | 140 Commonwealth Avenue |
| CITY | Chestnut Hill |
| STABBR | MA |
| ZIP | 02467 |
| COUNTYNM | Middlesex County |
| COUNTYCD | 25017 |
| LOCALE | 13 |
| LATITUDE / LONGITUD | 42.336213 / -71.169242 |

The dictionary `HD2024_dict.xlsx` defines the two fields on its Description sheet:

- **ADDR** (varnumber 10006): "Institution (entity) street address or post office box".
- **CITY** (varnumber 10011): "City location of institution".

The ADDR here is a numbered street address, not a PO box, so this is not a mailing-only address.

### 2. Census Geocoder: the proposer's query, rerun

- **Query.** I sent the exact URL in the brief: `geographies/onelineaddress`, benchmark `Public_AR_Current`, vintage `Current_Current`.
- **Response.** HTTP 200, 5,238 bytes, sha256 `3a645073957dbadc31384e8595fbc7a5338d2efe919475aab594307410ec0860`. This is byte-identical to the proposer's response (their prefix is `3a645073957dbadc`).
- **Match.** Exactly one: "140 COMMONWEALTH AVE, CHESTNUT HILL, MA, 02467". The match came from an address-range segment (50–166 Commonwealth Ave) with ZIP 02467.

The response returned these geographies:

| Layer | NAME | GEOID |
|---|---|---|
| Incorporated Places | Newton city (LSADC 25, FUNCSTAT A) | 2545560 |
| County Subdivisions | Newton city | 2501745560 |
| Counties | Middlesex County | 25017 |
| States | Massachusetts | 25 |

**Independent cross-check.** This check uses different input from the proposer's query. I sent HD2024's own LATITUDE/LONGITUD for this row to the geocoder's `geographies/coordinates` endpoint (same benchmark and vintage). It returned Incorporated Places "Newton city" (2545560), County Subdivisions "Newton city" (2501745560) and Counties "Middlesex County" (25017).

The street-address match and the institution's own reported coordinates both fall in the City of Newton. The county also agrees with IPEDS COUNTYNM.

### 3. The record at HEAD

In `dataset/records/organizations/universities/boston-college/record.json`:

- **headquarters_area.** The value is `{city: null, region: null, country_code: null}`, `evidence` is `[]` and `review_status` is null.
- **value_status.** `value_status.headquarters_area` is `not_researched`. The proposal's `current_status` and `current_value` are correct, and nothing is overwritten.
- **External IDs.** `external_ids` already has `{scheme: "ipeds", identifier: "164924"}` with `ipeds-hd2024` evidence. So the IPEDS row is the record's own row.

### 4. Sources

`census-geocoder-2026-12-18` is not in `dataset/sources.json`. The new-source entry has the same five keys as every existing entry (`title`, `url`, `source_type`, `checked_on`, `reuse`). `government_dataset` is an existing `source_type`, with 46 uses.

**The new source's reuse line** is accurate in substance: U.S. government public data, limited to the place names returned for the address in the locator. It does not mention that the locator also quotes the matched-address string, or the GEOIDs if the replacement locator below is adopted.

Exact replacement for the `reuse` value:

```
Matched address and the state, county, county subdivision and incorporated or census-designated place names and GEOIDs returned for the institutional address named in the locator only; no other returned geographies used. U.S. government public data.
```

**The `ipeds-hd2024` widening** proposed in `notes.md` is the right idea, but it leaves out one field that is used. The locator quotes COUNTYNM (Middlesex County) as a cross-check, and the current reuse line does not name COUNTYNM.

The current line says `CITY, STABBR and FIPS state for headquarters area`. With this batch, CITY is no longer always the headquarters city. Where it is a postal locality, it appears only in the evidence. The line should say so.

Exact replacement for the sentence `Not used: street address, ZIP, telephone, chief administrator name or title, or any other individual contact information.`:

```
ADDR (only when it is a street address, never a post office box), ZIP and COUNTYNM used only as location evidence: quoted in an evidence locator and sent to the U.S. Census Bureau Geocoder to find an institution's physical locality, never as a field value; where CITY is a postal locality rather than the physical locality, it is kept in the evidence only. Not used: telephone, chief administrator name or title, or any other individual contact information.
```

The rest of the line stays as it is. That includes the EIN join-key sentence.

The owner's decision of 2026-12-18 keeps verified institutional street addresses in the evidence trail, so quoting ADDR in a locator is allowed. The schema has no street-address field, and none is used here.

### 5. The city string "Newton"

- **Existing records.** Three records already write the City of Newton as `"Newton"`, with region "Massachusetts": `bc-isr`, `bc-rappaport` and `magnendo`.
- **No suffixes.** No `headquarters_area.city` in the dataset carries a Census LSAD suffix such as " city", " town" or " CDP". There are 32 distinct cities.
- **Batch 58 convention.** Batch 58 records a municipality by its own name: Brookline, Somerville, Medford, Nahant and so on. It listed Chestnut Hill as "a postal place that is not a municipality" that "still needs more evidence". This batch supplies that evidence.
- **Conclusion.** "Newton" is the Census BASENAME of "Newton city", the correct string. Its region "Massachusetts" and country_code "US" match the other Massachusetts records.

## The extra-evidence locator

The current locator is accurate, and I could reopen it. It says only "onelineaddress query", but the geocoder has both `locations/onelineaddress` and `geographies/onelineaddress`, and only the second returns place names.

Suggested exact replacement for `extra-evidence.json`. It names the endpoint path, ties the input address to the IPEDS row and adds GEOIDs, so a later reviewer can reopen the query without guessing:

```json
{
 "boston-college": {
  "source_id": "census-geocoder-2026-12-18",
  "locator": "geocoder/geographies/onelineaddress, address '140 Commonwealth Avenue, Chestnut Hill, MA 02467' (IPEDS HD2024 UNITID 164924 ADDR, CITY, STABBR, ZIP), benchmark Public_AR_Current, vintage Current_Current, queried 2026-12-18 (response sha256 3a645073957dbadc…): one match '140 COMMONWEALTH AVE, CHESTNUT HILL, MA, 02467'; Incorporated Places 'Newton city' (GEOID 2545560); County Subdivisions 'Newton city' (GEOID 2501745560); Counties 'Middlesex County' (GEOID 25017); States 'Massachusetts' (GEOID 25)"
 }
}
```

If the proposer's locator is kept instead, it is still acceptable. The new-source reuse line then needs only "Matched address and" added at the front.

## Applying

- **Main evidence.** Use `source_id` `ipeds-hd2024` with the `checked_locator` from `verdicts.jsonl`. It adds INSTNM and ZIP 02467 to the proposer's locator, so the geocoder input is fully traceable to the row.
- **Second evidence.** Pass `extra-evidence.json` with the replacement above, or the original, through `--extra-evidence`.
- **Order.** Register the new source and widen the `ipeds-hd2024` reuse line before or with the apply.
- **Working tree.** `scripts/apply_reviewed_batch.py` has uncommitted changes in the working tree. They add the `--extra-evidence` option. They are not part of this batch folder and need to be committed with the apply.
