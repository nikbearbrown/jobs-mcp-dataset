# Batch 92b review: reworded lab descriptions (independent reviewer C)

**Summary: 4 accepted, 2 rejected, 0 needs_more_evidence, 0 conflict.** Rejected: `dana-farber-cancer-institute-charlotta-lindvall-lab` (a goal stated as fact) and `mit-mrl` ("community" narrowed to "researchers"). Both have a replacement sentence below that passes every check. All 3 new sources and all 3 widened reuse lines are correct. Register the sources of the lines that end up accepted.

## Method

- Branch `dataset/2026-12-18-reviewed-batches-2`. HEAD is `c1b45b9` and equals the batch's base commit. `dataset/` has no working-tree changes.
- I fetched each cited URL with `curl -L` and a generic desktop-browser User-Agent (no contact details in any header) on 2026-12-18 at 18:32 UTC. I also fetched the Li and LMRT homepages to confirm the links to the cited pages. Every request returned HTTP 200, with no bot check, login wall or rate limit. I used no browser.
- I took the visible text from the served HTML (script and style removed) and read each locator against the raw HTML structure.
- **Longest shared run:** I compared each value against the whole page's visible text, including the title and nav, in two ways:
  - with hyphens, `+` and `&` treated as word breaks (`&` read as "and");
  - with hyphenated words kept whole.
  The table gives the larger result. I also checked meta descriptions; only Lindvall has one, and it is just the lab name.
- **Records:** at HEAD each of the six records has `description.value` null and `value_status.description` = `not_researched`. I read `subtype_details.host_organization_id` for the host rule.
- **Sources:** I normalised each new source URL (scheme, `www.`, trailing slash) and compared it with every URL in `dataset/sources.json` at HEAD. I also checked that none of the new source IDs already exist there.

## Findings

| Record | Verdict | Longest shared run | Note |
|---|---|---|---|
| dana-farber-cancer-institute-charlotta-lindvall-lab | rejected | 4: "scalable quality improvement programs" | Deep learning appears only inside the page's goal sentence; the value says the lab already uses it |
| harvard-university-liu-research-group | accepted | 4: "chemistry and evolution to", "biology and enable new" | Purpose clause kept ("to probe biology and enable new therapies"); the earlier 5-word run is gone |
| mass-general-brigham-haobo-li-lab | accepted | 4: "organ crosstalk in age" | Matches the three research topics; "age-related" restored |
| mass-general-brigham-rahimi-lab | accepted | 3: "type 2 immune", "CD4+ T cell" | Faithful to the lab's stated focus and tools |
| mit-laboratory-for-multiscale-regenerative-technologies | accepted | 4: "preventing understanding and treating", "cancer and acquired infections" | Aim kept ("seeks to apply") |
| mit-mrl | rejected | 4: "materials science and engineering", "disciplinary and interdisciplinary research" | "community at MIT" narrowed to "researchers" |

### dana-farber-cancer-institute-charlotta-lindvall-lab: rejected

- **Locator:** confirmed. The text is a `div.paragraph`, not a `<p>`, directly after `<h2>Welcome to The Lindvall Lab</h2>`, beginning "Our research focuses".
- **What the cited block says:**
  - The research focuses on unnamed "state-of-the-art technologies" that extract actionable information from clinician-patient interactions.
  - The ultimate *goal* is scalable quality-improvement programs that use methods such as NLP and deep learning.
  - NLP-based approaches to capture palliative care quality measures are being developed and tested.
- **The problem:** the value ("lab using natural language processing and deep learning to extract information from interactions ...") states deep learning as a method in current use. The page names deep learning only inside the goal sentence. So an aim is stated as fact.
- **Exact replacement text:**

  > A computational palliative care lab researching technologies that extract information from interactions between clinicians and patients, aiming for scalable quality-improvement programs using methods like natural language processing and deep learning.

  Checks on the replacement:
  - The longest shared run is 4 words ("scalable quality improvement programs", with the hyphen as a word break). Other runs: "computational palliative care", "natural language processing", "and deep learning".
  - It has no host, people, years, counts or promotion ("state-of-the-art" is dropped).
  - The new source's reuse line already covers it.

### harvard-university-liu-research-group: accepted

- **Locator:** confirmed. It is the `<h2>` under `<h1>THE LIU LAB</h1>`, the paragraph "We conduct research in three major areas:", and three H4s (DNA-Templated Synthesis; Protein Evolution & Delivery; Genome Editing).
- **Wording:** "combines ... to probe biology and enable new therapies" keeps the page's purpose clause, so the first rejection ("enable" stated as developing therapies) is fixed. Dropping "Creatively" removes promotion.
- **Host:** none is named, and the record's host is null. The page mentions Harvard and the Broad Institute, but the value does not.

