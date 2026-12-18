# Review notes: batch 92c (reworded lab descriptions, third round)

**Summary.** I accepted 1 line and rejected 1. MIT MRL is accepted. Lindvall Lab is rejected for one word: "computational" is not in the text its locator names. It comes from the site-header tagline, which neither the locator nor the new source's reuse line covers. The rest of the Lindvall sentence holds. The simplest fix keeps the sentence as it is and widens the locator and the reuse line to name the tagline (exact text below).

Reviewer: independent; did not read any other reviewer or proposer folder or the batch 92 and 92b review notes. Date 2026-12-18.

## Method

- Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `cea0aff758b209470b508e7553b9a32c6fd1d6ab`, which is the batch's base commit. At HEAD, both records have `description.value` null and `field_status.description` set to `not_researched`, and the working tree leaves both records unchanged.
- Fetched both cited URLs with curl and a generic browser User-Agent on 2026-12-18 at 18:38 UTC. Both returned HTTP 200, with no bot check, login wall or redirect. I didn't use a browser.
- Found the text each locator names in the served HTML. I also pulled the whole page's visible text (scripts and styles stripped) and the raw HTML.
- Computed the longest shared run of consecutive words between each value and the whole page text. Words were lowercased and split on non-alphanumerics, so the hyphen in "quality-improvement" splits it into two words. I ran it against the raw HTML too, which includes meta tags.
- `dataset/sources.json`: checked the new source's URL against every source URL, after removing the scheme and `www` and stripping the trailing slash. I also checked the reused source's current entry.

## Findings

### dana-farber-cancer-institute-charlotta-lindvall-lab: rejected

Proposed: "A computational palliative care lab researching technologies that extract information from interactions between clinicians and patients, aiming for scalable quality-improvement programs using methods like natural language processing and deep learning."

- **Locator found.** It names the `div.paragraph` right after `<h2>Welcome to The Lindvall Lab</h2>`, beginning "Our research focuses". The paragraph is present and is the lab's own text on its own site (lindvalllab.dana-farber.org).
- **Fails: "computational" is not in the cited text.** The paragraph never uses the word. It appears only in the site-header tagline above the welcome heading ("COMPUTATIONAL PALLIATIVE CARE RESEARCH", in `td.phone-number div.pstatement` under "Lindvall Lab"), in the `<title>` and in the meta tags.
  - The locator names none of these.
  - The new source's reuse line limits reuse to the "Home page paragraph named in the locator".
  - The paragraph does name computational methods (natural language processing, deep learning), but only in its goal sentence. Reading "computational" into the present-tense description from them would turn an aim into current practice. The batch's own note avoids exactly that.
- **Passes:**
  - "researching technologies that extract information from interactions between clinicians and patients" matches the paragraph's present-tense research focus.
  - "aiming for scalable quality-improvement programs using methods like natural language processing and deep learning" keeps the goal sentence as an aim.
  - Nothing narrows the text, and no host is named.
- **Longest shared run:** 4 words ("scalable quality improvement programs", counting the hyphen as a word break). "natural language processing" and "computational palliative care" are 3-word subject terms.
- **New source** `org-page-dana-farber-cancer-institute-charlotta-lindvall-lab-home`:
  - URL `https://lindvalllab.dana-farber.org/` is not in `sources.json`. The lab's existing source is the different page `/contact.html`.
  - The title "Charlotta Lindvall Lab: Home page" is accurate, and the source type is right.
  - The reuse line is accurate for the paragraph, but it does not cover the tagline that the value relies on.

**Recommended fix: keep the value and widen the locator and the reuse line.** The tagline sits in the site header next to the lab name and also appears in the page title, so it is plainly the lab's own self-description.

- `proposed_value` (unchanged):
  `A computational palliative care lab researching technologies that extract information from interactions between clinicians and patients, aiming for scalable quality-improvement programs using methods like natural language processing and deep learning.`
- `source.locator` (replacement):
  `https://lindvalllab.dana-farber.org/ (curl 2026-12-18 18:38 UTC, HTTP 200): the site-header tagline under "Lindvall Lab" (td.phone-number div.pstatement), "COMPUTATIONAL PALLIATIVE CARE RESEARCH", and the div.paragraph (not a <p>) right after <h2>Welcome to The Lindvall Lab</h2>, beginning "Our research focuses"`
- `reuse` for `org-page-dana-farber-cancer-institute-charlotta-lindvall-lab-home` (replacement):
  `Name, link and a short paraphrased self-description (Home page header tagline and paragraph named in the locator, read in a browser) only; no other page text.`

If the proposer would rather keep the current locator and reuse line, the value has to drop "computational". The next reviewer should then check that "palliative care lab" is supported by the paragraph's third sentence (NLP-based approaches to capture palliative care quality measures).

### mit-mrl: accepted

Proposed: "A laboratory aiming to support MIT's community in materials science and engineering, foster disciplinary and interdisciplinary research, run education and outreach programs and engage with industry."

- **Locator found.** It names the `<p>` in `<footer>`, region-footer-second, beginning "The mission of the MRL is". It is the only `<p>` in that region; the address `<p>` before it is in region-footer-first. The block id is `block-aboutus` and the text opens with "The mission of the MRL", so it is plainly the lab's own self-description on the lab's own site.
- **Aims stay aims.** All four clauses sit under "aiming to", and the page states every one of them as the mission.
- **Wording:**
  - "foster" ≈ "enable".
  - "run" ≈ "develop and sustain".
  - The dropped qualifiers ("broad", "of benefit to society", "effective", "societal") do not narrow the text; "effective" was promotional anyway.
  - "MIT's community in materials science and engineering" keeps the page's community scope.
- **Host.** MIT is named in the cited text and matches `subtype_details.host_organization_id` = `mit`.
- **Format.** One plain sentence starting "A", describing the lab as a whole, with no names, years, counts or rankings.
- **Longest shared run:** 4 words ("disciplinary and interdisciplinary research"). "materials science and engineering" is a subject term; every other run is 3 words or fewer.
- **Reused source** `lab-loc-mit-mrl`:
  - The URL in `reused-sources.json` matches `sources.json`.
  - The title "Materials Research Laboratory (MRL): lab website home page" is accurate.
  - The widened reuse line keeps every exclusion of the current one: no street address, room, phone or other page text.
  - It adds only "a short paraphrased self-description (Home page footer paragraph named in the locator, read in a browser)", which matches this use.
