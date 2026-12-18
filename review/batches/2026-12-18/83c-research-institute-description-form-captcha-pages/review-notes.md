# Review notes: batch 83c, research institute `description` (form-CAPTCHA pages and Whitehead)

Independent reviewer, 2026-12-18.

## Result

- **All 6 lines accepted.** No rewording is needed.
- **Four reuse lines must be widened** before or with the apply. The exact text for each is below.
- **The two new source entries are fine as written.**

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The proposals' base is `34be71d`, and HEAD is now `974c6c9`. After `3ed43f7` came `9e29b52` (84, academic-unit headquarters) and then `974c6c9` (81, company legal names).
- **What changed since the base.** No commit from `34be71d` to `974c6c9` touches any of the six records. Between `3ed43f7` and `974c6c9`, none of the four reused sources changed, and neither new ID nor URL was registered.
- **Field state.** At HEAD all six records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "6 candidate lines pass format checks".
- **Schema.** Each record, with the value and evidence written in, validates against `dataset/record.schema.json` in memory. Nothing was written to the record files.
- **Source matching.** Each cited URL matches exactly one entry across `dataset/sources.json` and this batch's `new-sources.json`.
  - The two new IDs are unused. Their URLs are not registered, either exactly or as a www or trailing-slash variant.
  - No other review folder registers them.

## Fetches

Each page was fetched once with curl: a generic desktop Chrome User-Agent, no contact details, following redirects. The fetches ran at 10:29:41 UTC on 2026-12-18 into a new, empty scratch folder. The browser was not used.

| Record | URL | HTTP | Redirects | Tags present | Challenge page? | CAPTCHA element |
|---|---|---|---|---|---|---|
| whitehead | https://wi.mit.edu/ | 200 | 0 | twitter:description only | no | none |
| burning-glass-institute | https://www.burningglassinstitute.org/ | 200 | 0 | name, og, twitter (identical) | no | Turnstile site key on the Webflow newsletter and email forms |
| northeastern-nanosi | https://nanosi.northeastern.edu/ | 200 | 0 | name, og (identical) | no | `g-recaptcha` in a page form; passive Cloudflare `jsd` script |
| mit-stone-center | https://shapingwork.mit.edu/ | 200 | 0 | name, og (identical) | no | `cf-turnstile` fields inside Gravity Forms forms |
| northeastern-roux | https://roux.northeastern.edu/ | 200 | 0 | name, og (identical) | no | `g-recaptcha` inside WPForms forms |
| tufts-wpf | https://worldpeacefoundation.org/ | 200 | 0 | name, og (identical) | no | `cf-turnstile` field inside a Gravity Forms form |

Notes on the challenge check:
- **No challenge pages.** No page has "Just a moment", `cf-chl` or `cf_chl_opt`, and each serves its own full homepage, title and headings.
- **Stone Center and WPF.** My marker script counted one `challenges.cloudflare.com` hit on each page. That hit is the Turnstile `api.js` loader for the form field, not a challenge.
- **Roux.** "Turnstile" appears only in WPForms' validation message strings.

## Line notes

### whitehead: accepted

- **Tag.** `name="description"` and `og:description` are absent. `twitter:description` is the only description tag, and the locator names it: `twitter:description (name="twitter:description")`. That is the same form as the Burnes `og:description` locator.
- **Faithful.** The value keeps "nonprofit … institution", "basic biomedical research" and "improving human health", and drops "world-renowned".
- **Copying.** The longest shared runs are 3 words, both subject terms.
- **No conflict with the record.** The record's host is null, so "A nonprofit institution" says nothing against it.

### burning-glass-institute: accepted

- **Faithful.** The value paraphrases both sentences of the tag: "novel" becomes "new", "drive" becomes "advance", and "real-world" is dropped. It adds no claim.
- **Copying.** Three runs reach 4 words, and all are type or subject terms:
  - "a nonprofit data lab"
  - "data and AI to"
  - "education, workforce trends and"
- **Proposer's notes.** They list only the first of these three runs.
- **How close it is.** The sentence keeps the tag's shape: 16 of its 22 words sit in shared runs of 2 or more. It is still within the rule (no run over 4 words outside names and subject terms), so I accept it as written.

