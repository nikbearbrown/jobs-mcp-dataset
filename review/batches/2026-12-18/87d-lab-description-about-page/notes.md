# Notes: batch 87d, lab `description` from each lab's About or Research page

Proposer's fetch log, 2026-12-18. Base commit `61a2170ebc74a301cd1bd8fd4d24fcb17b7d2120`. This batch changed no records, sources, scripts or git state.

## Scope

- **Starting set.** Batch 87's held.json, taking the labs held for having no tag (275) or a generic tag: a short tag, a name-only tag, a welcome line or placeholder, or a generic tag.
- **Removed.**
  - beth-israel-deaconess-medical-center-kim-lab, by your instruction. Kimmelman, Sampson and Choudhary were not in this set.
  - Any lab not `not_researched` at HEAD.
- **Result:** 364 labs. In the time box I fetched the first 90 in held.json order.
- All 26 proposed records still have a null description and status `not_researched` at the base commit.

## Result

- **Proposed:** 26, from labs hosted at Beth Israel Deaconess (10), Dana-Farber (12) and Boston University (4).
  - Each value is one plain sentence starting with "A lab" or "A research group", 14 to 25 words long.
  - It says what the lab studies, and keeps aims as aims ("aiming to", "with the aim of", "long-term aim").
  - It names no people and uses no years or promotion.
  - A host is named only where the page names it, in two cases. Both fit the record's `host_organization_id`:
    - the BIDMC orthopaedics group (freedman)
    - BU's Wheelock College (pro-lab)
- **Held:** 338, each in `held.json` with a reason:

| Reason | Count |
|---|---|
| Not attempted in the time box (not fetched) | 274 |
| Linked page opens with one project, a general topic, a member list, a placeholder, a location note or mission wording | 31 |
| No same-site About, Research or Overview link on the homepage | 10 |
| Linked page has a usable opening but was not reworded in the time box (later-pass candidates) | 9 |
| Linked page has no paragraph text readable without scripts | 8 |
| Linked page is about the lab head (career, publication counts, first-person research) | 6 |

- **The nine later-pass candidates:** andrew-lane, stephenson, andrew-aguirre, eliezer-van-allen, dipanjan-chowdhury, bruce-spiegelman, battelli, erin-parry, geoffrey-shapiro.
- **Sources.**
  - 26 new `org-page-<id>-about` entries, citing the page actually read.
  - Each reuse line names that page: "About page", "About the Lab page", "Research page" or "Our Research page", plus "Projects page" for demrlab.
  - None of these URLs was registered, so `reused-sources.json` is empty.
  - No URL is cited for two records.
- **Shape.** `scripts/check_proposals.py` passes: "26 candidate lines pass format checks".

## Method

- **Fetching.**
  - I fetched the 90 homepages with curl, 12 in parallel. Each request used a generic desktop Chrome User-Agent with `Accept` and `Accept-Language: en-US` headers and no contact details, and followed redirects. No browser was used.
  - All 90 returned HTTP 200, and none was a challenge page.
- **Finding the page.**
  - A standard-library parser listed same-site links inside the lab's own site path.
  - It ranked About, Overview, "Who we are" and Mission links first, then Research links (/research, /our-research, or a link whose text is "Research").
  - 80 homepages had such a link. All 80 linked pages returned HTTP 200 between 11:00:07 and 11:00:23 UTC, and none had a challenge marker (cf-chl, "just a moment", sgcaptcha, "verify you are human").
- **Reading.** I read the opening `<p>` paragraphs, skipping navigation, header, footer and scripts. Each locator names the page and the heading the opening paragraph sits under.
- **Copying check.** This check is strict: text lowercased, punctuation removed, **hyphenated words split** and "&" read as "and".
  - No run is over 4 words, except one: pro-lab's "Wheelock College of Education and Human Development", a proper name.
  - The 4-word runs are subject terms or plain phrases, for example:
    - "genes, pathways and processes"
    - "lipid and lipoprotein metabolism"
    - "signaling pathways and networks"
    - "chromosomal rearrangements of the"