### mass-general-brigham-haobo-li-lab: accepted

- **Locator:** confirmed. Under `<h1>Research</h1>` there are exactly four `<p>` elements: "Research topics:" and topics #1 to #3. A screenshot image comes before them and is not cited.
- **Wording:** each clause matches one topic. "RNA biology" becomes "RNA", and "Molecular mechanism of exercise benefits" becomes "how exercise benefits". "age- and metabolic-related disease" becomes "age-related and metabolic disease", so the first rejection (narrowing to "aging") is fixed.
- **Page:** it is the lab's own Research page, linked from the homepage (`https://lilab.mgh.harvard.edu/research/`). The homepage body has keywords only.

### mass-general-brigham-rahimi-lab: accepted

- **Locator:** confirmed. It is the first `<p>` under `<h2>Welcome to the Rahimi Lab</h2>`, beginning "Type 2 immunity".
- **Wording:** "studying how allergens shape type 2 immune responses and CD4+ T cell fates in vivo" restates the lab's focus ("to define the rules whereby allergens regulate ...") without claiming any result. The four tools match the page.
- **Host:** none is named, and the record's host is null.

### mit-laboratory-for-multiscale-regenerative-technologies: accepted

- **Locator:** confirmed. It is the first and second `<p>` under the H1. In the served HTML the H1 reads "Our focus:  tiny technologies and human health"; the locator's all-caps version is how it renders in a browser. This is cosmetic only.
- **Redirect and link:** `https://lmrt.mit.edu/` redirects to `https://www.lmrt.mit.edu/`, and the homepage nav links to `/research`.
- **Wording:**
  - "seeks to apply" keeps the page's "we seek to leverage", which fixes the first rejection.
  - The page gives liver disease, cancer and acquired infections as examples ("such as") of grand challenges. They are also exactly the three areas the page is organised under (Liver / Cancer / Infection), so listing them does not narrow the lab.

### mit-mrl: rejected

- **Locator:** confirmed. The paragraph sits inside `<footer>` in `region-footer-second`, after the address paragraph, and begins "The mission of the MRL is".
- **Counts as the lab's own self-description:** yes. It is on mrl.mit.edu and names the MRL and its mission.
- **Host:** MIT is named in the cited text ("community at MIT") and matches `host_organization_id` = `mit`.
- **Aim:** kept ("aiming to").
- **The problem:** "support the broad materials science and engineering community at MIT" becomes "support MIT's materials science and engineering researchers". A community includes more people than its researchers, so this narrows what the cited text says.
- **Exact replacement text:**

  > A laboratory aiming to support MIT's community in materials science and engineering, foster disciplinary and interdisciplinary research, run education and outreach programs and engage with industry.

  Checks on the replacement:
  - The longest shared run is 4 words ("materials science and engineering", "disciplinary and interdisciplinary research"). I avoided "materials science and engineering community", which would be a 5-word run.
  - The widened `lab-loc-mit-mrl` reuse line already covers it.

## Sources

**New sources (new-sources.json): all three are correct.** None of the URLs or IDs is in `dataset/sources.json` at HEAD after normalising. The same hosts appear only with other paths: Lindvall `contact.html`, the Li homepage and `/contact-us/`, and LMRT `/directions`. The titles match the pages and the record names. The source type is `official_organization_page`, and `checked_on` is 2026-12-18. The reuse lines follow the existing "paragraph named in the locator, read in a browser" pattern. Register only the sources whose lines are accepted, or whose replacements are accepted:

- `org-page-dana-farber-cancer-institute-charlotta-lindvall-lab-home`: fine. Use it with the Lindvall replacement if that is adopted.
- `org-page-mass-general-brigham-haobo-li-lab-research`: fine.
- `org-page-mit-laboratory-for-multiscale-regenerative-technologies-research`: fine.

**Reused sources (reused-sources.json and notes.md): all three widened lines are correct.** Each matches its current registered entry, keeps "only; no street address, room, phone or other page text", and names the text used:

- `lab-loc-harvard-university-liu-research-group`: names the tagline under "THE LIU LAB" and the three research-area headings. Accepted.
- `lab-loc-mass-general-brigham-rahimi-lab`: names the homepage paragraph beginning "Type 2 immunity". Accepted.
- `lab-loc-mit-mrl`: names the "Home page footer paragraph named in the locator". Accepted. It also covers the MRL replacement. An optional, more self-contained wording would be "(Home page footer paragraph beginning "The mission of the MRL")", but this is not required.
