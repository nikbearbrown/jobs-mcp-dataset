# Batch 92 review B: lines 38 to 74 (lab `description`, pages said to need scripts)

**Verdict: 35 accepted, 2 rejected, 0 needs_more_evidence, 0 conflict.**

- **Rejected (aim stated as fact), exact replacements below:** `mit-mrl` (footer mission statement restated as things the lab does) and `mit-laboratory-for-multiscale-regenerative-technologies` ("seek to leverage" became "applies").
- **One required locator override:** `mit-jones-lab-at-mit`. The value's "find new therapeutic targets" comes from the second paragraph, which the locator leaves out. Its new source needs a matching reuse line (below).
- **Batch-wide provenance error (required fix, 34 of my 37 lines).** `release_or_version` says "scripts required; curl showed no paragraph text". My curl got HTTP 200 for all 37 cited pages, and the cited text is in the served HTML on every one of them, in a `<p>` element on 32. Exact replacement values are below. The values themselves are not affected.
- **Copying:** no value has a copied run over 4 words. The only longer run is CoLab's proper name "Department of Urban Studies and Planning" (6). I checked all 21 "Re-check these values" lines in my range.
- **Holds:** Sengupta is an identity question, a lab versus a multi-lab center. Movement Neuroscience is a URL question: the site has moved and the new site is live.

Model agreement is not validation. I reopened every page myself and did not read the other reviewer's files.

## Method

- **State.** HEAD is `6c40fa12` and the proposals' base is `ebacda78`. `git diff` from base to HEAD touches none of my 37 record files. At HEAD all 37 have `description` null (no evidence), and `value_status.description` is `not_researched`.
- **Fetching.** All 37 cited URLs were fetched with curl on 2026-12-18 between 18:16:59 and 18:17:51 UTC, at about 1 a second, with a generic desktop-browser User-Agent and no contact details. All returned HTTP 200 with no redirect. Per-line times are in each verdict's `reason`.
  - I also fetched 8 related URLs between 18:23:22 and 18:23:35 UTC: the record homepages behind the six linked-page lines, Saavedra's Contact page and Jones's record URL without the slash.
  - LMRT's `lmrt.mit.edu` redirects in 1 hop to `www.lmrt.mit.edu`. Every linked page is linked from its record's homepage.
- **No browser was needed.** Every locator's anchor, and every heading quoted in a locator, is in the served HTML. Following the brief, I used curl only: I opened no browser tab and did not touch the shared browser pane. No login wall, CAPTCHA, bot check or rate limit came up, and sec.gov was not fetched.
- **Locators.** I parsed each page with `python3 -I` from my scratch folder. For each locator I checked:
  - the `<p>` position, counting non-empty `<p>` elements in document order;
  - the nearest heading;
  - that the anchor is unique on the page. "The Stott laboratory" appears twice, both times inside the cited paragraph.
  Every count in my range matches the served page, except the three "under the heading" wordings noted under Locator overrides.
- **Copy check.** Each value was compared with the whole page text (body, `<title>`, meta description and og tags):
  - lower-cased, with punctuation dropped and "&" read as "and";
  - with hyphens both joined and split.
  The longest runs are in each `reason`.
- **Content.** Every value:
  - is one sentence starting "A" or "An", 25 words or fewer;
  - has no names, years, counts (CD8+ is a subject term) or promotion.
  Aims stay aims in every accepted line.
- **Hosts.** Five values name a host, and each is named in the cited text and matches `host_organization_id`:
  - CoLab, Political Economy Lab and MRL: MIT, host `mit`. MRL's footer says "at MIT", and my replacement keeps that.
  - Plasticity and Reality Design: Northeastern University, host `northeastern-university`.
  - No other value names a host. That includes pages that name a hospital or institute: Hollenhorst, ESNL, Vazquez-Garcia, Jones, Ringel and Li.
- **Sources.** The 22 new sources in my range:
  - have ids not in `dataset/sources.json`;
  - have URLs not registered there, after normalising scheme, `www.` and the trailing slash;
  - are each cited exactly once in the batch.
  The 15 reused sources are registered at the exact cited URL. Each one's "Current" line in notes.md matches `sources.json`.
- **Scratch:** `<scratch>/reviewer-92b/`, holding pages/, text/, full/ (block listings), extra/, held/, compare-runs.txt and scripts/. No page text was written to the repository.

