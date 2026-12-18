# Review notes: batch 87e, lab `description` from About, Research and Overview pages, pass 2

Independent review, 2026-12-18. HEAD moved from `f62d583` to `479c719` during the review. Its new commits, `627eb16` and `479c719`, add other descriptions and register their sources. At `479c719`, none of the 42 target records has changed, and none of the 42 new source IDs or URLs is registered.

## Summary

- **Accepted: 39.** Two need required fixes:
  - **harvard-gaab-lab:** a locator override, plus a reuse and title fix. The page is the About Us page, which is the homepage content, not a Research page.
  - **harvard-university-khalil-lab:** a locator override, plus a reuse fix. The value comes from the fourth paragraph.
- **Rejected: 3**, each with an exact replacement:
  - **dana-farber-cancer-institute-andrew-aguirre-lab:** a 5-word copied run.
  - **mass-general-brigham-napadow-lab:** an effect stated as fact.
  - **mass-general-brigham-manguso-lab:** host-free wording, to match Choudhary.
- **No line is blocked.** Every page returned HTTP 200 at the cited URL, with real content and no challenge page.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method and state

1. **Fetch.** I fetched all 42 cited URLs myself, once each, with curl and a generic browser User-Agent, about 2 a second; there was no browser use and no sec.gov.
   - All returned HTTP 200 with no redirect.
   - Eight pages matched a captcha-marker search: Haigis, Armstrong, Gaab, Just City, Mason, Zon, Kozberg and Manguso. Every match was Squarespace site settings (`captchaSettings` for donation forms, or `recaptchaEnterpriseContext`), not a gate.
   - I fetched one extra page, the Gaab site root, to identify what `/home` is.
2. **Reading.** I parsed the pages with `python3 -I` in my own scratch folder. For each line I read the heading and paragraph sequence, skipping navigation, header, footer and scripts.
   - I checked that the locator's heading is on the page and that the paragraph under it supports every clause.
   - I checked the three restored headings against the page's h2 text. Stephenson, Lane and Giannakis all match exactly.
3. **Copying check.** I took every word run of 5 or more shared with the whole page, lowercased, with punctuation removed and hyphens split. The only ones found:
   - Aguirre: "a basic and translational oncology" (not a name, so rejected), and "Hale Center for Pancreatic Cancer Research" (a proper name).
   - Shapiro: "estrogen receptor-positive breast cancer". This is a disease name, so a subject term. Accepted.
   - Gaab: "Harvard Graduate School of Education" (a proper name).
   - Murakami: "B-cell lymphomas and leukemias". This is a disease term, so a subject term. Accepted.
4. **Same site.** Every cited page is on the same host as the record's `website_url`.
5. **Field state at HEAD.** All 42 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
6. **Sources.**
   - None of the 42 new source IDs or URLs is registered at HEAD, ignoring `www.` and a trailing slash.
   - `reused-sources.json` is empty.
   - All 42 entries are `official_organization_page`, checked 2026-12-18.
7. **Shape.** `scripts/check_proposals.py` reports "42 candidate lines pass format checks".
8. **Rules.**
   - No value names a person or carries a year.
   - Promotion is dropped: "novel", "innovative", "state-of-the-art", "cutting-edge", "first-in-class", "most effective".
   - Aims stay aims: Lane's "seeks", Polyak's "with the aim of", Bankova's "long-term aim", Gopal's "with the aim of", Shapiro's "might be exploited".

## Rejections, with exact replacements

