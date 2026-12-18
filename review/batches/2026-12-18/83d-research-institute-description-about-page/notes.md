# Notes: batch 83d, research institute `description` from each institute's About page

Proposer's fetch log, 2026-12-18. Base commit `8eb5392a1b0bd5a727eb4c62eb518d877fb53140`. This batch changed no records, sources, scripts or git state.

## Scope

- **Starting set.** The batch 83 holds with no description tag (35) or only a generic one (14).
- **Removed.** Whitehead, which batch 83c already proposed.
- **Not included.** The blocked sites (Kempner, Broad, NBER, HMS primary care, CMSA, JCHS) were never in these two groups.
- **Result:** 48 records. All 48 still have `description.value` null and `value_status.description` `not_researched` at the base commit.

## Result

- **Proposed:** 28. Each value is one plain sentence starting with "A" or "An", 13 to 25 words long.
  - It names the kind of unit, its subject, and a host where the page names one. Every host fits the record's `host_organization_id`, or that field is unset.
  - Promotional wording is dropped ("premier", "leading", "top-tier", "disruptive", "pioneers", "breakthrough", "nexus").
- **Held:** 20, each with a reason in `held.json`:
  - **No usable About link on the homepage (7):** chphr, ifm, qmsi, icdo, olin, csb (its About link is the homepage itself) and umass-boston-ai-institute (its only About link is about the donor it is named after).
  - **About page not about the institute, or without a self-description (8):** cellag, isn, cehs, epsilon, chew, scsb, cci, and fletcher (the school, not its centers).
  - **Mission wording or vague (4):** icbh, boston-global-forum, salata, lcau.
  - **mit-cisr: status question.** Its About page says the center ceased operations in October 2026, so a present-tense description would be wrong. The coordinator should decide the record's status first.
- **Sources.**
  - 28 new `org-page-<id>-about` entries, each citing the About page actually read (the final URL after redirects).
  - No registered source had any of these URLs, so `reused-sources.json` is empty.
  - No URL is cited for two records.
- **Shape.** `scripts/check_proposals.py` passes: "28 candidate lines pass format checks".

## Method

1. **Homepages.** I fetched all 48 homepages with curl, 10 in parallel, at 10:55:27 to 10:55:28 UTC.
   - Each request used a generic desktop Chrome User-Agent with `Accept` and `Accept-Language: en-US` headers, `--compressed`, and followed redirects.
   - No header carried contact details, and the browser was not used.
   - All returned HTTP 200.
2. **About links.** A standard-library parser listed same-site links whose path ends in about, about-us, who-we-are, mission or overview, or whose link text is "About", "About us", "Who we are" or "Mission". I chose the institute's own About page; where several were offered, I took the main /about page over a sub-page.
3. **About pages.** I fetched the 40 chosen pages at 10:55:51 to 10:55:52 UTC. All returned HTTP 200 at the chosen URL.
   - I read the opening `<p>` paragraphs, skipping navigation, header and footer.
   - Each locator names the page and the paragraph or heading used.