### northeastern-nanosi: accepted (short, but enough)

- **Enough.** The value is 10 words. It keeps everything factual in the tag:
  - the unit type (institute);
  - the subject (semiconductors);
  - all three activities (research, learning, innovation).
- **Dropped.** The rest of the tag is promotional ("global hub", "pioneering").
- **Host.** The record's host link already gives Northeastern, so the sentence does not need to.
- **Copying.** No shared run is 3 words or longer.

### mit-stone-center: accepted

- **Second sentence.** The tag's first sentence is complete, and the value paraphrases only that one. The second sentence ("We identify innovative ways …" toward a more equitable economy) states an aim and is partly promotional, so leaving it out is fine.
- **Copying.** The longest run is "income and wealth inequality" (4 words, a subject term). The other shared runs are 3 words: "opportunities for workers", "job quality and" and "a college degree".
- **"drive".** The value's "drive" is a fair reading of the tag's "contribute to … through the erosion of". It is slightly stronger, though.
- **Optional wording.** If the coordinator prefers the tag's softer verb, this exact text keeps every run at 4 words or fewer: `A center studying how declining job quality and shrinking opportunities for workers who lack a college degree contribute to income and wealth inequality.`

### northeastern-roux: accepted

- **The tag says Maine.** It reads "… AI and life sciences innovation in Maine". In the tag, "in Maine" goes with the innovation. The value moves it to the institute ("institute in Maine"). That is sound for three reasons:
  - the same page's title is "Graduate Innovation Hub in Portland, Maine";
  - the record's headquarters is Portland, Maine, from this same URL;
  - the tag's own "in Maine" remains true of the value.
- **"Northeastern University" for "Northeastern's".** Fine. The page body itself says "Northeastern University's Roux Institute", and the record's host is northeastern-university.
- **Order.** The list order changes (research, graduate education, entrepreneurship), so no shared run reaches 3 words.

### tufts-wpf: accepted

- **Faithful.** "Innovative" is dropped, and the host (Tufts University's Fletcher School) comes from the tag. It matches the record's host link, tufts-university.
- **Copying.** The longest run is "the Fletcher School that" (4 words: a name plus "that").

## Reuse lines

### Widen these four registered sources (exact text)

The pattern follows batch 83. Each line adds ", and a short paraphrased self-description (…)" before " only;", and any "and" already in the list is folded into commas.

- **`org-home-whitehead`**
  - Now: "Name, organization type, link, and main location city and state only; no street address, phone or other page text."
  - New: **"Name, organization type, link, main location city and state, and a short paraphrased self-description (page twitter:description tag) only; no street address, phone or other page text."**
- **`org-page-northeastern-roux-location`**
  - Now: "Main location city and state only; no street address, phone or other page text."
  - New: **"Main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text."**
- **`org-page-mit-stone-center-location`**
  - Now: "Main location city and state only; no street address, phone or other page text."
  - New: **"Main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text."**
- **`org-page-tufts-wpf-location`**
  - Now: "Main location city and state only; no street address, phone or other page text."
  - New: **"Main location city and state, and a short paraphrased self-description (page meta description) only; no street address, phone or other page text."**

The applier refuses a new-sources entry that differs from a registered one, so these are direct edits to `dataset/sources.json`.

### New entries: fine as written

- **`org-home-burning-glass-institute`** (https://www.burningglassinstitute.org/)
- **`org-home-northeastern-nanosi`** (https://nanosi.northeastern.edu/)

Both have reuse "Name, link and a short paraphrased self-description (page meta description) only; no other page text." That matches the batch 83 org-home entries. In both cases the tag used is `name="description"`, so "(page meta description)" is correct. Title, `source_type` (`official_organization_page`) and `checked_on` (2026-12-18) have the same shape as the registered entries.

## Evidence locators

`checked_locator` in each verdict line is the proposal locator, unchanged:
- `page meta description (name="description")` for the five meta-description lines;
- `twitter:description (name="twitter:description")` for Whitehead.

Each falls within its source's widened reuse line.
