# Review notes: batch 66, university aliases from IPEDS HD2024 IALIAS

Reviewed on 2026-12-18 by an independent reviewer who did not write the proposals. I downloaded the source myself and read it with my own code. I did not open the proposer's `ipeds/` or `work/` folders. I changed no records, `dataset/sources.json`, receipts, scripts, git state or branches. I wrote only `verdicts.jsonl` and this note.

## Summary

- **Both lines are accepted.**
  - boston-university: "BU" and "Boston U", both common_name.
  - mit: "MIT" as common_name and "M.I.T." as search_variant.
  - In both cases the UNITID is the record's own ipeds external_id, IALIAS reads exactly as quoted, the split is right for that row, and the kinds fit the schema enum.
- **All 6 holds are right.** IALIAS is blank (a single space) for Boston College, Brandeis, Harvard, Northeastern, Tufts and UMass Boston.
- **Before applying, two things are needed:**
  1. Add IALIAS to the `ipeds-hd2024` reuse line in `dataset/sources.json` (wording below).
  2. Give each alias item `evidence` (source_id `ipeds-hd2024` plus the line's locator) and a `review_status`. The schema requires both, and the proposals carry only `name` and `kind`.
- **Splitting IALIAS needs a person.** Across HD2024 the field is free text with at least five separator styles, and commas also occur inside names. Both rows here split cleanly, but a script that splits every row on commas would be wrong. A rule is suggested below.
- **Alias kinds set a precedent**, since no organization record has aliases yet. A suggested rule is below. Note also that "BU" is not unique: HD2024 lists it for Baker University as well.

| Verdict | Count |
|---|---|
| accepted | 2 |
| conflict | 0 |
| duplicate | 0 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **2** |

## Source check

- **Download.** I fetched `https://nces.ed.gov/ipeds/datacenter/data/HD2024.zip` with curl and a generic browser User-Agent (no email or name). The response was HTTP 200, `application/x-zip-compressed`, 1,088,372 bytes.
- **Hash.** sha256 `d98425c123d7c0e872aec6e83960dfb501884818bf17385c340790f3d1f28345`. This matches the proposals' `d98425c1…8345`.
- **Contents.** The zip holds one file, `HD2024.csv` (4,470,409 bytes, dated 2025-09-21). It is UTF-8 with a byte-order mark, and has 6,072 rows, 72 columns and unique UNITIDs.
- **Read only.** I read it with Python's `csv` module (`python3 -I`), from my own folder, `<scratch>/reviewer-66/`. I also checked the two rows as raw bytes.
- **Not consulted.** I did not download `HD2024_Dict.zip`, so I have not checked what the data dictionary says IALIAS should contain.
- **Rights.** HD2024 is a public U.S. government dataset. The batch uses only the alias text, which is the institution's own name.

## The checks asked for

1. **UNITID and exact text.**

   | record_id | ipeds external_id | HD2024 INSTNM | IALIAS (exact) | Separator |
   |---|---|---|---|---|
   | boston-university | 164988 | Boston University | `BU\|Boston U` | one pipe, no spaces |
   | mit | 166683 | Massachusetts Institute of Technology | `MIT, M.I.T.` | comma then space; no pipe |

   Both locators quote the field exactly, and `release_or_version` carries the right zip hash.

2. **Holds.** For all 6 held records, the ipeds external_id finds its row, and IALIAS there is `" "`, a single space. That is HD2024's only blank form. The held universities and their UNITIDs:
   - boston-college: 164924
   - brandeis-university: 165015
   - harvard-university: 166027
   - northeastern-university: 167358
   - tufts-university: 168148
   - umass-boston: 166638

   The 8 university records are therefore all covered: 2 proposed and 6 held.

3. **Kinds.** The kinds fit the enum (common_name, trade_name, former_name, alternate_title, search_variant):
   - "BU", "Boston U" and "MIT" are short names people say for the whole institution, so they are common_name.
   - "M.I.T." differs from "MIT" only in punctuation, so it is search_variant. That matches the batch-44 reviewer's definition: "only a spelling, spacing or punctuation variant".
   - None of the four equals the display name or the legal name.

4. **Splitting.** The split is right for both rows: every piece is a whole name, and neither name contains the separator. As a general method it is not safe. Of 2,196 non-blank IALIAS values:
   - 211 contain `|`, sometimes with spaces around it and sometimes doubled (`AUM||Auburn…`).
   - 138 contain a comma.
   - 70 contain a double space, used as a separator (`UCSF  UC San Francisco  …`).
   - 52 contain `/`.
   - 25 contain `;`.
   - 4 mix pipe and comma.

   Commas also occur inside names: "Incarnate Word, University of", "University of California, San Francisco", "Trinity College, Hartford, Connecticut", "Quattro Barber Colleges, Corp.". Slashes occur inside names too ("Yuma/LaPaz Community College District").

5. **Current state.** At HEAD (ae9e83d), both records have `aliases: []` and `value_status.aliases: "not_researched"`. No organization record in the dataset has any alias yet.

6. **Sources reuse line.** The current `ipeds-hd2024` reuse line lists the fields used, and IALIAS is not among them. Suggested wording, with the IALIAS clause added after the name and website:

   > Public U.S. government institutional directory (HD2024.csv and its HD2024_Dict.zip data dictionary). Used: UNITID, reviewed name and website; IALIAS (institution name alias), split into separate aliases only where each piece is a whole name, each alias checked by hand; CITY, STABBR and FIPS state for headquarters area; CONTROL and SECTOR codes with their published dictionary value labels. Not used: street address, ZIP, telephone, chief administrator name or title, or any other individual contact information. EIN used only as a join key to the IRS exempt-organization file.

   Update `checked_on` when this is applied.

## Suggested rule for organization alias kinds

An alias names the **whole** organization, not a campus, school, system office or athletic team.

- **common_name:** a name people use for the whole organization, including acronyms and spoken short forms. Examples: BU, Boston U, MIT. These are shown to users.
- **search_variant:** a form that differs from another name on the record only in punctuation, spacing, case or diacritics, or by a written-only abbreviation of a generic word ("Univ.", "Coll.", "Inst."). Examples: M.I.T., "Boston Univ.". These are used for matching and not shown as names.
- **former_name:** only with evidence that the name is no longer used, such as a date or the word "formerly". IALIAS mixes current and old names without saying which is which (for example "Northeast Alabama State Junior College"), so a former name from IALIAS alone should be held.
- **trade_name:** only with evidence of a registered or assumed business name, such as a state registry or an IRS DBA. Not from IALIAS.
- **alternate_title:** keep this for occupations (O\*NET titles); do not use it for organizations.

**Skip an IALIAS item when it:**
- equals the display name or legal name after normalising case and punctuation;
- names a part of the institution or a related body (examples: "Kansas Jayhawks", "KUMC");
- names another institution.

An alias is not a unique key: "BU" is also in Baker University's IALIAS (UNITID 154688, KS: `Baker|BU|Baker U`).

## Suggested rule for splitting IALIAS

- Split on `|`. Trim spaces and drop empty pieces.
- Split on a comma, semicolon, slash or double space only after checking the row by hand. Do it only when every piece is a whole name that does not itself contain the separator.
- Otherwise keep the value whole, or hold the row.

The two rows in this batch pass this rule.

## Base commit

Both lines have `base_commit` 5c1927f. HEAD is now ae9e83d, three commits later:
- e31dd31: research-institute hosts.
- d041744: BLS government level.
- ae9e83d: occupation aliases.

None of them touches a university record or the `ipeds-hd2024` entry. The only change to `dataset/sources.json` adds research-institute page sources.

## Other observations

- The repo's habit is to keep a versioned copy of each downloaded dataset on the cluster under `<research-cluster>`, with a README giving the URL, date, sha256 and licence. A read-only `find` there (depth 3) found no copy of HD2024.zip. If a copy is wanted, someone with write access should add it; I wrote nothing there.
- "MIT" is the first word of many lab and research-institute display names in the dataset (for example MIT Media Lab and MIT CSAIL). This causes no conflict, but a search on the alias will also return them.

## Limits

- I did not consult the HD2024 data dictionary, so the rule above rests on the data, not on what IPEDS says the field should hold.
- "Boston U" could reasonably be argued to be a search_variant. I kept it as common_name because it is a spoken short form.
