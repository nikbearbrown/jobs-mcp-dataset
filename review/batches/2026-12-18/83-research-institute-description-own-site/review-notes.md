# Review notes: batch 83, research institute `description` (own-site meta descriptions)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's scratch folder. I fetched every page again myself with curl, wrote my own checking code in my own folder, and ran it with `python3 -I`. The browser was not needed. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in proposal order. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

| Verdict | Count | Records |
|---|---|---|
| accepted | 19 | all except the two below |
| rejected, slogan | 1 | tufts-feinstein |
| rejected, wording only | 1 | tufts-circle (exact replacement below) |

- **The 19 accepted values are faithful.** Each states only what the tag says and adds no claim. Promotional words are gone, and every copied run is at most 4 words: names, subject terms, or "expertise, support and connections".
- **tufts-feinstein is rejected.** Its tag is a one-line mission slogan with no kind of work and no field. It needs a fuller self-description from another page.
- **tufts-circle needs one word dropped.** "Independent" sits badly in a record whose host is Tufts. Replacement: `A nonpartisan research organization that studies civic engagement among young people in the United States.`
- **Reuse lines.** The widening is required for the 9 reused sources; exact text is in the "Reuse lines" section. The 12 new lines are right. Two lines (Haystack and Burnes) should name og:description, and the new Feinstein source should not be registered.

## How I fetched

- **Tools.** `curl` with a generic desktop Chrome User-Agent and no contact details in any header. Requests sent `Accept` and `Accept-Language: en-US`, used `--compressed`, followed redirects, and had a 30-second limit.
- **Where things went.** Pages are in the new folder `<scratch>/reviewer-83/dl/`. Scripts are in `<scratch>/reviewer-83/bin/`. The extracted tags are in `<scratch>/reviewer-83/tags.json`.
- **Reading.** My own standard-library parser read `name="description"`, `og:description` and `twitter:description`. It also counted challenge and CAPTCHA markers.
- **When.** All 21 URLs returned HTTP 200, between 10:20:57 and 10:21:02 UTC on 2026-12-18. No form was submitted, and sec.gov was not fetched.
- **Copied runs.** I measured the longest run of words each value shares with its tag. Text was lowercased with punctuation removed, "&" read as "and" and "non-partisan" as "nonpartisan". My numbers match the proposer's: the maximum is 4 words for every line.
- **Hashes.** Most pages carry per-request markup, so I did not compare html hashes; the tag text is what matters. Every tag the proposer describes is on the page as described, except the harvard-mrsec truncation (see point 5).

## The checks asked for

### 1. Tag, faithfulness, copied runs, field state

Each verdict gives the tag in paraphrase, what was dropped and the longest copied run. In summary:

| Record | Tag used | Longest run | Notes | Verdict |
|---|---|---|---|---|
| mit-deshpande | name | 3 | drops "transformative" | accepted |
| harvard-hls-iemi | name | 3 | drops "root and branch"; three tags differ, name is the fullest | accepted |
| mit-haystack | og | 4 (subject list) | name tag is a short tagline | accepted |
| mit-mcgovern | name | 3 | drops "greatest challenges of modern science" | accepted |
| mit-trust-center | name | 4 | drops "effective" | accepted |
| tufts-circle | name | 4 ("in the United States") | "independent" vs host Tufts | **rejected (wording)** |
| hks-cpl | name (landed page) | 4 | see point 2 | accepted |
| massbudget | name | 3 | see point 4 | accepted |
| hks-bloomberg-cities | name | 3 | thin; see point 3 | accepted |
| tufts-feinstein | name | 3 | slogan; see point 3 | **rejected** |
| northeastern-insi | name | 4 | vision line; see point 3 | accepted |
| harvard-iop | name | 4 (names) | see point 4 | accepted |
| harvard-hbs-ai-institute | name | 4 (name, subject terms) | | accepted |
| harvard-mrsec | name, first sentence | 4 | see point 5 | accepted |
| harvard-gse-developing-child | name | 4 | see point 4 | accepted |
| northeastern-burnes | og | 3 | name tag is a learner-facing tagline | accepted |
| mit-picower | name | 4 (subject terms) | | accepted |
| mit-ipc | name | under 3 | | accepted |
| harvard-hls-clje | name | 4 | see point 4 | accepted |
| hsl-marcus | name | 4 (names) | og is only the name; drops "national senior care leader" | accepted |
| hks-belfer | name | 4 (subject terms) | drops "hub" | accepted |