| Record | Problem | Exact replacement |
|---|---|---|
| dana-farber-cancer-institute-andrew-aguirre-lab | 5-word copied run "a basic and translational oncology", not a name (the proposer's check missed it) | A basic and translational cancer lab in Dana-Farber's Hale Center for Pancreatic Cancer Research, using genomic, genetic and cell biology methods to seek new therapies. |
| mass-general-brigham-napadow-lab | "how therapies such as integrative medicine aid recovery from pain" asserts that they work. The page only says the lab studies therapeutic approaches to pain recovery. | A lab that uses neuroimaging to study how the nervous system produces pain and treatments for pain recovery, such as integrative medicine. |
| mass-general-brigham-manguso-lab | Host wording; see "Hosts named" below | A lab working to improve cancer immunotherapy by studying how tumors escape immune attack and seeking new targets to strengthen immune responses against tumors. |

All three replacements come from the same cited paragraph, and the existing locators fit them.

Copying check of the replacements:
- Aguirre: the only run over 4 words is the Hale Center's proper name.
- Napadow: longest run 3.
- Manguso: longest run 3.

## Hosts named (the coordinator's questions)

- **Aguirre: fits.**
  - The paragraph places the lab at Dana-Farber Cancer Institute, within the Hale Center for Pancreatic Cancer Research. "Dana-Farber's Hale Center" is therefore supported, and it fits host `dana-farber-cancer-institute`.
  - The line is rejected only for the copied run.
- **Gaab: fits.**
  - The Harvard Graduate School of Education is a Harvard school, so it fits host `harvard-university`.
  - The 5-word run is that school's proper name.
- **Manguso: use the host-free wording, as for Choudhary.**
  - The page does say the lab is based at the Broad Institute of MIT and Harvard and at the MGH Cancer Center.
  - The record has no `host_organization_id`, so the proposed value contradicts nothing.
  - But a split base is a host decision the record has not made, so the description should not settle it. The exact text is in the table above.
  - If a host is set later, the two bases can be weighed then.

## Required fixes for two accepted lines

### Locator overrides (apply with `--locator-override`)

```json
{"harvard-gaab-lab": "About Us page (/home, same content as the homepage), opening paragraph (under the heading \"About Us\")",
 "harvard-university-khalil-lab": "Research page (research.html), fourth paragraph under the bold heading \"Synthetic Reconstitution of Complex Cellular Behavior\" (the paragraph beginning \"Specifically\")"}
```

- **Gaab.**
  - `/home` serves the homepage content: its canonical URL is the site root, and its text matches the root page.
  - The homepage navigation links `/home` as "About Us". The site's own Research page is `/our-research`, which was not used.
  - So "Research page (home)" names the wrong page.
- **Khalil.**
  - The page opens with a bold heading. Its first paragraph is a question about building biological systems.
  - The value's two facts come from the fourth paragraph: the lab builds synthetic biology tools for regulatory circuits in living cells, and uses them on gene regulation in eukaryotes.

### Source entry fixes (`new-sources.json`)

| Source ID | Field | Exact text |
|---|---|---|
| org-page-harvard-gaab-lab-about | `reuse` | Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text. |
| org-page-harvard-gaab-lab-about | `title` | Gaab Lab: About Us page |
| org-page-harvard-university-khalil-lab-about | `reuse` | Name, link and a short paraphrased self-description (Research page, fourth paragraph of the introduction) only; no other page text. |

The other 40 reuse lines name the page actually used (About, Research or Overview) and its opening paragraph. They are right as written. This includes the three rejected lines, whose replacements use the same paragraph.

## Optional locator wording

Each of these three proposed locators says "no heading above it", but a bold label sits above the paragraph. The label is a `p` element, not a heading tag, so the proposed locators are still unambiguous.

- **jacobsen:** Research page (research.html), opening paragraph (under "Introduction")
- **bankova:** Research page, opening paragraph (under "Our Mission")
- **dougan:** Research page, opening paragraph (under "Our Research")

## Other notes

- **Haigis.** The page opens by saying the lab has two areas: cancer biology and in vivo systems biology. The value describes the first, and the locator names that section, so it is accepted as a description of the lab's main documented focus.
- **Chowdhury.** A "Basic Mechanisms of Genome Stability" label sits between the cited h1 and the paragraph. The locator is still unambiguous.
- **Just City and Battelli.** Their pages name people, and Battelli's also has contact details. None of that is in the values or locators.

## Not checked or changed

- **The 104 held lines:** not reviewed.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`, with no page text beyond short quoted labels.
- **Scratch folder:** `<scratch>/reviewer-87e`.
