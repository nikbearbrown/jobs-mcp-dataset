# Review notes: batch 87d, lab `description` from About and Research pages

Independent reviewer, 2026-12-18.

## Result

- **All 26 lines accepted.**
- **One locator override:** the jun-qi-lab locator cuts its heading short. Its `checked_locator` gives the full heading.
- **The 26 new `org-page-<id>-about` entries are fine as written.**

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The base is `61a2170`; HEAD moved to `1661c08` (20 research-institute descriptions).
- **What changed since the base.** `61a2170..1661c08` touches none of the 26 records. None of the 26 new source IDs or URLs has been registered.
- **Field state.** At HEAD all 26 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "26 candidate lines pass format checks".
- **Schema.** All 26 records validate against `dataset/record.schema.json` in memory, with the value and evidence written in.
- **Sources.**
  - Each cited URL matches exactly one entry, in `new-sources.json`.
  - No exact, www or trailing-slash duplicate is registered.
  - `reused-sources.json` is empty.

## Fetches

- **How.** I fetched each cited page once with curl, at 11:04:34–35 UTC:
  - a generic desktop Chrome User-Agent with no contact details;
  - a new, empty scratch folder;
  - no browser, and no sec.gov.
- **Results.** All 26 returned HTTP 200 at their own URL with no redirect. None had a challenge marker: no `sgcaptcha`, "Just a moment", `cf-chl` or "verify you are human".
- **Reading.** I read each page's headings and paragraphs, skipping the navigation, header, footer and scripts. Each locator's heading is on the page, and the opening paragraph under it supports the value.

## The close checks

- **Renderings.**
  - herriges, "lung" for "pulmonary": accepted. It is an exact plain synonym.
  - mills, "in health" for "during homeostasis": accepted. In the paragraph, homeostasis is contrasted with chronic disease, and "in health and in chronic conditions" is the usual plain way to say that. It does not change one technical term into a different one, which was the tufts-immunology problem ("targeted development of novel therapeutics" turned into "targeted therapies").
  - greenzang: accepted. The value's "young people with cancer, from childhood to young adulthood" covers the paragraph's "children, adolescents, and young adults (AYAs)". The paragraph's "in survivorship" becomes "after treatment".
- **Strom: accepted.** On the lab's own About page, the Mission paragraph calls the unit the Cardiovascular Imaging Research Section, so "research group" is a fair neutral word.
  - schermerhorn is similar: the page calls the unit the Schermerhorn Research Group, the lab's own name.
- **Hosts named.** Both fit `host_organization_id`:
  - freedman: "the Orthopaedics Group at BIDMC", host `beth-israel-deaconess-medical-center`.
  - pro-lab: "BU Wheelock College of Education & Human Development", a Boston University college, host `boston-university`. The value's 7-word run is that college's proper name.
- **Gabuzda: accepted.**
  - The record's `website_url`, https://gabuzdalab.dana-farber.org/, redirects once to https://labs.dana-farber.org/gabuzdalab/. I checked this.
  - The cited Research page is on that site, and I fetched it directly.
  - Its heading is "Research in the Gabuzda Lab".
- **Motor-recovery lab: accepted.** The homepage's Research link goes to /projects/. That page's opening paragraph is about the lab as a whole (its methods and subject), not about one project.
- **Locators with names in headings.** Every heading that names a person names the lab itself: Balk, Engelman, Bernstein, Ebert, Pellman, Mills, Gabuzda, Nicolson, Zhao, Ligon, Mouw and Heikamp. None names a person outside the lab's name, so no override is needed for that.
  - Kaur's paragraph names a partner group after a person, but that name is in neither the value nor the locator.
- **Locator override: jun-qi-lab only.** The proposal's locator ends "…Target Gene Regulato". `checked_locator` gives: `Research page, opening paragraph (under the heading "Developing Small Molecules to Target Gene Regulatory Proteins in Cancer")`.

## Rules

- **No people's names and no years.** Neither appears in any value. The pro-lab founding year and person appear on its page but not in the value.
- **No promotion.** Words like "novel", "innovative", "state-of-the-art", "enhanced" and "optimal" are dropped.
- **Aims stay aims.** "aiming to", "with the aim of", "long-term aim" and "works toward" all keep the page's goals as goals.
- **Copied runs.** I measured them in lowercase, with punctuation removed and hyphenated words split. Every run is 4 words or fewer, apart from the Wheelock College name. The 4-word runs are subject terms or plain phrases:
  - "genes, pathways and processes"
  - "lipid and lipoprotein metabolism"
  - "integrase and capsid proteins"
  - "signaling pathways and networks"
  - "chromosomal rearrangements of the"
  - "changes in DNA repair"
  - "inflammatory disease and cancer"
  - "and quality of life"
  - "brain stimulation and behavioral"
  - "for musculoskeletal aging and"
  - "sport, exercise and performance"

## Reuse lines

The 26 new entries each have a reuse line of the form "Name, link and a short paraphrased self-description (<page> opening paragraph) only; no other page text." Each names the page actually used: About, About the Lab, Research, Our Research or Projects. They are right as written.
- The ID suffix is `-about` even where the page is a Research or Projects page. That is cosmetic: the reuse text and title name the real page.
- Every entry has `source_type` `official_organization_page` and `checked_on` 2026-12-18.
