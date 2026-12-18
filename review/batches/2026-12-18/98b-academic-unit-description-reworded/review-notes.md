# Review notes: batch 98b (reworded academic-unit descriptions)

**Summary.** I accepted both lines: Harvard Business School and the Cummings School of Veterinary Medicine. Each value matches the paragraph its locator names and keeps aims as aims. Neither value uses a year, a count, a person, a ranking or an influence claim. In each value the longest run of words shared with the page is 4, which is within the rule. Both new sources are unregistered, and their titles and reuse lines are accurate. One thing to fix, which doesn't block either line: the HBS proposal's `ambiguity` text still describes the first value. It is not written to the record.

Reviewer: independent. I didn't read any other reviewer or proposer folder or the batch 98 review notes. Date 2026-12-18.

## Method

- Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `79460d943f060db4172adf27e9c45879e92f92c3`, which is the batch's base commit.
  - At HEAD, both records have `description.value` null, empty evidence and `value_status.description` set to `not_researched`.
  - The working tree leaves both records unchanged.
- Fetched both cited URLs with curl and a generic browser User-Agent on 2026-12-18 at 18:57 UTC. I sent no contact details and used no browser.
  - Both returned HTTP 200, with no redirect, bot check or login wall.
  - The Tufts HTML hash matches the proposal's (`51c91d96…`).
  - The HBS hash differs (`8ad1d18c…` against `afbe3ffb…`), because the page is rendered per request. The paragraph text is the page's stored content block, whose CMS entry was last updated in 2024.
- Found the text each locator names in the served HTML and pulled the whole page's visible text, with scripts and styles stripped.
- Computed the longest shared run of consecutive words between each value and the whole page text. Words were lowercased and split on non-alphanumerics. I ran the same check against the raw HTML, which includes the meta description and the embedded CMS data.
- `dataset/sources.json` (1,662 entries, the same in the working tree and at HEAD): checked each new URL against every source URL, after removing the scheme and `www` and stripping the trailing slash. I also checked that the new keys are unused.

## Findings

### harvard-hbs: accepted

Value: "A business school, founded to educate general managers for large organizations, that is now a global learning community working to benefit society."

- **Locator found.** The `<p>` in `div.hbs-split-topper__subtitle` sits right after the visually hidden `<h1>About</h1>` and the title "A Global Community of Learners", and begins "Harvard Business School was founded". It is the first body paragraph, and it is HBS's own text on its own About page.
- **Facts match.**
  - The founding purpose is a past fact. "General managers for large organizations" paraphrases the managers who would lead large-scale organizations. Dropping the Industrial Revolution qualifier generalises the phrase without narrowing it.
  - "Now a global learning community" restates the paragraph's present-tense self-description. "Global" gives scope and is not a ranking or superlative.
- **Promotion removed.** The paragraph's claim that the school influences business and management practice worldwide is left out, as the rules require.
- **Aim kept as an aim.** The page says the school is working to positively impact society. The value says "working to benefit society", which keeps the "working to" form.
- **No year, count or person.** The founding year and "more than a century later" are dropped.
- **No parent.** The paragraph names only Harvard Business School, and the value doesn't use "Harvard". "Business school" is the unit's own designation.
- **Longest shared run: 4.** The run is "to educate general managers", and the next longest runs are 3.
- **New source `org-page-harvard-hbs-about`.**
  - The URL `hbs.edu/about` is not in sources.json. HBS sources there cover only the home page, the BIGS page, the faculty page and the unit pages.
  - The key is unused.
  - The title "Harvard Business School: About page" matches the page title "About \| Harvard Business School".
  - The reuse line is accurate. The footer address block is also a `<p>` that begins "Harvard Business School", but the reuse line's "self-description" excludes it.
- **Non-blocking: stale ambiguity text.** The proposal's `ambiguity` field still says the influence clause is kept, without "worldwide". That describes the first value, not this one. Correct or drop that sentence if the ambiguity text goes into a commit message or PR body.

### tufts-vet: accepted

Value: "A Tufts University veterinary school whose teaching, research, clinical care and community service aim to serve Massachusetts and New England."

- **Locator found.** It names the first `<p>` in `div.text__body` under `<h2>Healing animals. Helping humans. Changing lives.</h2>`, beginning "Cummings School of Veterinary Medicine at Tufts University". The only `<p>` before it in the main content is the dean's testimonial quote, so "second paragraph of body text" is also accurate. It is the school's own Welcome page on vet.tufts.edu.
- **Aim kept as an aim, and not narrowed.** The page says the school is committed to serving the needs of Massachusetts and New England through education, research, clinical care and service to the community. The value says its teaching, research, clinical care and community service "aim to serve" the same region.
  - It names the same four activities and the same region, so it neither states the commitment as fact nor narrows its scope.
  - "Teaching" for education and "community service" for service to the community are plain paraphrases.
- **Parent.** Tufts University is named in the cited paragraph and matches `host_organization_id` `tufts-university`. "Veterinary school" keeps the unit's designation as a school of veterinary medicine.
- **Left out on purpose.** The value drops the 600-acre campus (a count), the clinic towns (detail, so dropping them doesn't narrow), the dean quote (a person) and "diverse and inclusive community" (self-praise).
- **Longest shared run: 4.** There are two: "research, clinical care and" and "Massachusetts and New England", which is proper names.
- **New source `org-page-tufts-vet-about`.**
  - The URL `vet.tufts.edu/welcome` is not in sources.json. Tufts vet sources there cover only the home page, the comparative pathobiology page and the infectious disease and global health page.
  - The key is unused. The `-about` suffix for a Welcome page follows an existing pattern, for example `org-page-harvard-hms-immunology-about` for `immunology.hms.harvard.edu/welcome`.
  - The title matches the page title "Welcome \| Cummings School of Veterinary Medicine", and the bracketed parent is named in the paragraph.
  - The reuse line is accurate. The footer contact `<p>` also begins "Cummings School of", but it is an address, not a self-description.
- **Non-blocking: small wording errors in the ambiguity text.** It calls the page a third-person overview, but the paragraph says "We are". It calls the first paragraph a slogan, but it is a quote from the dean. Neither affects the value or the locator.

## Replacement text

None. Both lines are accepted as proposed.
