# Review notes: batch 94c (reworded academic-unit description)

Independent reviewer, 2026-12-18. The batch's one line, `harvard-seas-applied-math`, is accepted.

## Method

- Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `6c40fa12`, the same as the base commit. `dataset/` has no uncommitted changes.
- I fetched https://seas.harvard.edu/applied-mathematics with curl on 2026-12-18 at 18:14:38 UTC and again shortly after. I used a generic desktop-browser User-Agent and sent no contact details. The page returned HTTP 200 with no redirect and no bot check. I did not use a browser.
- I read the page from its raw HTML: the headings and paragraphs in order.
- For the longest run of words shared with the page, I put the value and the page text in lower case and split them into words. I compared the value with the cited paragraph and with the whole page.
- I checked the record at HEAD: `description.value` is null and `value_status.description` is `not_researched`.
- I checked the new source's id and URL against `dataset/sources.json`. Before comparing URLs I lower-cased them and removed the scheme, a leading `www.` and any trailing slash.
- I did not read the review-notes of batches 94 or 94b, or any other reviewer's scratch notes.

## Findings

- **The page and the locator.** The page has h1 "Applied Mathematics", then h2 "What is Applied Mathematics?", then two paragraphs.
  - Paragraph 1 defines the field.
  - Paragraph 2 begins "Working individually and". It says that faculty and students in Applied Mathematics *seek to* describe, predict, design and control phenomena quantitatively. It adds that this involves studying the relations between models and observations.
  - The locator is exact, and the page belongs to the unit itself.
- **The value.** "An applied mathematics unit whose faculty and students aim to describe, predict and control phenomena quantitatively, studying how models relate to observations."
  - The aim stays an aim: "seek to" becomes "aim to". This fixes the finding from batch 94b.
  - The study of models against observations is stated as fact on the page, and the value states it the same way.
  - "design", "in a range of fields" and the clause on mathematical foundations are left out. Leaving them out adds nothing.
  - The value names no host or parent, so batch 94's finding about "At Harvard SEAS" no longer applies.
  - "unit" is a neutral word: the page itself uses no word for what kind of unit it is.
  - It is one sentence starting "An". It has no promotional wording, names, years or counts.
- **Longest shared run.** 3 words: `faculty and students` and `and control phenomena`.
- **Page fingerprint.** The sha256 fingerprint of the HTML (`b138d5e880c12ee1…`) differs from the proposal's (`7a9b87e08ae29592…`). The page carries Drupal `js-view-dom-id` values, which change whenever the site rebuilds its cache. The cited paragraph appears word for word.
- **The source.** `org-page-harvard-seas-applied-math-home` is not in `dataset/sources.json`, and neither is its URL.
  - Its title, "Applied Mathematics (Harvard SEAS): homepage", matches the record's name and the page title "Applied Mathematics | Harvard SEAS".
  - Its reuse line is accurate.
- **Stale note in the proposal (does not block acceptance).** The proposal's `ambiguity` text still talks about naming Harvard SEAS. The current value does not name it, so that sentence can be ignored when merging.

No replacement text is required.
