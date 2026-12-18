# Review notes: batch 85, government agency `description` (Massachusetts PE and land surveyor board)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposal. The verdict is in `verdicts.jsonl` in this folder. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

**Rejected, for wording only.** The core of the sentence is faithful and not copied. But one clause, "within the Division of Occupational Licensure", rests on the page's breadcrumb alone, and I don't think that is enough for a description.

Exact replacement, to re-propose as 85b:

`A Massachusetts state licensing board that sets and enforces standards for professional engineers and land surveyors.`

Use the locator `page introduction and meta description (the board's own summary of its role)`. Drop the breadcrumb from the locator, since the value no longer uses it. I would accept this line.

## How I read the page

- **curl.** At 10:13:52 UTC I fetched the page with a generic Chrome User-Agent and no contact details. It returned HTTP 403, a plain mass.gov page: "Not allowed", "This page is forbidden", plus a reference ID. It has no challenge-platform, Turnstile, CAPTCHA or "Just a moment" markers. So this is a refusal, not a bot check.
- **Browser.** At about 10:14 UTC I read the page once in my own built-in-browser tab, read only: no clicks, forms or banner answers. I read it with page scripts that only read. No challenge was shown, and the landed URL was unchanged. I did not touch the "seed" tab, and I closed my tab afterwards.

## Checks

1. **What the page says.**
   - The H1 is "Board of Registration of Professional Engineers and Land Surveyors", which matches the record's display name without "Massachusetts".
   - The intro, the meta description and the og:description are the same three sentences. In summary: the board establishes and enforces the standards for engineers and land surveyors, ensures the quality of its licensees, and puts public health, safety and welfare first.
   - The intro then lists the disciplines the board licenses, and says the board and its subcommittees evaluate and act on license applications.
2. **Paraphrase.**
   - "State licensing board" is supported by the licensing and applications text. The record's `government_level` is already `state`, from the same page.
   - "Sets and enforces standards for professional engineers and land surveyors" restates the first sentence. "Professional" comes from the board's own name.
   - The longest run of words the value shares with the page text is 4 ("engineers and land surveyors"), so nothing is copied.
3. **"Within the Division of Occupational Licensure".**
   - **The only mention is the breadcrumb.** On this page, the Division appears only there: the visible nav (aria-label "Breadcrumbs": Home > Division of Occupational Licensure) and the matching BreadcrumbList JSON-LD. No page text says the board is part of, within, under or supported by the Division.
   - **The page's own structured data points elsewhere.** Its `governmentOrganization` JSON-LD for the board gives `parentOrganization` as `https://www.mass.gov/#organization`, the Commonwealth of Massachusetts, not the Division.
   - **Why that matters.** A breadcrumb is site navigation. It shows where mass.gov files the page, not an administrative or legal relationship. That is fine as supporting context in a locator, as the `government_level` evidence uses it. It is not enough to state the relationship as a fact in a description.
   - **How to restore the clause.** If wanted later, cite a page that says it outright, for example the Division's own org page listing the boards it oversees, or the statute. Register that page as a source. I did not fetch it.
4. **Field state.** At HEAD `aee2e88`, the base commit, `description.value` is null with empty evidence, `review_status` is null and `value_status.description` is `not_researched`. The record file has no uncommitted edits.
5. **Source and reuse.** The URL matches one registered source, `ma-pe-board`. Its reuse line, "Paraphrased factual summary only; no original page text or media.", already covers a paraphrased description, so it needs no widening.
6. **Shape.** `scripts/check_proposals.py` passes. With source `ma-pe-board`, both the proposed value and the replacement validate against `dataset/record.schema.json` in an in-memory simulation. Nothing was written.