4. **Copying check.** I measured the longest word run each value shares with the opening paragraphs. Text was lowercased, with punctuation removed, hyphens split (stricter than the reviewer's count) and "&" read as "and".
   - Runs over 4 words occur only in proper names or subject terms:
     - "Harvard Graduate School of Education"
     - "Africa, Asia, Europe, Latin America and the Middle East"
     - "Mass General Brigham, MIT and Harvard"
     - "biomedical engineers and clinician-scientists"
   - mgh-wellman's longest run is 4 words ("in optics and photonics").
   - Every other run is 4 words or fewer.
5. **No page text in this folder.** No page text is pasted into any file here.

## For the reviewer

1. **Two paragraphs used.** Several values draw on the opening two paragraphs, as their locators say:
   - digital-thriving: what the center is, then its mission.
   - edgerton: the intro, then the founding-and-activities paragraph; the namesake's biography is dropped.
   - cis: the purpose, then the regional programs.
   - orc: the definition of OR, then "graduate program".
   - wyss: the About line, then the mission.
   - lincoln: "Who We Are", then the mission.
2. **Mission-style paragraphs proposed.**
   - hks-ash: the opening is a mission statement, but it names a concrete subject: democracy and self-government. The page names no host, so the value names none.
   - harvard-hms-bioethics: the value uses the mission sentence, which says what the center works on.
   - Reject either if you judge it a slogan.
3. **Pages other than /about.**
   - mit-cs3: the homepage's "About Us" link goes to `/centers-purpose`.
   - mit-cctr: the page used is `/who-we-are`.
   - mgh-wellman: the page used is `/about_us`, because its `/about` link is labelled "Home".
4. **Renderings to check.**
   - mass-taxpayers-foundation: "Massachusetts" stands for the page's "the state" and "the Commonwealth", and is in the organization's name.
   - mit-dcm: "Stand-alone" stands for "free-standing", and "answering to" for "reports directly to".
   - ragon: "Harness immunity" stands for "harness the immune system".
5. **mit-cisr.** The record and any description need a decision on the center's closure.

## Fetch log

All times are UTC on 2026-12-18.

| Record | Homepage fetched | Homepage time / HTTP | About page used | About time / HTTP / html sha256 | Outcome |
|---|---|---|---|---|---|
| boston-municipal-research-bureau | https://bmrb.org | 10:55:27 / 200 | https://www.bmrb.org/about-us/ | 10:55:52 / 200 / `dd65433ba7fd3f43` | proposed |
| northeastern-icbh | https://cbh.northeastern.edu/ | 10:55:27 / 200 | https://cbh.northeastern.edu/about-draft/ | 10:55:51 / 200 / `eede9ea7654dc279` | held |
| mit-cbmm | https://cbmm.mit.edu/ | 10:55:27 / 200 | https://cbmm.mit.edu/about.html | 10:55:51 / 200 / `40d5763bb59e6fc5` | proposed |
| northeastern-qmsi | https://quantum.northeastern.edu/ | 10:55:27 / 200 | — | — | held |
| tufts-cellag | https://cellularagriculture.tufts.edu/ | 10:55:27 / 200 | https://cellularagriculture.tufts.edu/about | 10:55:51 / 200 / `8ff44d6e63899a3c` | held |
| mit-edgerton | https://edgerton.mit.edu/ | 10:55:27 / 200 | https://edgerton.mit.edu/about | 10:55:51 / 200 / `a191482023a127f9` | proposed |
| mit-cre | https://cre.mit.edu/ | 10:55:27 / 200 | https://cre.mit.edu/about/ | 10:55:51 / 200 / `04a15ecb608b1e63` | proposed |
| northeastern-chphr | https://chphr.northeastern.edu/ | 10:55:27 / 200 | — | — | held |
| mit-isn | https://isn.mit.edu/ | 10:55:27 / 200 | https://isn.mit.edu/about | 10:55:51 / 200 / `f7993d36f2fb701b` | held |
| mit-dcm | https://comp-med.mit.edu/ | 10:55:27 / 200 | https://comp-med.mit.edu/about-division-comparative-medicine | 10:55:51 / 200 / `b06bd4342f17c0ff` | proposed |
| mit-cehs | https://cehs.mit.edu/ | 10:55:27 / 200 | https://cehs.mit.edu/about/ | 10:55:51 / 200 / `87749e8164ac032d` | held |
| harvard-gse-digital-thriving | https://digitalthriving.gse.harvard.edu/ | 10:55:27 / 200 | https://digitalthriving.gse.harvard.edu/about/ | 10:55:51 / 200 / `43edccb14efd6046` | proposed |
| hks-ash | https://ash.harvard.edu/ | 10:55:27 / 200 | https://ash.harvard.edu/about/ | 10:55:51 / 200 / `957225c6388b36ce` | proposed |
| mass-taxpayers-foundation | https://www.masstaxpayers.org/ | 10:55:27 / 200 | https://www.masstaxpayers.org/about-mtf | 10:55:51 / 200 / `04c3027fab2b5efe` | proposed |
| northeastern-kostas | https://kostas.northeastern.edu/ | 10:55:27 / 200 | https://kostas.northeastern.edu/about/ | 10:55:51 / 200 / `0303e8fa00bb035a` | proposed |
| northeastern-chew | https://chew.sites.northeastern.edu/ | 10:55:27 / 200 | https://chew.sites.northeastern.edu/home/about-us/ | 10:55:51 / 200 / `c7fe0e355485ff5a` | held |
| tufts-fletcher | https://fletcher.tufts.edu | 10:55:27 / 200 | — | — | held |
| lincoln-institute | https://www.lincolninst.edu/ | 10:55:27 / 200 | https://www.lincolninst.edu/about-lincoln-institute/ | 10:55:51 / 200 / `6001715788ac4067` | proposed |
| mit-ccse | https://cse.mit.edu/ | 10:55:27 / 200 | https://cse.mit.edu/about-ccse/ | 10:55:51 / 200 / `3f522eb9b35dc1b1` | proposed |
| mit-cctr | https://cctr.mit.edu/ | 10:55:27 / 200 | https://cctr.mit.edu/who-we-are | 10:55:51 / 200 / `0f3f6cef8963bf08` | proposed |
| mit-cis | https://cis.mit.edu | 10:55:27 / 200 | https://cis.mit.edu/about | 10:55:51 / 200 / `db09699018cd4edd` | proposed |
| northeastern-ifm | https://mechanobiology.northeastern.edu/ | 10:55:27 / 200 | — | — | held |
| harvard-hls-clp | https://clp.law.harvard.edu/ | 10:55:27 / 200 | https://clp.law.harvard.edu/about/ | 10:55:51 / 200 / `8fcf701b93ca7ff3` | proposed |
| mit-cci | https://cci.mit.edu/ | 10:55:27 / 200 | https://cci.mit.edu/about/ | 10:55:51 / 200 / `f22e56e10095e5c0` | held |
| mit-ssrc | https://ssrc.mit.edu/ | 10:55:27 / 200 | https://ssrc.mit.edu/about/ | 10:55:51 / 200 / `ae1413f620354f67` | proposed |
| mgh-wellman | https://wellman.massgeneral.org/ | 10:55:27 / 200 | https://wellman.massgeneral.org/about_us | 10:55:51 / 200 / `d1d88ef252c9ddd2` | proposed |
| mit-orc | https://orc.mit.edu/ | 10:55:27 / 200 | https://orc.mit.edu/about/ | 10:55:51 / 200 / `a7f9c5ab62048332` | proposed |
| mit-lcau | https://lcau.mit.edu/ | 10:55:27 / 200 | https://lcau.mit.edu/about | 10:55:51 / 200 / `32b300b125dbf25f` | held |
| tufts-cspa | https://cspa.tufts.edu/ | 10:55:27 / 200 | https://cspa.tufts.edu/about | 10:55:51 / 200 / `01e75e8c0d5df311` | proposed |
| tufts-epsilon | https://epsilon.tufts.edu/ | 10:55:27 / 200 | https://epsilon.tufts.edu/about | 10:55:51 / 200 / `b1ecb80c9783a051` | held |
| mit-cs3 | https://cs3.mit.edu/ | 10:55:27 / 200 | https://cs3.mit.edu/centers-purpose | 10:55:51 / 200 / `efcdef02e0570d8e` | proposed |
| forsyth | https://forsyth.org/ | 10:55:27 / 200 | https://forsyth.org/about/ | 10:55:51 / 200 / `c3892f3e40580157` | proposed |
| mit-ceepr | https://ceepr.mit.edu/ | 10:55:28 / 200 | https://ceepr.mit.edu/about/ | 10:55:51 / 200 / `bfd5f007508a063b` | proposed |
| harvard-hms-bioethics | https://bioethics.hms.harvard.edu/ | 10:55:28 / 200 | https://bioethics.hms.harvard.edu/about-us | 10:55:51 / 200 / `f91395d2dab091b1` | proposed |
| northeastern-cyber | https://cyber.northeastern.edu | 10:55:28 / 200 | https://cyber.northeastern.edu/about/ | 10:55:51 / 200 / `653ad3908d277886` | proposed |
| harvard-salata | https://salatainstitute.harvard.edu/ | 10:55:28 / 200 | https://salatainstitute.harvard.edu/about/ | 10:55:51 / 200 / `6eb502760a8d297d` | held |
| mgh-csb | https://csb.mgh.harvard.edu/ | 10:55:28 / 200 | — | — | held |
| mit-scsb | https://scsb.mit.edu/ | 10:55:28 / 200 | https://scsb.mit.edu/contact/about-us/ | 10:55:51 / 200 / `3287289080c5ae66` | held |
| wyss | https://wyss.harvard.edu/ | 10:55:28 / 200 | https://wyss.harvard.edu/about/ | 10:55:51 / 200 / `6607ee01dec85017` | proposed |
| tufts-hnrca | https://hnrca.tufts.edu/ | 10:55:28 / 200 | https://hnrca.tufts.edu/about | 10:55:51 / 200 / `d390b14c06f55dc8` | proposed |
| harvard-hls-olin | https://laweconcenter.law.harvard.edu/ | 10:55:28 / 200 | — | — | held |
| umass-boston-ai-institute | https://ai.umb.edu | 10:55:28 / 200 | — | — | held |
| ragon | https://ragoninstitute.org/ | 10:55:28 / 200 | https://ragoninstitute.org/about/ | 10:55:51 / 200 / `d8cc57d9172f354c` | proposed |
| mit-imes | https://imes.mit.edu/ | 10:55:28 / 200 | https://imes.mit.edu/about-imes | 10:55:51 / 200 / `85740db9238ad5e2` | proposed |
| mit-cisr | https://cisr.mit.edu/ | 10:55:28 / 200 | https://mitsloan.mit.edu/centers-initiatives/mit-center-information-systems-research/about-center-information-systems-research | 10:55:51 / 200 / `18a5b96146a64f68` | held |
| tufts-icdo | https://icdorgs.org | 10:55:28 / 200 | — | — | held |
| harvard-hls-iglp | https://iglp.law.harvard.edu/ | 10:55:28 / 200 | https://iglp.law.harvard.edu/about-us/ | 10:55:51 / 200 / `6ce015a5314b90f7` | proposed |
| boston-global-forum | https://bostonglobalforum.org/ | 10:55:28 / 200 | https://bostonglobalforum.org/about/ | 10:55:52 / 200 / `501deed6614fef66` | held |
