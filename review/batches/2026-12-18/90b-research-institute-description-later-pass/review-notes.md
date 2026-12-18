# Batch 90b review: research-institute `description`, later pass

**Verdict: all 4 accepted.** Three edits are needed before applying:
- MassINC needs a locator override.
- MassINC's new source needs a matching reuse text.
- The reused Leadership Center source needs a widened reuse line.

The exact text for each is below.

## Checks
- **Fetching.** I re-fetched the 4 cited pages with curl and a generic browser User-Agent, at 11:45:58–11:45:59 UTC on 2026-12-18. All four returned HTTP 200, with no redirect and no bot check. I used no browser and sent no contact headers. I also re-fetched the Leadership Center record's website_url, /welcome, at 11:46:00 UTC.
- **Support.** Every clause of every value is in the cited paragraphs. No value names a host or a person.
- **Copied runs.** Checked with hyphenated words both joined and split. No run is over 4 words, and each 4-word run is part of a name.
- **Record state.** The proposals' `base_commit` is a9caee8, but notes.md says af3dcda. HEAD is af3dcda. None of the 4 records changed between those commits. Each still has `description` null and `not_researched`.
- **Sources.** No new source id or URL is already registered, and each URL is cited once. `check_proposals.py` passes.

## Points the coordinator asked about
- **MassINC (two paragraphs combined): accepted.** The paragraph beginning "We believe public" gives the three divisions. The "Our Mission" paragraph gives "nonpartisan research, reporting" and Massachusetts. The intro line under the h1 says the same. "Polling" comes from the MassINC Polling Group's own name.
  - The locator's "first and second paragraphs of body text" skips the visible intro line under the h1, so a reader counting paragraphs would land on the wrong ones.
  - Locator override (exact): `About Us page: the paragraph beginning "We believe public" (its list of three divisions) and the paragraph under "Our Mission"`
  - Matching reuse text for new source `org-page-massinc-about` (exact): `Name, link and a short paraphrased self-description (About Us page: the paragraph beginning "We believe public" and the "Our Mission" paragraph) only; no other page text.`
- **SSEHRI (paragraphs 2–4): accepted.** These are the first three of five one-line work-area headings after "SSEHRI works on the following areas". The value restates those three accurately, as present work. Leaving out the last two areas (biomonitoring and low-cost monitoring tools) omits detail but misstates nothing. The opening paragraph names the sponsoring colleges and is correctly left out.
  - The locator and reuse line ("second to fourth paragraphs") match the page's own `<p>` blocks.
- **mit-sloan-leadership (redirect): accepted.** The record's /welcome URL redirects in one hop to the cited our-impact URL, and the fetched bytes are identical to the cited page. The reused source `org-page-mit-sloan-leadership-location` is registered at that exact our-impact URL. So the source URL matches the page actually used. The value uses only the second paragraph, which follows the slogan line.
- **mit-iwer: accepted.** Every clause is in the "IWER is a" paragraph under "Welcome to IWER".

## Widened reuse line (exact; keeps what it already allows)
- `org-page-mit-sloan-leadership-location`:
  `Main location city and state, and a short paraphrased self-description (Leadership Center page second paragraph, beginning "At the MIT Leadership Center") only; no street address, phone or other page text.`

## Scratch
- Folder: <scratch>/reviewer-90/
- `pages/` and `extra/` hold the fetched pages, each with its own `meta.tsv`.
