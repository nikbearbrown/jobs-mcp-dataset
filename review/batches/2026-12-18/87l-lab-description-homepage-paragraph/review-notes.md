# Review notes: batch 87l, lab `description` from a homepage paragraph

Independent review, 2026-12-18.

- **Base:** `6a93ab7` (the proposer's notes say `0c7336d`).
- **HEAD:** `0c7336d`. The diff from the base to HEAD touches none of the 15 target records.

## Summary

- **Accepted: 14.**
  - Agarwal needs a required locator override (in `checked_locator`) and a new reuse text.
- **Rejected: 1.** Burns drops the page's hedge ("can damage DNA" became "damages DNA"). The exact replacement is below.
- **Blacklow counts as a lab description.** The opening paragraph of the profile is about the laboratory's work, not the head.
- **Richard Liu is fine.** The About page is the record's website_url. Recruiting, promotion and the year are left out.
- **The later-paragraph locators are all right.** Ghobrial, Gouon-Evans, Camargo, Park, Albers, Janeway and Balskus each point to the paragraph actually used.
- **No URL matches more than one source.** Each of the six reused URLs matches only its own registered source, and none of the nine new URLs matches any registered source.

Model agreement is not validation. I reopened every page myself.

## Method and state

- **Fetch.** I fetched each website_url once with curl at about 2 a second, with a generic browser User-Agent; there was no browser use and no sec.gov. All 15 returned HTTP 200.
  - Burns went through two redirects, from `/burnslab` to `/burnslab/`, on the same host.
- **Bot checks.** There are no challenge pages. The marker hits were form widgets and site settings:
  - the BU sites' recaptcha loader regex;
  - Squarespace `captchaSettings` and `recaptchaEnterpriseContext` on the Camargo, Balskus, Park and Liu pages.
- **Locators.** I parsed each page with `python3 -I` in my own scratch folder. I checked each locator's paragraph position, first three words and nearest h1–h3 heading, and read the paragraphs before and after each one.
- **Copying.** I checked every shared word run against the whole page. No value has a run of 5 or more words; the longest is 4.
- **Field state.** All 15 records are null, with no evidence and `not_researched` at HEAD.
- **Hosts.** Camargo, Balskus, Richard Liu and Albers have a null host, and none of their values names one. No value names a host.
- **Format.** `scripts/check_proposals.py` reports "15 candidate lines pass format checks".

## The questions asked

### Blacklow (HMS faculty profile)

Accept: this counts as a lab description, not "only describes the head".

- The opening paragraph is about the laboratory. It says "my laboratory has focused on" signal transduction at the structural and molecular level, and "current studies in the laboratory" centre on Notch.
- Only that paragraph is used. The biography from p2 onward is not.
- The page also says he is a member of DFCI's Department of Cancer Biology, which is consistent with `host_organization_id`.
- The new source's title says "Faculty profile page", which is honest.

### Richard Liu (About page)

Accept.

- **Locator.** The range p1–p2 under "Our Research" on `/about-1` is right, and the anchor "We are recruiting" is the paragraph's real start.
- **Aim kept.** p1 gives the field (organic chemistry) and a "desire to address" energy, sustainability and health challenges, which the value keeps as an aim.
- **Techniques.** p2 lists the techniques the group "will use".
- **Left out.** Recruiting, "push the boundaries", "21st century" and the single-project examples.

### Agarwal (paragraphs 4–7)

The range is not clear as written. A required override is in `checked_locator`.

- **What the range covers.** On the page, p5 and p7 hold only a zero-width space, and p6 is the lead-in "Current research topics include:".
- **Where the telomere work is.** The value's "current work on telomere biology disorders" comes from the first item of the bulleted list after that lead-in, which is not a paragraph at all.
- **The aim is supported.** p4, under "Our approach:", says they "would like to study" genetic blood disorders by returning patients' skin cells to an embryonic-like state.

Required locator:
> Homepage, fourth paragraph of body text, beginning "Certain genetic disorders" (under the heading "Our approach:"), and the first item of the bulleted list that follows "Current research topics include:"

New `reuse` for `org-page-dana-farber-cancer-institute-suneet-agarwal-lab-home` (edit `new-sources.json` before applying):
> Name, link and a short paraphrased self-description (homepage fourth paragraph of body text, under "Our approach:", and the first item of the current research topics list) only; no other page text.

### Later-paragraph locators

Each points to the paragraph actually used:

| Record | Paragraph used | Why not the first paragraph |
|---|---|---|
| Ghobrial | p2 under "About the Ghobrial Lab" (the heading ends in a zero-width space) | p1 is a mission line that is not used |
| Gouon-Evans | p2 | p1 is a title line |
| Janeway | p3 | p1 and p2 are taglines |
| Camargo | p2 | p1 is the lab name |
| Balskus | p3, no heading | p1 is the tagline, p2 is background |
| Park | p2 | p1 is the affiliation and a street address, not used |
| Albers | p2 | p1 is a tagline without "neurodegenerative" |

## Rejection, with exact replacement

**dana-farber-cancer-institute-kathleen-burns-lab** (same source and locator)

- **Problem.** The page says the expression "can damage DNA". The value says it "damages DNA", which states a possible effect as fact.
- **Exact replacement** (23 words; longest copied run "cancer cell biology", 3):
  > A lab studying how repetitive DNA from transposable elements is controlled, and how its expression may harm DNA and influence cancer cell biology.

## Reuse lines to widen (direct edits to `dataset/sources.json`)

Each keeps the current permission and adds a paraphrased self-description from the named paragraph only.

| Source ID | New `reuse` |
|---|---|
| lab-loc-boston-university-rubenstein-lab | Lab location city and state, and a short paraphrased self-description (homepage opening paragraph of body text) only; no street address, room, phone or other page text. |
| lab-loc-dana-farber-cancer-institute-kathleen-burns-lab | Lab location city and state, and a short paraphrased self-description (homepage opening paragraph of body text) only; no street address, room, phone or other page text. |
| lab-loc-harvard-camargo-lab | Lab location city and state, and a short paraphrased self-description (homepage second paragraph of body text) only; no street address, room, phone or other page text. |
| lab-loc-harvard-university-richard-liu-research-group | Lab location city and state, and a short paraphrased self-description (About page first and second paragraphs of body text) only; no street address, room, phone or other page text. |
| lab-loc-mass-general-brigham-albers-lab | Lab location city and state, and a short paraphrased self-description (homepage second paragraph of body text) only; no street address, room, phone or other page text. |
| lab-site-harvard-university-park-research-group | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage second paragraph of body text); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |

Two notes on the sources:

- The title of `lab-loc-harvard-university-richard-liu-research-group` says "lab website home page", but its URL is the `/about-1` page. The text above names the About page. The title could be corrected at the same time.
- The other eight new `org-page-*-home` reuse texts name the right paragraph and match their URLs exactly.

## Not changed

- **Held lines.** I did not review `held.json` (4 lines).
- **Read only.** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-87l`.
