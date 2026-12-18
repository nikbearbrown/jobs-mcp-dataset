# Batch 87j: lab `description`, final pass (half B)

**Summary.** 16 proposals and 20 holds, covering the 36 ids in 87j-targets.json. The base is `1105c35` (current HEAD), and all 36 records are `not_researched` there. Each value is one plain sentence starting "A lab". It shares no run of more than 4 words with its page, checked against the full page text. check_proposals.py passes. No git, record or sources.json changes were made.

**Needs action before applying:** three proposals reuse registered sources whose reuse lines don't cover a paraphrased description. Those lines need widening, as was done in 87g. Details are under "Sources".

## Method (87g method)
- **Fetching:** I fetched the 36 homepages with curl at 11:24:31–34 UTC, all HTTP 200. Then I fetched the 31 linked About or Research pages at 11:24:46–47 UTC, all HTTP 200. I used a generic User-Agent, saw no challenge markers, and used no browser.
- **Which paragraph:** the lab's own About or Research page where it has a usable opening, otherwise the homepage's opening paragraph.
  - Where the paragraph used is not the first, the locator says which it is: hata (the second, after a one-line mission statement), barecka (under the "Mission" label after Core Values), vision-laboratory (after a one-line quotation), and miyamoto (after affiliation lines).
  - On the three Media Lab pages the paragraph comes after image credit lines.
  - On henske it comes after news links and the lab head's name line.
- **Six Squarespace homepages** (barrett, bhattacharyya, elia, henske, medoff, miyamoto) were read with a plain regex over their `<p>` elements, because my tag-stack parser skipped their content.
- **Headings with the lab head's name** are not quoted. On nehs, barrett and henske the locator just says that the head's name-and-title heading or line comes first.
- **Rules:**
  - No people's names, years or promotion: "pioneering" (molecular machines) and "internationally recognized" are dropped.
  - Aims stay aims ("aims to", "with the aim of", "whose mission is").
  - Hosts: the only host named is Northeastern for vision-laboratory, which matches its `host_organization_id`. hks-public-interest-tech-lab names no school because its host is null.

## Sources
- **13 new sources:** `org-page-<id>-about` or `org-page-<id>-home`. Each reuse line names the paragraph actually used, for example "(Research page second paragraph)" or "(homepage first full paragraph)".
- **3 reused exact-URL sources,** listed in reused-sources.json:
  - `lab-site-mass-general-brigham-barrett-lab`
  - `lab-site-mass-general-brigham-medoff-lung-immunology-lab`
  - `lab-loc-mass-general-brigham-miyamoto-lab`
- **The three reused reuse lines need widening.** As registered, they cover only host or location and a short quoted phrase, not a paraphrased self-description, so they need the same widening the reviewer gave the two lab-site lines in 87g.
- Each URL is cited once.

## Holds (20)
- **No paragraph in the HTML (6):** bar-peled, chitnis, jan, laboratory-for-bio-micro-devices, lai and mansour have no 110+-character paragraph in their HTML. The text is likely rendered by script.
- **Opening is field background, a figure or one study (8):**
  - field background: woo, feany, morris, kean
  - a figure description: john-hanna
  - one line of study or one project: developmental-risk, drug-use
  - one research headline: language-acquisition
- **Not a description (2):** xu (lab culture and mentoring), gazzaniga (news items).
- **Later pass (4):**
  - mid-paragraph lab sentence: biotranslation
  - quoted mission statement: gerber
  - mission wording: laidlaw
  - promotional opening: butovsky

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/lab-j87/
  - home/ and about/ hold the fetched pages.
  - The *_meta.tsv files hold the fetch metadata.
  - pick.json holds the chosen paragraphs.
  - tools/values_j.py and tools/gen87j.py are the scripts.
- No page text is stored in this batch folder.