## Required fix: `release_or_version` (34 lines)

The proposer's own notes say these pages were rendered once in a browser, and the "curl showed no paragraph text" claim was not re-tested on these pages. It is contradicted:
- **On all 31 homepage-cited lines,** the cited text is in the served HTML.
- **For the linked-page lines,** the homepage claim fails for Stern (the homepage has a tagline `<p>`), CoLab (two tagline `<p>`s) and LMRT, whose homepage has a one-sentence lab description in a `<p>`. It holds for Tesfaigzi, Wein and Sustainability Science, whose served homepages have no `<p>` text. Those three keep their text.

Replace `source.release_or_version` with these exact values. They keep the time and any redirect or final-URL note:
- the 31 homepage lines drop the parenthetical;
- Stern, CoLab and LMRT get a neutral "(a same-site page linked from the record's homepage, read in the same browser session)" instead.

```json
{
 "mass-general-brigham-solt-laboratory": "Live page rendered in a browser 2026-12-18 17:54 UTC",
 "mass-general-brigham-stern-lab": "Live page rendered in a browser 2026-12-18 17:55 UTC (a same-site page linked from the record's homepage, read in the same browser session)",
 "mass-general-brigham-stott-lab": "Live page rendered in a browser 2026-12-18 17:55 UTC",
 "mass-general-brigham-the-dwyer-lab": "Live page rendered in a browser 2026-12-18 17:56 UTC",
 "mass-general-brigham-the-hollenhorst-laboratory": "Live page rendered in a browser 2026-12-18 17:56 UTC",
 "mass-general-brigham-the-laboratory-for-emotion-and-social-neuroscience": "Live page rendered in a browser 2026-12-18 17:56 UTC",
 "mass-general-brigham-translational-neuro-oncology-lab": "Live page rendered in a browser 2026-12-18 17:57 UTC",
 "mass-general-brigham-van-galen-lab": "Live page rendered in a browser 2026-12-18 17:57 UTC",
 "mass-general-brigham-vazquez-garcia-laboratory": "Live page rendered in a browser 2026-12-18 17:57 UTC",
 "mass-general-brigham-vesela-kovacheva-lab": "Live page rendered in a browser 2026-12-18 17:58 UTC",
 "mit-dusp-colab": "Live page rendered in a browser 2026-12-18 17:59 UTC (a same-site page linked from the record's homepage, read in the same browser session)",
 "mit-dusp-political-economy-lab": "Live page rendered in a browser 2026-12-18 17:59 UTC",
 "mit-gabrieli-lab": "Live page rendered in a browser 2026-12-18 17:59 UTC",
 "mit-jones-lab-at-mit": "Live page rendered in a browser 2026-12-18 17:59 UTC; final URL https://www.thejoneslaboratory.com/ (the record's website_url without the trailing slash)",
 "mit-laboratory-for-multiscale-regenerative-technologies": "Live page rendered in a browser 2026-12-18 18:00 UTC (a same-site page linked from the record's homepage, read in the same browser session); the record's website_url https://lmrt.mit.edu/ redirected to https://www.lmrt.mit.edu/",
 "mit-mrl": "Live page rendered in a browser 2026-12-18 18:00 UTC",
 "northeastern-university-collaborative-social-systems-lab": "Live page rendered in a browser 2026-12-18 18:00 UTC",
 "northeastern-university-day-laboratory": "Live page rendered in a browser 2026-12-18 18:01 UTC",
 "northeastern-university-ebong-laboratory": "Live page rendered in a browser 2026-12-18 18:01 UTC",
 "northeastern-university-hughes-lab": "Live page rendered in a browser 2026-12-18 18:01 UTC",
 "northeastern-university-mattos-laboratory": "Live page rendered in a browser 2026-12-18 18:02 UTC",
 "northeastern-university-mhealth-research-group": "Live page rendered in a browser 2026-12-18 18:02 UTC",
 "northeastern-university-plasticity-in-neurodevelopment-lab": "Live page rendered in a browser 2026-12-18 18:02 UTC",
 "northeastern-university-reality-design-lab": "Live page rendered in a browser 2026-12-18 18:03 UTC",
 "northeastern-university-reid-lab": "Live page rendered in a browser 2026-12-18 18:03 UTC",
 "northeastern-university-saavedra-laboratory-of-host-microbe-interactions": "Live page rendered in a browser 2026-12-18 18:03 UTC; final URL https://www.saavedralab.com/ (the record's website_url without the trailing slash)",
 "northeastern-university-social-development-and-wellbeing-lab": "Live page rendered in a browser 2026-12-18 18:03 UTC",
 "northeastern-university-technology-equity-and-accessibility-lab": "Live page rendered in a browser 2026-12-18 18:04 UTC",
 "northeastern-university-tian-research-laboratory": "Live page rendered in a browser 2026-12-18 18:04 UTC",
 "northeastern-university-vahabikashi-lab": "Live page rendered in a browser 2026-12-18 18:04 UTC",
 "northeastern-university-weng-laboratory": "Live page rendered in a browser 2026-12-18 18:05 UTC",
 "ragon-institute-of-mass-general-brigham-mit-and-harvard-ringel-lab": "Live page rendered in a browser 2026-12-18 18:05 UTC",
 "whitehead-institute-for-biomedical-research-jain-lab": "Live page rendered in a browser 2026-12-18 18:05 UTC",
 "whitehead-institute-for-biomedical-research-li-lab": "Live page rendered in a browser 2026-12-18 18:05 UTC"
}
```