- **No page text in this folder.** No page text is pasted into any file here.

## For the reviewer

1. **Pages under the lab head's name.** Labs on research.bidmc.org sit under the head's name in the URL, for example /winston-hide/about. These pages are the lab's own pages; the values use only lab-level text.
2. **Gabuzda redirect.** https://gabuzdalab.dana-farber.org/ redirects to https://labs.dana-farber.org/gabuzdalab/, and the Research link used is on that site.
3. **Projects page.** For development-experience-and-motor-recovery-lab, the homepage's Research link goes to /projects/. Its opening paragraph describes the lab's methods and subject, not one project.
4. **Strom.** The paragraph calls the unit the Cardiovascular Imaging Research Section, so the value says "a cardiovascular imaging research group".
5. **Names left out.**
   - kaur-lab: the paragraph mentions a partner group named after a person; the name is dropped.
   - Several pages open with "Dr X's lab" wording; no name is carried over.
6. **Renderings to check.**
   - hide: "Effective therapies" is kept as an aim.
   - herriges: "Pulmonary" is written as "lung".
   - mills: "Homeostasis" is written as "health".
   - greenzang: "AYAs" is written as "young people with cancer, from childhood to young adulthood".

## Fetch log (the 90 fetched)

All times are UTC on 2026-12-18.