- **Field state.** At HEAD `bb43c90`, which is the proposals' `base_commit`, all 21 records have `description.value` null, empty evidence, `review_status` null and `value_status.description` `not_researched`. No dataset file has uncommitted edits. (The coordinator's message named `aee2e88` as the base; the proposals and `notes.md` say `bb43c90`, which only added the PE board description.)
- **Consistency with the records.** Every value fits its record's host. "MIT …" fits host mit, "Harvard Kennedy School …" and "Harvard Business School …" fit host harvard-university, and "part of Hebrew SeniorLife" fits host hebrew-seniorlife. The one problem is CIRCLE's "independent" (below).

### 2. Redirects

- **hks-cpl.** `https://cpl.hks.harvard.edu/` returns **301** to `https://www.hks.harvard.edu/centers/cpl`.
  - The landed page's title is "Center for Public Leadership | Harvard Kennedy School", and all three tags name the Center. So the tag is the Center's own self-description on its parent's site, like the MGB-hosted hospital pages in batch 82.
  - Citing the record's `website_url` is right, because that is the URL that leads to the tag.
  - Optional locator override: `meta name="description" on the landing page (https://www.hks.harvard.edu/centers/cpl, reached by 301 from the cited URL)`.
  - The record's website itself now redirects. That is for a later website pass, not this batch.
- **hks-bloomberg-cities.** `https://cities.harvard.edu` returns **301** to `https://www.cities.harvard.edu/`. This is a host change only, and the tag on the landed page is the center's own.
- **tufts-feinstein and harvard-iop.** `https://fic.tufts.edu` and `https://iop.harvard.edu` are **not redirects**: both return 200 directly. The "/" is only HTTP's empty-path rule; a URL with no path requests "/".
- **Citing without the slash or www is fine.** The cited URLs equal the records' `website_url` values exactly, and the applier matches source URLs as exact strings. No registered source has a slash or www variant of any of the 12 new URLs, so no near-duplicate is created.

### 3. Thin tags

- **tufts-feinstein: slogan, rejected.**
  - Both tags are the same one-line mission phrase: strengthening the humanity and dignity of people in crises through evidence and learning.
  - It has no noun for what the center is or does (research, teaching, programs) and names no field.
  - The value is the slogan with "A center that uses" in front, and no factual sentence can be built from this tag.
  - Hold until a fuller self-description, such as an about page, is cited. Do not register `org-home-tufts-feinstein`, because nothing accepted cites it. (The applier registers only cited sources anyway.)
- **northeastern-insi: vision statement, accepted.**
  - It names a concrete research area: efficient, secure, fast wireless communications. That matches the institute's name (Intelligent Networked Systems).
  - "Working toward" is a fair reading of an institute's stated vision, and the value claims no results.
- **hks-bloomberg-cities: tagline, accepted.**
  - It says what the center does (it equips current and future city leaders worldwide with skills) and why.
  - That is a thin description, not a slogan.

### 4. Word changes

All four are fair:
- **massbudget: "Massachusetts" for "the Commonwealth".** "The Commonwealth" in a Massachusetts organization's own text means Massachusetts. Its name is Massachusetts Budget and Policy Center, and its title says "Mass.".
- **harvard-hls-clje and harvard-gse-developing-child: "fairer" for "equitable" or "more equitable".** "Fairer" is the plain-language sense of the word. Keeping the original word would create 6-word copied runs ("an equitable economy and democracy"; "more equitable outcomes for young children").
- **harvard-iop: "in memory of" for "as a living memorial to".** This is a faithful restatement. "Founded" for "established" is also fine. This value includes the founding year 1966; the record's `founded_on` is null and could take it in a later founded-on pass.

### 5. Truncation (harvard-mrsec)

In my fetch the tag is **not** cut off. It is three complete sentences, 554 characters, ending in a full stop ("…for interdisciplinary work."). The proposer may have seen a cut-off display.

Either way, the value uses only the first sentence, which is right: the other two sentences are general praise of Harvard. Optional locator override: `page meta description (name="description"), first sentence`.

### 6. Cloudflare script