The locators' own "Rendered in a browser … UTC:" prefixes are true and can stay.

## Locator overrides

Only `mit-jones-lab-at-mit` is required. The other three are safe clarifications of the "second paragraph under the heading" wording: in each, the cited `<p>` is second on the page but first under the named heading.

```json
{
 "mit-jones-lab-at-mit": "Rendered in a browser 2026-12-18 17:59 UTC: Home page, the H4 heading \"Computational Cancer Systems Biology\" and the first and second paragraphs under it, beginning \"We are an\" and \"Our unifying goals\"",
 "mass-general-brigham-stern-lab": "Rendered in a browser 2026-12-18 17:55 UTC: Research page (linked from the homepage, whose rendered body has only a tagline), first paragraph under the H1 heading \"Research\" (the second non-empty <p> on the page), beginning \"We focus on\"",
 "northeastern-university-ebong-laboratory": "Rendered in a browser 2026-12-18 18:01 UTC: Home page, first paragraph under the H3 heading \"Welcome\" (the second non-empty <p> on the page), beginning \"In vascular regions\"",
 "mit-gabrieli-lab": "Rendered in a browser 2026-12-18 17:59 UTC: Home page, the H2 heading below the H1 \"Gabrieli Laboratory\" (its text sits in a <p> inside the H2, the second non-empty <p> on the page), beginning \"Our goal is\""
}
```

The required Jones locator is also in that line's `checked_locator`. The other three lines' `checked_locator` keep the proposer's locator, which is still unambiguous through its unique anchor.

## Rejected lines: exact replacements

Copy checks were run against the same page text. Neither replacement names a person or year, and each keeps the same source and locator.

| Record | Problem | Exact replacement | Words | Longest run |
|---|---|---|---|---|
| `mit-mrl` | The footer paragraph is MRL's mission ("The mission of the MRL is to support …, to enable …, to develop and sustain … outreach programs, and to engage with industry"). The value states all four as things the lab does. The footer text itself counts: it names MRL and is plainly its own self-description. | A laboratory aiming to support MIT's materials science and engineering researchers, foster disciplinary and interdisciplinary research, run education and outreach programs and engage with industry. | 25 | 4 ("materials science and engineering", "disciplinary and interdisciplinary research") |
| `mit-laboratory-for-multiscale-regenerative-technologies` | P2 says "we seek to leverage these tools for grand challenges … such as preventing, understanding and treating" these diseases. The value says the lab "applies" them. | A lab that seeks to apply nanotechnology, microfabrication and advanced manufacturing tools to preventing, understanding and treating liver disease, cancer and acquired infections. | 23 | 4 ("preventing understanding and treating", "cancer and acquired infections") |

## Reused sources in my range: widened reuse lines

All 15 of the proposer's widened lines keep every exclusion in the current line, which I checked against `dataset/sources.json`.

