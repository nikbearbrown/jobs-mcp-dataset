# Review notes: healthcare founded_on (2026-12-18)

## Summary

| Verdict | Count | Records |
|---|---|---|
| accepted | 3 | mass-eye-and-ear 1824, massachusetts-general-hospital 1811, hebrew-seniorlife 1903 |

Before apply:

- **Commit the widened reuse line.** The new `org-home-mass-eye-and-ear` reuse line ("…and founding year only; no other page text.") is only in the working tree. It must go into the same commit as the apply. Otherwise the MEE evidence would cite a source whose committed reuse line ("Name, organization type and link only.") does not cover a founding year.
- **Pass `--as-of none`**, as in batch 69. Without it, the applier writes `accessed_on` into `as_of`.
- **Use healthcare authority text.** Pass an `--authority` written for these records, for example "The organization's own website, or its health system's page about it". Batch 69 used "The university's own official about or history page", which would be wrong here.
- **Optional: amend the MEE `ambiguity` note.** It should mention that MEE's own history page gives 1827 for the incorporation of the Massachusetts Charitable Eye and Ear Infirmary. The value does not change. The note would show readers why MEE takes its stated founding year while MGH takes its charter year.

Holds: all six are right to hold. Three reasons need correcting:

- **BIDMC.** Its page does date the merger that formed BIDMC.
- **Dana-Farber.** Its page presents 1947 as its own earliest form, not a separate predecessor, and it also gives a 1983 incorporation.
- **Joslin.** In 1893 the founder became interested in diabetes, not "began his practice".

Four of the six (BWH, BIDMC, Dana-Farber, MGB) wait on one convention ruling about mergers, renamings and predecessors.

## Independence and scope

I fetched every page myself with curl, using a generic desktop-browser User-Agent and no contact details. I used no browser and did not fetch sec.gov. No page showed a CAPTCHA or bot check.

- Copies and extracted text: `<scratch>/reviewer-73/pages/`
- Phrase checks: `<scratch>/reviewer-73/scripts/check73.py`

All three proposal pages returned HTTP 200 with no redirect. They are byte-identical to the proposer's copies: each of my sha256 values starts with the prefix in the proposal's `release_or_version`.

Besides the three cited pages and the six hold pages, I read three more pages on the organizations' own sites:

- the MEE history page
- the Joslin milestones page
- the BWH milestones page

I also opened the Boston Children's archives page, which its About page links as "Learn about our history".

I wrote only `verdicts.jsonl` and this file. Quotes below leave out personal names other than in place markers.

## Check 1: quotes, and whose year it is

| record | Page and quote (verified) | Year belongs to | Verdict |
|---|---|---|---|
| mass-eye-and-ear | MGB page about MEE, statement card: "Mass Eye and Ear, founded in 1824, is an international center for treatment and research…" | Mass Eye and Ear itself ("founded") | accepted, 1824 |
| massachusetts-general-hospital | MGH history, third paragraph: "In 1811 the Massachusetts legislature granted a charter for the incorporation of Massachusetts General Hospital…" | MGH itself (charter of incorporation) | accepted, 1811 |
| hebrew-seniorlife | "Hebrew SeniorLife at a Glance" stats block: "1903" / "year established" | Hebrew SeniorLife itself ("established") | accepted, 1903 |

Every quoted phrase is on its page after whitespace normalisation. The HSL "1903" and "year established" are one item in the `proof-points` block, under the "Hebrew SeniorLife at a Glance" heading.

## Check 2: identity

- **MEE.** `https://www.masseyeandear.org/` redirects in one hop to `https://www.massgeneralbrigham.org/en/about/mass-eye-and-ear`, the cited page. The cited page is the health system's page about the hospital and is already registered as `org-home-mass-eye-and-ear`.
- **MGH.** `https://www.massgeneral.org/` and `https://www.massgeneral.org/about/history` both redirect in one hop to `https://www.massgeneralbrigham.org/en/about/massachusetts-general-hospital`. The cited history page sits under that section and is titled "A Narrative History of Mass General".
- **BWH.** `https://www.brighamandwomens.org/` also redirects into massgeneralbrigham.org. This confirms the proposer's "three hospital domains redirect" note.
- **HSL.** `https://www.hebrewseniorlife.org/` serves directly, with no redirect. It is the record's `website_url`, and the cited page is on the same domain.

## Check 3: value form and kind of date

All three values are four-digit year strings, as in batch 69.

**MGH: 1811 is right, not 1821.** The page gives two years for MGH itself:

- the 1811 charter of incorporation;
- the opening of the first building, which "opened its doors on September 3, 1821".

It never uses the word "founded" for MGH. That is the case the batch 69 line covers: where the organization gives both a legal creation and an opening without calling either its founding, legal creation wins. The page also mentions 1816, a property purchase for what became McLean, which is not a founding date for MGH.

**MEE: 1824 is right, but the proposer's note leaves out 1827.** The cited page explicitly says Mass Eye and Ear was "founded in 1824". The MEE history page on the same site gives these entries:

- 1824: [founders named] "found the Boston Eye Infirmary in a rented room"
- 1827: "Massachusetts Charitable Eye and Ear Infirmary is incorporated."
- a later name change to Massachusetts Eye and Ear Infirmary
- "In 2024, we celebrated our 200th year"

MGB's own About page also says "Since 1824, Mass Eye and Ear has been…".

Under the batch 69 line, the organization's own statement of its founding year governs, even when that year is the start of an earlier form of itself. The legal-creation tie-break applies only when no year is named as the founding. So 1824 is right, and it stays consistent with MGH: MEE names a founding year, while MGH names only a charter and an opening.

