# Review notes: batch 82, healthcare `description` (own-site meta descriptions)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's scratch folder. I fetched every page again myself with curl, wrote my own checking code in my own folder, and ran it with `python3 -I`. The browser was not needed. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in proposal order. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

| Verdict | Count | Records |
|---|---|---|
| accepted | 7 | boston-childrens-hospital, beth-israel-deaconess-medical-center, dana-farber-cancer-institute, hebrew-seniorlife, joslin-diabetes-center, mass-eye-and-ear, mass-general-brigham |
| rejected (wording only) | 2 | brigham-and-womens-hospital, massachusetts-general-hospital |

- **All nine are faithful.** Each value states only what the organization's own meta description says. No value adds a claim or contradicts one, and the promotional parts are dropped.
- **Two lines copy too much.** The two MGB-hosted hospital lines keep a 12-word run of the tag verbatim. Exact replacements are below; I would accept both.
- **The reuse-line widening is right and required.** Each source's current reuse line has a different form, so the exact text for each is under "Reuse lines".
- **Meta descriptions are a fair source**, with the limits given under "Is a meta description a fair source?".

## How I fetched

- **Tools.** I used `curl` with a generic desktop Chrome User-Agent and no contact details in any header. Requests sent `Accept` and `Accept-Language: en-US`, used `--compressed`, and followed redirects.
- **Where things went.** Pages are in the new folder `<scratch>/reviewer-82/dl/`, and scripts are in `<scratch>/reviewer-82/bin/`.
- **Reading the tags.** I read the `<meta name="description">`, `og:description` and `twitter:description` tags with my own standard-library HTML parser.
- **Measuring copying.** I measured the longest run of words each value shares with its tag. Before comparing, I lowercased the text and treated "healthcare" as "health care".
- **No challenges.** Every URL returned 200 to curl, so no browser read was needed. No form was submitted, and sec.gov was not fetched.

All times are UTC on 2026-12-18.

| Record | URL fetched | Time | Final URL | Tags present |
|---|---|---|---|---|
| boston-childrens-hospital | https://www.childrenshospital.org/ | 10:05:42 | same | name="description" only. **The tag text is cut off mid-sentence.** |
| beth-israel-deaconess-medical-center | https://www.bidmc.org/ | 10:05:42 | https://bidmc.org/ | name, og and twitter, identical |
| brigham-and-womens-hospital | https://www.massgeneralbrigham.org/en/about/brigham-and-womens-hospital | 10:05:43 | same | name, og and twitter, identical |
| dana-farber-cancer-institute | https://www.dana-farber.org/ | 10:05:43 | same | name="description" only |
| hebrew-seniorlife | https://www.hebrewseniorlife.org/ | 10:05:44 | same | name="description" only. html sha256 `fb671e56e7bb8179…`, which matches the proposal. |
| joslin-diabetes-center | https://www.joslin.org/ | 10:05:44 | https://joslin.org/ | name, og and twitter, identical |
| mass-eye-and-ear | https://www.massgeneralbrigham.org/en/about/mass-eye-and-ear | 10:05:44 | same | name, og and twitter, identical |
| mass-general-brigham | https://www.massgeneralbrigham.org/ | 10:05:44 | same | name, og and twitter, identical |
| massachusetts-general-hospital | https://www.massgeneralbrigham.org/en/about/massachusetts-general-hospital | 10:05:44 | same | name, og and twitter, identical |

- **Hashes.** Only Hebrew SeniorLife's html hash matches the proposal. The other pages carry per-request markup, so their hashes differ on every fetch, as batch 64 found for the same hosts. The tag content is what matters, and it supports every paraphrase.
- **Redirects (10:06 UTC).** https://www.brighamandwomens.org/, https://www.massgeneral.org/ and https://www.masseyeandear.org/ each redirect once, to the cited MGB about page. So those pages are the hospitals' own landing pages.

## Line by line

The table gives what each tag says (paraphrased), the value, and the longest run of words the value shares with the tag.