- **Accepted as written (13):** `lab-site-mass-general-brigham-solt-laboratory`, `lab-site-mass-general-brigham-the-dwyer-lab`, `lab-site-mass-general-brigham-the-hollenhorst-laboratory`, `lab-site-mass-general-brigham-vesela-kovacheva-lab`, `lab-loc-mit-mrl` (it also covers the MRL replacement), `lab-loc-northeastern-university-ebong-laboratory`, `lab-loc-northeastern-university-plasticity-in-neurodevelopme`, `lab-loc-northeastern-university-reid-lab`, `lab-loc-northeastern-university-social-development-and-wellb`, `lab-loc-northeastern-university-tian-research-laboratory`, `lab-loc-northeastern-university-vahabikashi-lab`, `lab-loc-ragon-institute-of-mass-general-brigham-mit-and-h-3` and `lab-loc-whitehead-institute-for-biomedical-research-li-lab`.
- **Tighten (2).** The cited text is not a paragraph, so the line should name what it is:
  - `lab-site-mass-general-brigham-the-laboratory-for-emotion-and-social-n`: `Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page rich-text block named in the locator, read in a browser); no other page text or media.`
  - `lab-loc-mit-gabrieli-lab`: `Lab location city and state, and a short paraphrased self-description (Home page H2 heading named in the locator, read in a browser) only; no street address, room, phone or other page text.`
- **Optional style point.** The proposer's `lab-loc-*` lines read "…, read in a browser), only; no street …". Dropping the comma before "only", as in batch 87l, reads better. It changes no meaning.

## New sources: one reuse line to change

`org-page-mit-jones-lab-at-mit-home` needs a reuse line to match the required locator. Edit `new-sources.json` before applying:

> Name, link and a short paraphrased self-description (Home page H4 heading and the first two paragraphs under it, named in the locator, read in a browser) only; no other page text.

The other 21 new sources' reuse lines name the right page and part.

## Points the brief asked about

- **Saavedra** (`northeastern-university-saavedra-laboratory-of-host-microbe-interactions`): same lab, accepted.
  - The page `<title>` and site name are "Saavedra Lab", at the record's own website_url.
  - The H1 "Laboratory of Cell Death & Immune Responses" heads the research statement.
  - The site's Contact page gives a Northeastern University address, matching the host.
  - The record's display name ("… of Host-Microbe Interactions") may be out of date. That is a separate `display_name` question; the value names neither.
- **MRL footer.** It counts: it is plainly MRL's own self-description. The line is rejected only for the mission-as-fact wording.
- **CoLab and Political Economy Lab hosts.** Both texts say "MIT Department of Urban Studies and Planning", and the host is `mit`.
- **Jennifer Brown** is not in my range.
- **Optional wording, Mattos** (accepted). "Understanding structural and functional relationships amongst signaling proteins" is read by the value as structure–function relationships, which is the usual sense. A more literal alternative is "A lab studying the structural and functional relationships among signaling proteins." It is 11 words, and its longest run is 4 ("structural and functional relationships").
- **Optional wording, Kovacheva** (accepted). "to build tools that improve health in pregnancy" sits inside the purpose clause, so it reads as an aim. "tools aimed at improving health in pregnancy" would make that explicit.

## Held lines: spot-checks

- **`mass-general-brigham-sengupta-lab`: an identity question, which then decides the URL.**
  - The record's website_url (`https://www.cetbwh.org/`, curl 18:24:04 UTC, HTTP 200) is the homepage of a Center for Engineered Therapeutics.
  - Its served homepage never names Sengupta.
  - The site's Directors page (curl 18:24:17 UTC) says a Sengupta lab for engineered therapeutics is led by one of the center's directors.
  - So the site describes a multi-lab center, of which this lab is one part, and the center's About text is not this lab's description.
  - A person must decide whether the record is the lab, which needs its own page (or none), or the center. The hold is right.
- **`northeastern-university-laboratory-for-movement-neuroscience`: a URL question; identity looks fine.**
  - The record's website_url (`https://www.northeastern.edu/tuniklab/`, curl 18:24:05 UTC) redirects in 1 hop to `https://tuniklab.sites.northeastern.edu/`.
  - That page's title is "Tunik Lab - MNL", and it says only that the site has moved, linking to `https://movementneurosciencelab.sites.northeastern.edu/`.
  - The new site returns HTTP 200 (18:24:30 UTC), titled "Movement Neuroscience Lab at Northeastern". It is not registered in sources.json.
  - A person should update `website_url` with a source before a description is proposed from the new site. The hold is right. I did not read the new site's text for a description.

I did not review the other four holds.

## Not changed

I wrote only `verdicts-b.jsonl` and `review-notes-b.md` in this folder. No records, sources, scripts or git state were changed.
