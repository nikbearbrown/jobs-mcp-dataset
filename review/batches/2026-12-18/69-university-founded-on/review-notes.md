# Review notes: university founded_on (2026-12-18)

## Summary

| Verdict | Count | Records |
|---|---|---|
| accepted | 6 | harvard-university 1636, mit 1861, tufts-university 1852, boston-college 1863, brandeis-university 1948, northeastern-university 1898 |
| needs_evidence | 1 | umass-boston 1964 |

- **UMass Boston (needs_evidence).** The page dates the surge in applications to 1964 and the opening to 1965, but it never puts a year on the Legislature's establishment. 1964 is very likely right. Accept it only with an explicit dated statement, or with a maintainer ruling that dating from paragraph context is acceptable.
- **The BU hold is right.** BU's own pages never call either 1839 or 1869 its founding year.
- **Year precision is right.** It is also needed for Harvard, whose full date is an Old Style date.
- **as_of** should be null, with `verification.as_of` set to the check date. The applier writes `accessed_on` into `as_of` unless it is given `--as-of none`, so please pass that flag.
- **Northeastern.** The existing `northeastern-about` reuse line forbids quoting page text. Widen it or shorten the locator.
- A suggested convention line is under check 4.

## Independence and scope

I fetched every page myself with curl and a generic browser User-Agent. Each returned HTTP 200 with no redirect. My copies, and the text I extracted from them, are in `<scratch>/reviewer-44/b69/`. The phrase checks are in `<scratch>/reviewer-44/scripts/check69.py`.

All seven proposal pages are byte-identical to the proposer's: my sha256 starts with the prefix given in each proposal's `release_or_version`.

Besides the seven cited pages, I also read these, all on the institutions' own domains:

- BU: the timeline, About and home pages.
- MIT: facts.mit.edu.
- UMass Boston: the umb.edu home, About and Facts & Figures pages.
- UMass system: massachusetts.edu home, About and Quick Facts.

I wrote only `verdicts.jsonl` and this file.

## Checks 1 and 2: quotes, ownership of the pages, and the year each institution gives

Each page is on the university's own domain, matching its record's `website_url`. MIT's record has `web.mit.edu`; the page is on `www.mit.edu`, also MIT's own. Every quoted phrase is on its page, after normalising whitespace and typographic quotes.

| record | Page and quote (verified) | Wording | Verdict |
|---|---|---|---|
| harvard-university | history FAQ "When was Harvard founded?": "On October 28, 1636, Harvard, the first college in the American colonies, was founded." | founded | accepted, 1636 |
| mit | About MIT, Key Facts: "History Incorporated 1861". facts.mit.edu also has "Origins 1861: Founded in Boston". | incorporated / founded | accepted, 1861 |
| tufts-university | "Tufts at a Glance": "1852 Year Tufts was established" | established | accepted, 1852 |
| boston-college | "Founded in 1863, Boston College was the first institution of higher education to operate in the city of Boston."; BC Basics "Origin Founded in Boston's South End in 1863." | founded | accepted, 1863 |
| brandeis-university | "Our story": "Brandeis was established in 1948 by the American Jewish community" | established | accepted, 1948 |
| northeastern-university | "Founded in 1898, we're renowned for our experiential learning model"; "Established in 1898, our first campus" | founded / established | accepted, 1898 |
| umass-boston | "In 1964, amid growing political turmoil…"; "the Massachusetts Legislature established the University of Massachusetts Boston."; "During 1965, the school opened its doors in downtown Boston's Park Square" | established (undated) | needs_evidence |

## Check 3: the four cases flagged for a closer look

**MIT (1861).** The About page says "Incorporated 1861", which is the legal creation. MIT's own facts.mit.edu says "Origins 1861: Founded in Boston", so MIT itself calls 1861 its founding year. Neither page mentions 1865, the year classes began. 1861 is right. As an option, facts.mit.edu could be added as a second evidence item, since its wording is explicitly "Founded". It would need registering first; it is not in `sources.json`.

**Northeastern (1898).** The cited page twice says plainly "Founded in 1898" and "Established in 1898". It does not mention the YMCA; that detail in the `ambiguity` text came from the proposer, not from this page. When an institution names a year as its founding, and that year is the start of an earlier form of itself, the institution's own statement is enough.

The source is already registered as `northeastern-about`, with reuse "Paraphrased factual summary only; no original page text or media." The proposal's locator quotes about a dozen words of page text, which that line forbids. There are two fixes:

- shorten the locator to `About Northeastern: "Founded in 1898"`, or
- widen the line to "Paraphrased factual summary and founding year; short locator quotes only; no other page text or media."

**UMass Boston (1964): needs_evidence.** Read in full, the paragraph says:

1. In 1964, applications from the first wave of baby boomers flooded colleges.
2. "Among the 8,000 applicants UMass in Amherst rejected that year were 1,400 qualified students from metropolitan Boston".
3. "To meet the growing need, the Massachusetts Legislature established the University of Massachusetts Boston."
4. "During 1965, the school opened its doors".

The year 1964 belongs to the surge in applications. The establishment sentence carries no year, and the only date attached to the institution itself is the 1965 opening. I looked for an explicit statement and found none:

- The umb.edu home, About and Facts & Figures pages contain neither 1964 nor 1965.
- The massachusetts.edu home, About and Quick Facts pages have no UMass Boston founding year. A guessed campus page returned 404.

The concept itself is fine. Legal creation by the Legislature is the same kind of event as MIT's 1861 incorporation, so 1964 rather than 1965 would be consistent. Either of these would let it be accepted:

- an explicit dated source, such as a UMB or UMass page saying "established in 1964", or the 1964 act on malegislature.gov;
- a maintainer ruling that a year taken from the paragraph's context is acceptable.

**Harvard (full date, year proposed).** Year precision is correct here, for two reasons:

- It keeps all records in one format.
- "October 28, 1636" is an Old Style (Julian) date, because the colonies used the Julian calendar until 1752. ISO 8601 dates are Gregorian, so "1636-10-28" would be ten days off; the Gregorian date is 1636-11-07.

The full date can stay in the locator quote.

## Check 4: format and convention

The schema allows `founded_on.value` to be any non-empty string. `"YYYY"` is ISO 8601 reduced precision. It is the precision all seven pages actually give, and it avoids false precision.

The field is on 16 organization types, so the convention should be general. Suggested line:

> `founded_on`: the year the organization itself names, on its own official pages, as its founding or establishment ("founded", "established", or "incorporated/chartered" as the organization), written as ISO 8601 "YYYY". Where the organization gives both, legal creation (charter, incorporation, act of legislature) wins over first classes or opening. If the organization explicitly dates its founding from an earlier form of itself (for example "Founded in 1898"), use that year. If its own pages give only part dates, such as a predecessor school's year and a later charter, without naming one as the founding, hold for review. Use year precision only; a fuller date may be quoted in the locator. Set `as_of` to null and `verification.as_of` to the check date.

The more standard alternative would be "legal creation date only" (charter or incorporation). That is cleaner for companies, but it would override the institutions' own statements for Northeastern and possibly others. The line above keeps the institution's own word as the main test and uses legal creation only to break ties.

## Check 5: BU hold

I agree with the hold. BU's own timeline (`https://www.bu.edu/timeline/`) has both candidate years:

- **1839:** "Newbury Biblical Institute Established", later "the School of Theology, the first school of Boston University".
- **1869:** "University Charter Established: Boston University is chartered by three businessmen…". Elsewhere the timeline says "the year BU was chartered" and calls one of those businessmen "BU founder Lee Claflin".

The timeline never says Boston University was founded in either year. BU's About and home pages give no founding year at all, and `bu.edu/facts/` redirects to an image.

Unlike Northeastern, BU does not name a founding year in words on the pages I checked. Under the convention above, this is a case of part dates, so the hold stands. A BU page that explicitly calls one year its founding would settle it.

## Check 6: field state

At `base_commit` `9e844ff`, all seven target records have `founded_on` null, with no evidence, and `value_status.founded_on` `not_researched`. The same is true of boston-university.

While I was reviewing, HEAD moved to `5da8f13` ("Set CPDD headquarters city from its own contact block"). That commit adds one CPDD source to `sources.json` and changes no university record, so the state above still holds. No organization in the dataset has a populated `founded_on` yet, so this batch sets the precedent. `scripts/check_proposals.py` passes all 7 lines (it checks format only).

## Check 7: source registration

None of the six new URLs, and none of their keys, is in `dataset/sources.json`, after normalising the scheme, `www.` and any trailing slash. Northeastern's URL is already registered as `northeastern-about`, and the applier will resolve it there; see the reuse note under check 3. The six new entries use the standard keys.

If UMass Boston stays held, `org-page-umb-history` will not be registered, because the applier only adds a new source when an applied line uses it.

## Check 8: as_of

Use null. A founding year is a historical fact and does not change over time. This matches `ownership` and `subtype_details.institution_type` on these records, which have `as_of` null and `verification.as_of` 2026-12-18. Time-varying fields such as `legal_name` and accreditation carry a date.

`apply_reviewed_batch.py` sets `as_of` to `args.as_of`, falling back to `effective_date` and then `accessed_on`. Without `--as-of none` it would write 2026-12-18 into `as_of`.