| Record | Tag says (paraphrased) | Dropped | Value | Longest shared run | Verdict |
|---|---|---|---|---|---|
| boston-childrens-hospital | It is dedicated to improving and advancing children's health and well-being around the world. The text then breaks off: "…through its life-changing work in". | "around the world"; the truncated tail | A children's hospital devoted to improving children's health and well-being. | 3 | accepted |
| beth-israel-deaconess-medical-center | An academic medical center in Boston, MA that provides primary, specialty and emergency care. | nothing (it was already plain) | An academic medical center in Boston that provides primary, specialty and emergency care. | 5 (the list of care types) | accepted |
| brigham-and-womens-hospital | A "world-class" academic medical center and a founding member of the MGB integrated health care system. | "world-class", "integrated" | An academic medical center and a founding member of the Mass General Brigham health care system. | **12** | rejected (wording) |
| dana-farber-cancer-institute | In Boston, MA, a "world leader" in adult and pediatric cancer treatment and research, followed by a promotional second sentence. | "world leader"; second sentence | A Boston center for the treatment and research of adult and pediatric cancer. | 4 | accepted |
| hebrew-seniorlife | Offers senior living communities and Harvard Medical School-affiliated senior health care to older adults in the Boston metropolitan area. | the HMS affiliation | A provider of senior living communities and senior health care for older adults in the Boston area. | 5 | accepted |
| joslin-diabetes-center | Researchers, doctors, clinicians and educators focused on improving the lives of people with diabetes. | "doctors" (folded into clinicians) | A diabetes center whose researchers, clinicians and educators work to improve the lives of people with diabetes. | 6 | accepted |
| mass-eye-and-ear | A member of MGB and "the country's oldest" eye and ear, nose and throat hospital, based in Boston. | the "oldest" claim | A Boston hospital for eye, ear, nose and throat care and a member of Mass General Brigham. | 6 (the member relation) | accepted |
| mass-general-brigham | An integrated health care system, plus promotional mission wording. The title also says "Integrated Health Care System". | the mission wording | An integrated health care system. | 5 (the whole value) | accepted |
| massachusetts-general-hospital | Same sentence as Brigham and Women's, with MGH's name. | "world-class", "integrated" | An academic medical center and a founding member of the Mass General Brigham health care system. | **12** | rejected (wording) |

Notes on single lines:
- **Boston Children's.** The paraphrase uses only the clause that is complete in the tag. "Children's hospital" matches the name and the record's `provider_kind` (hospital). The value uses a straight apostrophe in a generic phrase, which is fine; the record's display name keeps U+2019.
- **BIDMC.** The value follows the tag's structure, but it is a plain list of facts, and no run is longer than the five-word list of care types. A looser form is possible if you want one, but it is not required: "A Boston academic medical center offering primary, specialty and emergency care."
- **Brigham and Women's and MGH.** The facts are right. The visible intro on each about page repeats them, calling each hospital a founding member of MGB, a Harvard Medical School teaching hospital and an academic medical center. But each value is the tag minus two adjectives, so it is not the "paraphrased" text the planned reuse line allows. MGB uses the same template sentence for both hospitals, so their descriptions are the same either way.
- **MGB.** Thin but accurate. A fuller description would have to draw on pages beyond the homepage meta.
- **All nine records.** Each description is consistent with the record's `provider_kind` and headquarters: Boston, or Somerville for MGB, and the values place none of them elsewhere.

## Exact replacements for the two rejected lines

- brigham-and-womens-hospital: `An academic medical center that helped found the Mass General Brigham health care system.`
- massachusetts-general-hospital: `An academic medical center that helped found the Mass General Brigham health care system.`

"Helped found" restates "a founding member". With this wording the longest shared run is 4 words ("the Mass General Brigham"). Both values validate against the record schema in an in-memory simulation (below). Re-propose them as a small 82b batch with the same sources and locators.

## Field state (check 2)

