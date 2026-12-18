# Batch 89d review: tufts-epcshd reworded description

**Verdict: accepted (1 of 1).** The value is the closer wording from the 89c review, matched character for character. It fits the cited paragraph.

## Checks
- **Value.** It matches the 89c optional wording exactly.
- **Fit to the paragraph.** I re-fetched https://as.tufts.edu/epcshd/about with curl and a generic browser User-Agent, at 2026-12-18 11:12:17 UTC. It returned HTTP 200, with no redirect and no bot check. The opening paragraph under the h1 "About" is unchanged. It says the department is committed to understanding the lives of children, youth, families and communities. It also says the department is a multidisciplinary community dedicated to applied research and learner-centered teaching. The value says no more than that. The longest run copied from the page is 3 words, with hyphenated words counted as one.
- **Record state.** At HEAD f62d583, which is also the proposal's base, `description` is null and `value_status.description` is `not_researched`.
- **Source.** The source and locator are unchanged from 89c. `org-page-tufts-epcshd-about` is not registered. The only registered epcshd source, `org-page-tufts-epcshd-home`, is the homepage, a different URL. The reuse line, "About page opening paragraph", is correct. `check_proposals.py` passes.

Scratch: <scratch>/reviewer-89d/