The proposer's `ambiguity` note mentions the 1824 Boston Eye Infirmary but not the 1827 incorporation. A maintainer comparing the two hospitals should see both, so I suggest adding a clause to that note.

**HSL: 1903.** The page gives only that one year and names no predecessor.

## Check 4: field state

- **HEAD.** The batch's `base_commit` is `6b5cb57`. While I was reviewing, HEAD moved to `d2d2f84` ("Add official websites for 9 more SEC-registrant companies"). That commit changes only company records, indexes and the 70b receipt. It touches no healthcare record and not the MEE source entry, so the state below holds at both commits. The MEE reuse widening is still an uncommitted working-tree change.
- **The three proposed records.** At HEAD each has `founded_on.value` null, empty evidence, and `value_status.founded_on` `not_researched`.
- **The six held records.** These are in the same state.
- **Format check.** `scripts/check_proposals.py` passes all three lines. It checks format only.

## Check 5: rights and source registration

**The two new sources.** Both use the reuse line "Founding or establishment year only; no other page text, names or media." That covers the founding year only. It matches the lines batch 69 used and applied, so short locator quotes of the founding sentence follow the same precedent. Neither URL, nor either key, is in `dataset/sources.json`, after normalising the scheme, `www.` and any trailing slash.

**The MEE source.** The URL resolves to `org-home-mass-eye-and-ear`. Its working-tree reuse line is "Name, organization type, link, and founding year only; no other page text." That covers the existing name, type and link uses plus the founding year, and nothing else. `checked_on` moved to 2026-12-18. This change is uncommitted; see the summary.

**Names in the locators.** None of the three locators contains a personal name. The MGH sentence that names physicians is the one before the quoted sentence, and the quote starts after it.

## Check 6: the six holds

| record | Hold reason right? | What the fetched pages actually show | What would settle it |
|---|---|---|---|
| brigham-and-womens-hospital | **Yes.** | History page: "In 1980 three of Boston's oldest… teaching hospitals… merged to form Brigham and Women's Hospital." The linked milestones page dates 1980 to when BWH "opens its doors… six years after the formal affiliation of three distinguished predecessors". It gives predecessor years from 1832 to 1914. Neither page uses the word "founded" for BWH. | A convention ruling on whether "merged to form" counts as founding, and whether merger or affiliation wins (1980 vs. the implied 1974). Or a BWH page naming its founding or incorporation year in words. |
| beth-israel-deaconess-medical-center | **Hold right; reason partly wrong.** | The timeline's 1996 entry says "Beth Israel Hospital and New England Deaconess Hospital merge to form Beth Israel Deaconess Medical Center (BIDMC)." So the page does date BIDMC's formation. The predecessor years in the reason are an opening (1896, NEDH "opens 14 beds") and a dedication (1916, BIH "is dedicated"), not foundings. | The same merger ruling as BWH. Suggested reason: "Its history timeline dates the merger that formed BIDMC to 1996; its predecessors opened in 1896 and 1916. Same merger and predecessor question as Brigham." |
| dana-farber-cancer-institute | **Hold right; reason imprecise.** | 1947: [founder named] "founded the Children's Cancer Research Foundation". The page then says the foundation "in 1974 became known as the Sidney Farber Cancer Center", and that the Dana Foundation's support was acknowledged "by incorporating the Institute under its present name in 1983". So the page presents one continuous organization under earlier names, not a separate predecessor, and it also gives a 1983 incorporation. | A ruling on whether a renamed, continuous organization takes the founding year of its first form (1947) or its incorporation under the present name (1983). Or a Dana-Farber page that says Dana-Farber itself was founded in a given year. |
| joslin-diabetes-center | **Hold right; wording wrong.** | The history page says its history begins "in 1893 when our founder… first developed his interest in diabetes care", not when the founder began a practice. The linked milestones page gives several candidate years, and no page calls any year the founding. | A Joslin page naming its founding or establishment year in words, or a ruling. If legal creation is the rule, the 1955 entry is the only incorporation-type event on these pages. |
| boston-childrens-hospital | **Yes.** | The About page contains no year from 1850 to 1899 and no "founded" or "established". Its "Learn about our history" link goes to `/about-us/archives`. That page dates only the Archives Program ("established in 1993"), not the hospital. | A Boston Children's page stating the hospital's founding or incorporation year. |
| mass-general-brigham | **Yes.** | The About page gives no year for MGB. It says "For more than 200 years, we've shaped health care…", which is the member hospitals' lineage and must not be read as a founding date. It also names "Our two founding members, Massachusetts General Hospital and Brigham and Women's Hospital", with no year. | An MGB page dating the system's formation. This is also a merger or system-formation case, so it falls under the same ruling as BWH and BIDMC. |

The Joslin milestones page gives these candidate years:

- 1898: the founder "enters the practice of medicine"
- 1955: the founder "forms 'The Diabetes Foundation, Inc.'"
- 1962: the complex is renamed Joslin Diabetes Foundation
- 1983: "Joslin Diabetes Foundation renamed: JDC- Joslin Diabetes Center"
- 1998: Joslin "celebrates its centenary"

## Suggested addition to the convention

The batch 69 line covered MGH and MEE without strain. The holds show the gap it left open. Suggested addition:

> Where the organization's own pages say it was formed by a merger ("merged to form") and name no founding year in words, hold for a maintainer ruling. Do not use a predecessor's year, or a "for more than N years" lineage claim. A renaming ("became known as", "incorporated under its present name") does not create a new founding year, unless the organization itself calls that year its founding.

This would settle the BWH, BIDMC and MGB questions consistently. The part about renamings would point Dana-Farber toward its first form, but only if the maintainers accept "founded the [earlier-named organization]" as the organization's own founding statement. Leave that to them.