- **At the proposals' base commit.** At HEAD `2fd008a`, all nine records have `description.value` null, empty evidence, `review_status` null and `value_status.description` `not_researched`.
- **No uncommitted edits.** None of the nine record files had any.
- **One source each.** Each cited URL matches exactly one registry entry in `dataset/sources.json`, the record's `org-home-*` source, which each record already cites.
- **Shape.** `scripts/check_proposals.py` passes ("9 candidate lines pass format checks").

## Is a meta description a fair source? (check 3)

Yes, for a one-sentence `description`, with limits. It is the organization's own short self-summary, published on its own domain (or, for the three MGB hospitals, on the system page their own domains redirect to). That is the same standing as the about-page text behind the university and research-institute descriptions: MIT, Northeastern, Ai2, Draper and MassRobotics. The limits:

1. **Hidden text.** A reader does not see the tag on the page. The locator must name the tag, as these locators do, so a checker knows to look in the page source.
   - Three pages (Boston Children's, Dana-Farber, Hebrew SeniorLife) have only `name="description"`, with no `og:description`.
   - The shared locator, 'page meta description (name="description" / og:description)', is still accurate, because every page has `name="description"`.
2. **Truncation.** A tag can be cut off, as Boston Children's is. Use only complete clauses, and say so in the locator. The verdict's `checked_locator` does.
3. **Marketing copy.** These tags are written for search results, and every one of them carried a superlative or mission wording. Keep only the type of organization, the services, the place and the system membership, as this batch did. Never carry over rankings, "oldest" or "world leader".
4. **Consistency with the page.** Prefer a tag that matches the page's visible text, where there is any. For BWH and MGH it does: the about-page intro says the same. Where a fuller about page exists, its visible text is the better source, and these values can be replaced later.
5. **Real paraphrase.** Write a real paraphrase, not the tag minus its adjectives; the two rejected lines show the problem. A practical check: no run of more than about 6 words shared with the tag, except for proper names and plain lists of services.

## Reuse lines

Widening is **right and required**. Every current line limits reuse to the name, the organization type and the link, sometimes adding city and state or the founding year, and four say "no … other page text". A description taken from the page is outside all of them. Because each line ends differently, appending the phrase would read badly. Use these exact replacements in `dataset/sources.json`:

| Source IDs | Current reuse | New reuse |
|---|---|---|
| org-home-boston-childrens-hospital, org-home-beth-israel-deaconess-medical-center, org-home-brigham-and-womens-hospital, org-home-dana-farber-cancer-institute, org-home-hebrew-seniorlife | Name, organization type, link, and main-campus city and state only; no street address, phone or other page text. | Name, organization type, link, main-campus city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text. |
| org-home-joslin-diabetes-center, org-home-mass-general-brigham, org-home-massachusetts-general-hospital | Name, organization type and link only. | Name, organization type, link, and a short paraphrased self-description (page meta description) only. |
| org-home-mass-eye-and-ear | Name, organization type, link, and founding year only; no other page text. | Name, organization type, link, founding year, and a short paraphrased self-description (page meta description) only; no other page text. |

- **When to widen.** Widen all nine when the seven accepted lines are applied, so BWH and MGH need no second edit when their replacements land.
- **The applier will not do it.** `apply_reviewed_batch.py` refuses a new-sources entry that differs from a registered one, so this must be a direct edit to `sources.json`, as with the earlier hospital-homepage widening in `871f073`.

## For the applier

1. Apply the 7 accepted lines with `--mode set`. Each source URL resolves to exactly one registered source, so no `--new-sources` is needed.
2. Widen the nine reuse lines as in the table above, in the same commit.
3. Optional locator overrides that name the exact tag:
   - Boston Children's: `homepage <meta name="description">: complete opening clause only (the tag text is cut off mid-sentence)`.
   - Dana-Farber and Hebrew SeniorLife: `homepage <meta name="description">`.
   - The shared locator is accurate as written, so these are not blocking.
4. Re-propose BWH and MGH with the replacements above.
5. **In-memory simulation.** I put each value (and each replacement) into its HEAD record with the line's source and locator, and validated the record against `dataset/record.schema.json`. All validate. Nothing was written to the repo.