| Record | Homepage | Time / HTTP | Page used | Time / HTTP / html sha256 | Outcome |
|---|---|---|---|---|---|
| beth-israel-deaconess-medical-center-alkalay-lab | https://research.bidmc.org/ron-alkalay | 11:00:07 / 200 | https://research.bidmc.org/ron-alkalay/about | 11:00:21 / 200 / `5e99382f2a95de92` | held |
| beth-israel-deaconess-medical-center-balk-lab | https://research.bidmc.org/steven-balk | 11:00:07 / 200 | https://research.bidmc.org/steven-balk/about | 11:00:21 / 200 / `da1e4e34163b8a1f` | proposed |
| beth-israel-deaconess-medical-center-banks-lab | https://research.bidmc.org/alexander-banks | 11:00:07 / 200 | https://research.bidmc.org/alexander-banks/about | 11:00:21 / 200 / `cff091f7282826b3` | held |
| beth-israel-deaconess-medical-center-battelli-lab | https://research.bidmc.org/lorella-battelli | 11:00:07 / 200 | https://research.bidmc.org/lorella-battelli/about | 11:00:21 / 200 / `b2eee53fa1a0da7d` | held |
| beth-israel-deaconess-medical-center-bernard-lee-lab | https://research.bidmc.org/bernard-lee | 11:00:07 / 200 | https://research.bidmc.org/bernard-lee/about | 11:00:21 / 200 / `035919508d5f3aa2` | held |
| beth-israel-deaconess-medical-center-collier-lab | https://research.bidmc.org/ai-ris-collier | 11:00:07 / 200 | https://research.bidmc.org/ai-ris-collier/about | 11:00:23 / 200 / `513292304077d8d0` | held |
| beth-israel-deaconess-medical-center-fehnel-lab | https://research.bidmc.org/corey-fehnel | 11:00:07 / 200 | https://research.bidmc.org/corey-fehnel/about | 11:00:21 / 200 / `4d2f3d70a029c42f` | held |
| beth-israel-deaconess-medical-center-freedman-lab | https://research.bidmc.org/benjamin-freedman | 11:00:07 / 200 | https://research.bidmc.org/benjamin-freedman/about | 11:00:21 / 200 / `c9f3b19a2c23dcb0` | proposed |
| beth-israel-deaconess-medical-center-heng-lab | https://research.bidmc.org/janheng | 11:00:07 / 200 | https://research.bidmc.org/janheng/about | 11:00:21 / 200 / `d983a96fe3ca1f58` | held |
| beth-israel-deaconess-medical-center-hide-lab | https://research.bidmc.org/winston-hide | 11:00:07 / 200 | https://research.bidmc.org/winston-hide/about | 11:00:21 / 200 / `6e0cc0067f6dd6dc` | proposed |
| beth-israel-deaconess-medical-center-jiang-lab | https://research.bidmc.org/zhenghui-jiang | 11:00:07 / 200 | https://research.bidmc.org/zhenghui-jiang/research | 11:00:21 / 200 / `a9235aa44911d151` | proposed |
| beth-israel-deaconess-medical-center-kahn-lab | https://research.bidmc.org/barbara-kahn | 11:00:07 / 200 | — | — | held |
| beth-israel-deaconess-medical-center-kaur-lab | https://research.bidmc.org/satvinder-kaur | 11:00:07 / 200 | https://research.bidmc.org/satvinder-kaur/about-lab | 11:00:21 / 200 / `3d9c5a4993d3c931` | proposed |
| beth-israel-deaconess-medical-center-lee-lab | https://research.bidmc.org/albert-lee | 11:00:07 / 200 | https://research.bidmc.org/albert-lee/research | 11:00:21 / 200 / `937a10195778ac7d` | held |
| beth-israel-deaconess-medical-center-liang-lab | https://research.bidmc.org/patric-liang | 11:00:07 / 200 | https://research.bidmc.org/patric-liang/research | 11:00:21 / 200 / `50c417e8016f93c8` | held |
| beth-israel-deaconess-medical-center-mantzoros-lab | https://research.bidmc.org/christos-mantzoros | 11:00:07 / 200 | https://research.bidmc.org/christos-mantzoros/research | 11:00:22 / 200 / `377346e365749c9a` | held |
| beth-israel-deaconess-medical-center-meissner-lab | https://research.bidmc.org/torsten-meissner | 11:00:07 / 200 | https://research.bidmc.org/torsten-meissner/about | 11:00:21 / 200 / `075202c2c0a0ef08` | held |
| beth-israel-deaconess-medical-center-nazarian-lab | https://research.bidmc.org/ara-nazarian | 11:00:07 / 200 | https://research.bidmc.org/ara-nazarian/about | 11:00:21 / 200 / `37199682adbdf0c4` | held |
| beth-israel-deaconess-medical-center-parsons-lab | https://research.bidmc.org/charles-parsons | 11:00:08 / 200 | https://research.bidmc.org/charles-parsons/research | 11:00:21 / 200 / `3716549cac1d6509` | held |
| beth-israel-deaconess-medical-center-rosen-lab | https://research.bidmc.org/evan-rosen | 11:00:08 / 200 | https://research.bidmc.org/evan-rosen/research | 11:00:21 / 200 / `f40a9e4d29e659c4` | held |
| beth-israel-deaconess-medical-center-scammell-lab | https://research.bidmc.org/thomas-scammell | 11:00:08 / 200 | https://research.bidmc.org/thomas-scammell/team | 11:00:22 / 200 / `171522f3767c48a6` | held |
| beth-israel-deaconess-medical-center-schermerhorn-lab | https://research.bidmc.org/marc-schermerhorn | 11:00:08 / 200 | https://research.bidmc.org/marc-schermerhorn/about | 11:00:22 / 200 / `7d91cbf62fc25bcb` | proposed |
| beth-israel-deaconess-medical-center-simon-lab | https://research.bidmc.org/david-simon | 11:00:08 / 200 | https://research.bidmc.org/david-simon/about | 11:00:22 / 200 / `48f44ee95c281736` | held |
| beth-israel-deaconess-medical-center-snyder-lab | https://research.bidmc.org/brian-snyder | 11:00:08 / 200 | https://research.bidmc.org/brian-snyder/news | 11:00:21 / 200 / `f73495bab28ba0a6` | held |
| beth-israel-deaconess-medical-center-stephenson-lab | https://research.bidmc.org/kathryn-stephenson | 11:00:08 / 200 | https://research.bidmc.org/kathryn-stephenson/research | 11:00:22 / 200 / `5fc757dc98979045` | held |
| beth-israel-deaconess-medical-center-strom-lab | https://research.bidmc.org/jordan-strom | 11:00:08 / 200 | https://research.bidmc.org/jordan-strom/about | 11:00:21 / 200 / `b6fc31303c6e8ee0` | proposed |
| beth-israel-deaconess-medical-center-tenen-lab | https://research.bidmc.org/daniel-tenen | 11:00:08 / 200 | https://research.bidmc.org/daniel-tenen/team | 11:00:22 / 200 / `8a2022f5b1fb66e6` | held |
| beth-israel-deaconess-medical-center-yeh-mind-body-lab | https://research.bidmc.org/gloria-yeh | 11:00:08 / 200 | https://research.bidmc.org/gloria-yeh/research | 11:00:22 / 200 / `87fd09772f2728b0` | proposed |
| boston-university-airway-protection-research-lab | https://sites.bu.edu/borderslab | 11:00:08 / 200 | https://sites.bu.edu/borderslab/our-research/ | 11:00:22 / 200 / `5a36d7b1c2de9bcb` | proposed |
| boston-university-alysandratos-lab | https://sites.bu.edu/alysandratoslab/ | 11:00:08 / 200 | — | — | held |
| boston-university-bilingual-learning-lab | https://sites.bu.edu/crespolab/ | 11:00:08 / 200 | https://sites.bu.edu/crespolab/our-research/ | 11:00:22 / 200 / `1b2d31b7db86b8ba` | held |
| boston-university-development-experience-and-motor-recovery-lab | https://sites.bu.edu/demrlab/ | 11:00:08 / 200 | https://sites.bu.edu/demrlab/projects/ | 11:00:22 / 200 / `86c6423402324ce3` | proposed |
| boston-university-diet-quality-and-healthy-aging-lab | https://sites.bu.edu/mckeown/ | 11:00:08 / 200 | https://sites.bu.edu/mckeown/student-opportunities/ | 11:00:22 / 200 / `fc1c9c86a61a4c0c` | held |
| boston-university-eating-patterns-metabolism-lab | https://sites.bu.edu/eatingresearch/ | 11:00:08 / 200 | https://sites.bu.edu/eatingresearch/research/ | 11:00:22 / 200 / `14bcb215b64e4ecc` | held |
| boston-university-fetterman-lab | https://www.bumc.bu.edu/busm-wci/labs/fetterman-lab/ | 11:00:08 / 200 | — | — | held |
| boston-university-gouon-evans-lab | https://sites.bu.edu/gouonevanslab | 11:00:08 / 200 | — | — | held |
| boston-university-herriges-lab | https://sites.bu.edu/herrigeslab/ | 11:00:08 / 200 | https://sites.bu.edu/herrigeslab/research/ | 11:00:22 / 200 / `1d08dfb5411fd86a` | proposed |
| boston-university-language-acquisition-visual-attention-lab | https://sites.bu.edu/lavalab/ | 11:00:08 / 200 | https://sites.bu.edu/lavalab/research/ | 11:00:22 / 200 / `eaef9d6db623f130` | held |
| boston-university-lex-lab | https://sites.bu.edu/lexlab/ | 11:00:08 / 200 | — | — | held |
| boston-university-performance-recovery-optimization-pro-lab | https://www.bu-prolab.org/ | 11:00:09 / 200 | https://www.bu-prolab.org/about | 11:00:22 / 200 / `b57b850dcb9b8359` | proposed |
| boston-university-rehabilitation-linc-lab | https://sites.bu.edu/linclab/ | 11:00:09 / 200 | https://sites.bu.edu/linclab/research/ | 11:00:22 / 200 / `f5b386fda7dc5659` | held |
| boston-university-rubenstein-lab | https://sites.bu.edu/rubenstein/ | 11:00:09 / 200 | — | — | held |
| boston-university-sustainable-built-environment-lab-sbl | https://sites.bu.edu/fabian/ | 11:00:09 / 200 | https://sites.bu.edu/fabian/research/ | 11:00:22 / 200 / `7d52355823e90eec` | held |
| boston-university-vanuytsel-lab | https://sites.bu.edu/vanuytsellab/ | 11:00:09 / 200 | https://sites.bu.edu/vanuytsellab/research/ | 11:00:22 / 200 / `39f6c8631b5efd4e` | held |
| boston-university-wilson-lab | https://sites.bu.edu/wilsonlab | 11:00:09 / 200 | https://sites.bu.edu/wilsonlab/research/ | 11:00:22 / 200 / `40041c87a89e5705` | held |
| bu-neidl | https://www.bu.edu/neidl/ | 11:00:09 / 200 | https://www.bu.edu/neidl/about-neidl/ | 11:00:22 / 200 / `b210bde8481d6a94` | held |
| dana-farber-cancer-institute-alan-engelman-lab | https://labs.dana-farber.org/engelmanlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/engelmanlab/research | 11:00:22 / 200 / `70cd9d330846192f` | proposed |
| dana-farber-cancer-institute-andrew-aguirre-lab | https://labs.dana-farber.org/aguirrelab/ | 11:00:09 / 200 | https://labs.dana-farber.org/aguirrelab/research | 11:00:22 / 200 / `802f5a06ff16f829` | held |
| dana-farber-cancer-institute-andrew-hantel-lab | https://labs.dana-farber.org/hantellab/ | 11:00:09 / 200 | https://labs.dana-farber.org/hantellab/research | 11:00:22 / 200 / `8da41b45ca029fa2` | held |
| dana-farber-cancer-institute-andrew-lane-lab | https://labs.dana-farber.org/lanelab/ | 11:00:09 / 200 | https://labs.dana-farber.org/lanelab/research | 11:00:22 / 200 / `8df64313029bc763` | held |
| dana-farber-cancer-institute-benjamin-ebert-lab | https://labs.dana-farber.org/ebertlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/ebertlab/research | 11:00:23 / 200 / `bb827ee3d70848dc` | proposed |
| dana-farber-cancer-institute-bradley-bernstein-lab | https://labs.dana-farber.org/bernsteinlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/bernsteinlab/research | 11:00:23 / 200 / `9ca6a5fef43a51cb` | proposed |
| dana-farber-cancer-institute-bruce-spiegelman-lab | https://labs.dana-farber.org/spiegelmanlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/spiegelmanlab/research | 11:00:23 / 200 / `131d043cb7e9224e` | held |
| dana-farber-cancer-institute-charlotta-lindvall-lab | https://lindvalllab.dana-farber.org/ | 11:00:09 / 200 | https://lindvalllab.dana-farber.org/research.html | 11:00:23 / 200 / `00cdb765a9d257cb` | held |
| dana-farber-cancer-institute-christina-dieli-conwright-lab | https://labs.dana-farber.org/dieliconwrightlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/dieliconwrightlab/mission | 11:00:23 / 200 / `d50df22c913a78f0` | held |
| dana-farber-cancer-institute-dana-h-gabuzda-lab | https://gabuzdalab.dana-farber.org/ | 11:00:09 / 200 | https://labs.dana-farber.org/gabuzdalab/research | 11:00:23 / 200 / `b9252f200b13cbec` | proposed |
| dana-farber-cancer-institute-david-barbie-lab | https://labs.dana-farber.org/barbielab/ | 11:00:09 / 200 | https://labs.dana-farber.org/barbielab/research | 11:00:23 / 200 / `aa36b541e769c628` | held |
| dana-farber-cancer-institute-david-liu-lab | https://liulab.dana-farber.org/ | 11:00:09 / 200 | https://liulab.dana-farber.org/research.html | 11:00:23 / 200 / `012d4a4c047bef68` | held |
| dana-farber-cancer-institute-david-pellman-lab | https://labs.dana-farber.org/pellmanlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/pellmanlab/research | 11:00:23 / 200 / `2f7606163613018e` | proposed |
| dana-farber-cancer-institute-desiree-azizoddin-lab | https://labs.dana-farber.org/azizoddinlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/azizoddinlab/research | 11:00:23 / 200 / `dd9ad6f44c8e1724` | held |
| dana-farber-cancer-institute-dipanjan-chowdhury-lab | https://labs.dana-farber.org/chowdhurylab/ | 11:00:09 / 200 | https://labs.dana-farber.org/chowdhurylab/research | 11:00:23 / 200 / `1f272ad002f1250e` | held |
| dana-farber-cancer-institute-edward-chouchani-lab | https://labs.dana-farber.org/chouchanilab/ | 11:00:09 / 200 | https://labs.dana-farber.org/chouchanilab/research | 11:00:23 / 200 / `d02c4a13feadb94b` | held |
| dana-farber-cancer-institute-eliezer-van-allen-lab | https://labs.dana-farber.org/vanallenlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/vanallenlab/research | 11:00:23 / 200 / `39cec4237bcae6cd` | held |
| dana-farber-cancer-institute-emily-heikamp-lab | https://labs.dana-farber.org/heikamplab/ | 11:00:09 / 200 | https://labs.dana-farber.org/heikamplab/research | 11:00:23 / 200 / `5bf262ee6ca4494a` | proposed |
| dana-farber-cancer-institute-eric-fischer-lab | https://labs.dana-farber.org/fischerlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/fischerlab/research | 11:00:23 / 200 / `d37d588c5f1ecbc0` | held |
| dana-farber-cancer-institute-eric-smith-lab | https://labs.dana-farber.org/ericsmithlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/ericsmithlab/research | 11:00:23 / 200 / `556eb8ef2ded62df` | held |
| dana-farber-cancer-institute-erin-parry-lab | https://labs.dana-farber.org/parrylab/ | 11:00:09 / 200 | https://labs.dana-farber.org/parrylab/research | 11:00:23 / 200 / `ae275413a4a2eda7` | held |
| dana-farber-cancer-institute-evanna-mills-lab | https://labs.dana-farber.org/millslab/ | 11:00:09 / 200 | https://labs.dana-farber.org/millslab/research | 11:00:23 / 200 / `9b8d502228fe0472` | proposed |
| dana-farber-cancer-institute-fay-nicolson-lab | https://labs.dana-farber.org/nicolsonlab | 11:00:09 / 200 | https://labs.dana-farber.org/nicolsonlab/research | 11:00:23 / 200 / `bd8a296ca91b6fac` | proposed |
| dana-farber-cancer-institute-gabriel-griffin-lab | https://griffin-lab.dana-farber.org/ | 11:00:09 / 200 | https://griffin-lab.dana-farber.org/research.html | 11:00:23 / 200 / `a21482009919cade` | held |
| dana-farber-cancer-institute-geoffrey-shapiro-lab | https://labs.dana-farber.org/shapirolab/ | 11:00:09 / 200 | https://labs.dana-farber.org/shapirolab/research | 11:00:23 / 200 / `12f8d5aecdc054b8` | held |
| dana-farber-cancer-institute-giada-bianchi-lab | https://labs.dana-farber.org/bianchilab/ | 11:00:09 / 200 | https://labs.dana-farber.org/bianchilab/research | 11:00:23 / 200 / `2fbb58bf51012483` | held |
| dana-farber-cancer-institute-haribabu-arthanari-lab | https://labs.dana-farber.org/artlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/artlab/research | 11:00:23 / 200 / `487974d4269bb047` | held |
| dana-farber-cancer-institute-himisha-beltran-lab | https://labs.dana-farber.org/beltranlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/beltranlab/research | 11:00:23 / 200 / `d9990afdb85b845b` | held |
| dana-farber-cancer-institute-irene-ghobrial-lab | https://labs.dana-farber.org/ghobriallab/ | 11:00:09 / 200 | — | — | held |
| dana-farber-cancer-institute-jaime-l-schneider-lab | https://labs.dana-farber.org/schneiderlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/schneiderlab/research | 11:00:23 / 200 / `94bf605a7dbb6dfc` | proposed |
| dana-farber-cancer-institute-james-decaprio-lab | https://labs.dana-farber.org/decapriolab/ | 11:00:09 / 200 | https://labs.dana-farber.org/decapriolab/research | 11:00:23 / 200 / `126b188494598472` | held |
| dana-farber-cancer-institute-jean-zhao-lab | https://labs.dana-farber.org/zhaolab/ | 11:00:09 / 200 | https://labs.dana-farber.org/zhaolab/research | 11:00:23 / 200 / `c88aa9bb7eff85e1` | proposed |
| dana-farber-cancer-institute-jennifer-brown-lab | https://labs.dana-farber.org/brownlab/ | 11:00:09 / 200 | — | — | held |
| dana-farber-cancer-institute-jennifer-ligibel-lab | https://labs.dana-farber.org/ligibellab/ | 11:00:09 / 200 | https://labs.dana-farber.org/ligibellab/current-projects | 11:00:23 / 200 / `9330c5055639497e` | held |
| dana-farber-cancer-institute-jose-cancelas-lab | https://labs.dana-farber.org/cancelaslab/ | 11:00:09 / 200 | https://labs.dana-farber.org/cancelaslab/research | 11:00:23 / 200 / `e3ddd6c6d7cbd2ce` | held |
| dana-farber-cancer-institute-joseph-mancias-lab | https://labs.dana-farber.org/manciaslab/ | 11:00:09 / 200 | https://labs.dana-farber.org/manciaslab/research | 11:00:23 / 200 / `395def8a98847f57` | held |
| dana-farber-cancer-institute-judith-agudo-lab | https://labs.dana-farber.org/agudolab/ | 11:00:09 / 200 | https://labs.dana-farber.org/agudolab/people | 11:00:23 / 200 / `5ad6daeea29d0b95` | held |
| dana-farber-cancer-institute-jun-qi-lab | https://labs.dana-farber.org/qilab/ | 11:00:09 / 200 | https://labs.dana-farber.org/qilab/research | 11:00:23 / 200 / `258b3ea48852cd60` | proposed |
| dana-farber-cancer-institute-kai-wucherpfennig-lab | https://labs.dana-farber.org/t-cells-treating-cancer/ | 11:00:09 / 200 | https://labs.dana-farber.org/t-cells-treating-cancer/research | 11:00:23 / 200 / `aa606fd266b756b8` | held |
| dana-farber-cancer-institute-katherine-janeway-lab | https://labs.dana-farber.org/janewaylab/ | 11:00:09 / 200 | — | — | held |
| dana-farber-cancer-institute-kathleen-burns-lab | https://labs.dana-farber.org/burnslab | 11:00:09 / 200 | — | — | held |
| dana-farber-cancer-institute-katie-greenzang-lab | https://labs.dana-farber.org/greenzanglab/ | 11:00:09 / 200 | https://labs.dana-farber.org/greenzanglab/research | 11:00:23 / 200 / `be687f96f112735d` | proposed |
| dana-farber-cancer-institute-keith-ligon-lab | https://labs.dana-farber.org/ligonlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/ligonlab/research | 11:00:23 / 200 / `caae17fae5c3d7d6` | proposed |
| dana-farber-cancer-institute-kent-mouw-lab | https://labs.dana-farber.org/mouwlab/ | 11:00:09 / 200 | https://labs.dana-farber.org/mouwlab/research | 11:00:23 / 200 / `e667eb0b83501e93` | proposed |