mit-deshpande, mit-ipc and harvard-gse-developing-child are served by Cloudflare (`server: cloudflare`, a `cf-ray` header) with HTTP 200 and normal page content. Each loads only the passive `/cdn-cgi/challenge-platform/scripts/jsd/main.js` detection script. None has `cf-chl` markers, "Just a moment", Turnstile, CAPTCHA or "verify you are human" text. No challenge is shown, so they are fine to use.

I also confirmed the proposer's reading of four other pages: northeastern-insi, harvard-hbs-ai-institute, northeastern-burnes and tufts-feinstein. Their "captcha" matches are only a forms plugin's configuration and error strings, such as "Google reCAPTCHA verification failed" or "captcha":"Captcha". There is no reCAPTCHA, Turnstile or hCaptcha script or widget.

### 7. Reuse lines

- **The 12 new `org-home-*` lines** read: "Name, link and a short paraphrased self-description (page meta description) only; no other page text." That is right and narrow, with two notes:
  - `org-home-northeastern-burnes` uses og:description. For precision, write "(page og:description tag)" instead of "(page meta description)".
  - Do not register `org-home-tufts-feinstein`, since its line is rejected.
- **The 9 reused lines need widening. Exact texts:**

| Source ID | Current reuse | New reuse |
|---|---|---|
| org-page-mit-deshpande-location, org-page-mit-mcgovern-location, org-page-mit-trust-center-location, org-page-northeastern-insi-location, org-page-mit-picower-location, org-page-mit-ipc-location, org-page-hks-belfer-location | Main location city and state only; no street address, phone or other page text. | Main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text. |
| org-page-mit-haystack-location | Main location city and state only; no street address, phone or other page text. | Main location city and state, and a short paraphrased self-description (page og:description tag) only; no street address, phone or other page text. |
| org-id-check-tufts-circle | Official organization or campus name, website, and main location city and state only; no street address, phone or other page text. | Official organization or campus name, website, main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text. |

- **One pattern, if you prefer.** Insert ", and a short paraphrased self-description (page meta description)" before " only;". Fold any "and" already in the list into commas, and say "og:description tag" where that is the tag used.
- **CIRCLE timing.** Widen `org-id-check-tufts-circle` when the CIRCLE replacement (83b) is applied. If 83b follows straight away, as 82b did, widening all nine now is fine.
- **How to apply.** This is a direct edit to `dataset/sources.json`. The applier does not change registered entries.
- **Optional.** The eight location sources' titles end "homepage (location)". They now support a description too, and you could drop "(location)", though the titles need not change.

## Exact replacement

- tufts-circle: `A nonpartisan research organization that studies civic engagement among young people in the United States.`
  - Its longest copied run is 4 words ("in the United States").
  - It uses the same source (`org-id-check-tufts-circle`) and locator.
  - Re-propose it as 83b.

## Other checks

- **Shape.** `scripts/check_proposals.py` passes ("21 candidate lines pass format checks").
- **In-memory simulation.** I set each value, and the CIRCLE replacement, on its HEAD record with the line's source ID and locator. Every source URL resolves to exactly one entry in `sources.json` plus `new-sources.json`. All records validate against `dataset/record.schema.json`. Nothing was written.

## Comments on the holds (not asked; for the coordinator)

I did not review `held.json` line by line. Two of the proposer's open questions:
- **Form CAPTCHAs** (nanosi, roux, burning-glass, stone-center, tufts-wpf). A CAPTCHA inside a contact or newsletter form does not gate the page, and reading a meta tag with curl never meets it. If the rule is meant for gates and challenges, as I read it, these five can be proposed under the same method. That is your call.
- **whitehead's twitter:description.** It is the organization's own meta tag, just like og:description. I see no reason to treat it differently, provided the locator names it.

## For the applier

1. **Apply the 19 accepted lines** with `--mode set` and `--new-sources new-sources.json`. Only the 11 cited new sources get registered; Feinstein's is skipped automatically.
2. **Widen the 8 location reuse lines** as in the table above, in the same commit. Widen CIRCLE's line with 83b.
3. **Optional locator overrides:**
   - hks-cpl: name the landing page.
   - harvard-mrsec: "first sentence".
4. **Re-propose** tufts-circle as 83b with the replacement. Leave tufts-feinstein held until a better source is cited.
