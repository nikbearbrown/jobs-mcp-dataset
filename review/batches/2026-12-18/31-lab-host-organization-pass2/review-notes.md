# Review notes: batch 31 (lab host organization, pass 2)

Reviewer: independent reviewer agent (reviewer-31), 2026-12-18. Repository `the local checkout`, branch `overnight/2026-12-18-dataset-batches`, HEAD was `d2781c1ccdb656a7208b7449664c9c7e2c20ec0b` (every line's `base_commit`) when the review started. It moved to `e0cbaa4899d708b10531bc5eaf46700c24e1f2b6` during the review, through five other batches' commits (0e88b6d, 21d58b1, bbf4dca, aaf73b5, e0cbaa4):

- None of those commits touches the 27 lab records (`git diff d2781c1 HEAD -- <27 record paths>` is empty).
- The four host records changed only by gaining a `recruiting_routes` item (aaf73b5).
- `dataset/sources.json` at HEAD has 443 entries and still has no key or URL that duplicates `new-sources.json`.

The working tree also shows an uncommitted change to `scripts/apply_reviewed_batch.py`. It is not the reviewer's, and the reviewer did not touch it. Read-only review: no record, `dataset/sources.json`, receipt, script, branch or git state was changed. The only files written in the repo are `verdicts.jsonl` and this note.

## Summary

- **27 lines, 27 accepted.**
  - 11 to `massachusetts-general-hospital`, 10 to `brigham-and-womens-hospital`, 5 to `harvard-university`, 1 to `mass-general-brigham`.
  - Every cited page returned HTTP 200 today with no redirect, and is on the lab's own site.
  - Every quoted phrase is on the cited page.
  - Every line rests on a lab location statement or the lab's own address or contact block, not on a PI title, a bio or a logo.
  - On the lab sites, no other host appears as the lab's location. Other institutions appear only as PI-level appointments, logos, funders or events (listed per line in `other_hosts_seen`).
- **Mass General Brigham line (`mass-general-brigham-li-lab`): accepted.** The system record is a fair host here:
  - The lab twice calls itself "based at" and "part of" Mass General Brigham.
  - Its address (New Research Building, 77 Avenue Louis Pasteur) names no hospital.
  - The system record is true and does not misstate, because BWH is part of MGB.
  - BWH is a likely narrower host: bwh.harvard.edu domain, the PI's BWH Infectious Diseases division, and the lab's 2024 BWH Department of Medicine award. Those are domain, PI and award signals, not a location statement, so they do not displace the lab's own words. A later pass could narrow the host to BWH if a lab-level BWH statement turns up.
- **Record and registry checks passed for all 27.**
  - Each host record exists. The target field is null, with value_status `not_researched` equal to `current_status`.
  - No target file has changed since `base_commit`, including at the later HEAD `e0cbaa4`, and none has working-tree changes.
  - All 27 lines validate against `proposals/proposal.schema.json`.
  - `new-sources.json` has 27 entries whose URLs equal the 27 `source.url` values, one to one. No key or URL (normalized for `www` and trailing slash) duplicates `dataset/sources.json`, and no existing source shares a host name with these pages.
- **held.json spot-check: 16 of 102, seed 3131.** 14 holds are justified, 2 of them borderline (Hwang, Rubin). 2 are over-cautious and look provable (Sen to MGH, Bellono to harvard-university). All four are listed under Leads, Hwang and Rubin as weaker leads.

## Method

1. Read `dataset/research-jobs-import.md` lines 12-19:
   - A host ID is an organizational relationship, not a legal-employer claim.
   - A joint entity gets no single host.
2. Read the batch-22 reviewer notes (`review/batches/2026-12-18/org-hosts-routes-review-notes.md`) and its verdict format. Did not open the proposer's scratch code or page copies (`work/`, `labs/`, `labs2/`).
3. Fetched every page fresh with `curl -L` and a generic desktop-browser User-Agent (no contact details), saving the copies under the reviewer's own scratch folder.
   - All parsing ran as `python3 -I` from a separate scripts folder.
   - The text extractor keeps visible text, `<title>` and image alt text. It normalizes curly and straight quotes, dashes, nbsp and whitespace.
4. For each line:
   - Confirmed HTTP status, final URL and redirect count.
   - Confirmed the cited page is on the same site as the record's `website_url`. For Kahne, `https://www.kahnelabharvard.com/` 301-redirects to `https://kahnelab.chemistry.harvard.edu/`, the cited site.
   - Confirmed every quoted phrase is present, and read it in context.
5. Read the lab's other pages from its own navigation to look for competing hosts: home, contact, about, people/team/members, and where useful the PI, join, environment and news pages (64 extra pages, listed below).
   - Scanned each page for about 40 institution patterns and read each hit in context. The patterns covered BWH, MGH, MGB, HMS, Harvard schools, Broad, Dana-Farber, MIT, Boston Children's, BIDMC, Ragon, Wyss, HSCI, HHMI, McLean, Mass Eye and Ear, Spaulding, Martinos, Joslin, Whitehead, VA, Yale and others.
   - Opened the three unlabeled affiliate logos on the Venkatesh home page (MGB Brigham Research Institute, Harvard Medical School, Dana-Farber). Their sha256 values are listed at the end.
6. Checked each record:
   - display_name and PI against the site.
   - The host record exists (`dataset/records/organizations/**/<id>/record.json`).
   - `subtype_details.host_organization_id.value` is null and `value_status[...]` equals `current_status`.
   - `git diff base_commit -- record_path` is empty and `git status` is clean for each path.
7. Checked `new-sources.json` against `dataset/sources.json`: keys, URLs normalized, and host names.

## Convention check

- **Hospital labs** record the hospital even when Harvard Medical School is also named. That covers Kozberg ("at MGH and HMS"), Shin and Van Galen (in the HMS-owned Harvard Institutes of Medicine building), Mentzer and Tokuda. All 27 lines follow the convention.
- **Harvard school and department labs** record `harvard-university`. That covers GSD Just City, HLS A2J, HKS GPL, SCRB Whited and CCB Kahne.
- **Narrower host records already exist** for some lines: `harvard-gsd`, `harvard-hls`, `hks-taubman` (named in the GPL statement), `harvard-scrb`, `mgh-cgm` (Kleinstiver) and `mgh-research-institute` (Galloway CRM). As the batch-22 reviewer noted, moving labs to the narrowest unit is a later refinement and does not block this batch.

## Line notes worth the applier's attention

- **Tesfaigzi.** The cited page is `/team/`, the PI page. Its contact block and the lab footer (TESFAIGZI LAB, 15 Francis Street) together place the lab at BWH. The lab's Contact page, https://tesfaigzi.bwh.harvard.edu/contact-us-2/, carries the same block and would be the cleaner citation.
- **Ang Cui.**
  - The contact block places the lab at BWH, 75 Francis Street.
  - The PI's first-listed email is a broadinstitute.org address, and the PI page lists Harvard School of Dental Medicine committee and thesis roles and a Broad postdoc. These are PI-level.
  - The home-page title 'at Harvard University' comes from the sites.harvard.edu platform.
  - Accepted. A typed affiliations list may later want Broad and HSDM.
- **Solt.** The PI's department is the system-wide 'Mass General Brigham Department of Anesthesiology', and the footer reads 'Solt Lab | Mass General Brigham'. The lab's own address block, however, says 'Laboratory: MGH - Charlestown Navy Yard Campus, Building 149'. MGH is right for the lab's location.
- **Kahle.**
  - Header logos show Broad, HMS and MGH. The PI is a Broad associate member, a Boston Children's investigator, chief in the MGB neurosurgery department, and formerly at Yale.
  - The lab's 'Info' block names MGH (Wang Ambulatory Care Center). The contact page's delivery address is 'Partners Healthcare System | MGH, 149 13th St'.
  - No statement places the lab itself at Broad or Boston Children's. Accepted.
- **Shin.** The quoted phrase is in the raw HTML as `<strong>The Shin Lab</strong>: Rm. 544, …`. A naive text extractor shows a space before the colon, but the phrase is present. The HIM building is HMS-owned with BWH research space, and the header names BWH. Hospital recorded per convention.
- **Petti and Kozberg** cite a positions page and a postdoc posting.
  - Each carries a plain 'the X Lab at <host>' sentence, so they qualify.
  - Petti's home page also says 'In the fall of 2022 we moved to MGH'.
  - If either posting is taken down, the locator page will go stale. The Petti home page is a more durable fallback; Kozberg names MGH elsewhere only through its email domain and a logo.
- **Mentzer.** The footer says (c) 2012, but the news page advertises fellowships for 2027-2028, so the site is maintained.
- **Whited.** The About page names BWH only as a previous funder; the lab itself is at Harvard SCRB, 7 Divinity Avenue.
- **new-sources.json titles.** Every `lab-page-*` entry says '(contact/about page)', which is loose for three of them: Tesfaigzi `/team/` (PI page), Petti `/homepage/positions/` and Kozberg `/post-doc`. This is cosmetic; the URLs are exact.
- **Locators with room numbers.** Locators such as 'Rm 7006', 'Room 4140', 'CPZN 4.240', 'Room 4.315' and 'Rm. 544, 5th floor' quote institutional room numbers. They are not personal contact details, but the reuse line says 'no … contact details'. Trimming room numbers to building names would match it more closely. This is not blocking.
- **sha256 values.** The proposer's `release_or_version` hashes are of extracted text, so they are not comparable to the reviewer's whole-file hashes below. Several sites are dynamic (Wix, Squarespace, GoDaddy, WordPress). Every phrase was present at fetch time.

## held.json spot-check

- **Sample:** `sorted(random.Random(3131).sample(range(102), 16))` over held.json in file order. Indices drawn: 1, 2, 3, 10, 14, 20, 22, 30, 51, 56, 68, 72, 78, 92, 95, 97.
- **Pages read:** each home page, plus the contact, team or people page where the site has one (hashes below).
- **Fetch results:** every page returned HTTP 200 except Shakhnovich, which returned 403 again to curl.
- **Bookkeeping:** held.json has 102 entries, which is batch 22's 128 holds minus these 27 proposals, plus Henske (batch-22 conflict). There are no duplicates and no overlap with the proposals.

| # | record_id | held reason (short) | reviewer read | hold justified? |
|---|---|---|---|---|
| 1 | mass-general-brigham-translational-neuro-oncology-lab | pass 2, no statement ('Pages read: 0') | Home page names no institution. The Lab Members page gives only PI titles (MGH Neurosurgery, HMS). The 'Pages read: 0' count looks wrong, since two pages are readable. | Yes |
| 2 | harvard-university-shakhnovich-research-group | fetch failed (403) | 403 again to curl; not tried in a browser | Yes (on its stated ground) |
| 3 | mass-general-brigham-neural-prosthetic-lab | pass 2, no statement | 'Home Institutions' block lists Dept of Neurosurgery MGH, HMS **and Boston VA Healthcare System**. That is two host institutions. | Yes (joint MGH/VA) |
| 10 | ragon-...-liu-lab | Ragon joint institute | Footer is the Ragon Institute logo and address, 600 Main St | Yes |
| 14 | mass-general-brigham-bennett-alzheimers-lab | pass 2, no statement | Home and People pages name no institution | Yes |
| 20 | mass-general-brigham-sen-lab | pass 2, no statement (4 pages) | Contact page: 'The Sen lab is located at the historic Navy Yard campus of MGH'. Address MGH Center for Cancer Research, CNY Building 149. | **No: provable MGH (lead)** |
| 22 | ragon-...-ghebremichael-lab | Ragon joint institute | Page is on ragon.partners.org, '(c) Ragon Institute of MGH, MIT and Harvard' | Yes |
| 30 | harvard-university-balskus-research-group | pass 2, no statement | Contact block: Professor of Chemistry and Chemical Biology, 12 Oxford Street, Conant 208, with a chemistry.harvard.edu email. 'Harvard University' is not named in the block. | Yes (strict). Near-certain Harvard, but the block does not say so. |
| 51 | mass-general-brigham-wein-lab | pass 2, no statement | Only the site title 'Wein Lab - at Mass General Brigham', likely the WordPress tagline. The members page gives only HMS PI titles. | Yes |
| 56 | mass-general-brigham-hwang-lab | pass 2, no statement | PI bio: 'at MGH and HMS where he leads the Laboratory for Spatial and Systems Oncology'. Contact address is Simches Research Center, 185 Cambridge St, with no institution named. PI is also Broad associate faculty. | Yes (borderline; a human read may accept MGH) |
| 68 | mass-general-brigham-bhattacharyya-lab | pass 2, no statement | PI at MGH ID Division and a Broad associate member. The contact email is broadinstitute.org. No lab location. | Yes |
| 72 | harvard-university-bellono-lab | pass 2, no statement | Header on every page: 'BELLONO LAB, Molecular and Cellular Biology, Harvard University'. This is the same lab-header pattern accepted for Galloway. | **No: provable harvard-university (lead)** |
| 78 | mass-general-brigham-abudayyeh-lab | pass 2, no statement | Two addresses: MGB Gene & Cell Therapy Institute (65 Landsdowne St) and BIDMC Center for Life Science | Yes (joint) |
| 92 | harvard-rubin-lab | pass 2, no statement | HSCRB lab page. Lab contact block: Sherman Fairchild, Ground Floor, 7 Divinity Ave. The department footer maps the Bauer-Sherman Fairchild Complex at 7 Divinity Ave to Harvard University. PI is Professor of SCRB at Harvard and co-director of HSCI. | Yes, but a probable lead (harvard-university) |
| 95 | mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | only a bio and an award | Contact page gives a gmail address only. The home page names HMS and BWH only for mentoring awards. | Yes |
| 97 | harvard-university-liu-research-group | pass 2, no statement | PI is a Harvard CCB professor, a Broad core institute member (Merkin Institute) and an HHMI investigator. Joint Harvard/Broad. | Yes |

**Tally:** 14 justified, 2 of them borderline (Hwang, Rubin). 2 are over-cautious (Sen, Bellono).

The pass-2 classifier still misses:

- 'located at … campus of MGH' phrasing on contact pages (Sen).
- Lab-name headers that put department and university together (Bellono).

A sweep of the other pass-2 holds for those two patterns may yield more.

## Leads (not proposals; each needs its own proposer line and review)

- `mass-general-brigham-sen-lab` → `massachusetts-general-hospital`. https://senlab.mgh.harvard.edu/contact/ says 'The Sen lab is located at the historic Navy Yard campus of MGH'.
- `harvard-university-bellono-lab` → `harvard-university`. The header on https://www.bellonolab.com/ reads 'BELLONO LAB … Molecular and Cellular Biology … Harvard University'.
- `harvard-rubin-lab` → `harvard-university` (weaker). The lab contact block on https://hscrb.harvard.edu/labs/rubin-lab/ gives 7 Divinity Ave, which the same page's footer labels as Harvard University's Bauer-Sherman Fairchild Complex. Decide together with the batch-22 Wagers lead, which is the same page type.
- `mass-general-brigham-hwang-lab` → `massachusetts-general-hospital` (borderline). This depends only on whether a PI-bio 'where he leads the Laboratory' sentence, plus an unlabelled MGH Simches address, is enough.
- Refinement, not a lead: `mass-general-brigham-li-lab` could later move from `mass-general-brigham` to `brigham-and-womens-hospital` if a lab-level BWH location statement is found.

## Rights notes

- All pages are third-party sites with no stated open licence.
- Reviewer copies were kept only in session scratch space for comparison. Only sha256 hashes are recorded here.
- No emails, phone numbers or personal details were copied into the verdicts or this note beyond what a locator needs. Institutional street addresses appear only as locator context.
- The dataset reuses one fact per lab (an organization ID) with a short identifying phrase as locator.
- The `reuse` statement in `new-sources.json` fits, apart from the room-number note above.

## Fetch log (2026-12-18, UTC)

All fetches used `curl -L --max-time 40` with a generic Chrome-on-macOS User-Agent. No logins or forms were used. No site blocked the reviewer except Shakhnovich (403, held record).

### Proposal source pages (`source.url`)

| copy | record / page | URL | HTTP | final URL (redirects) | fetched (UTC) | sha256 of reviewer copy |
|---|---|---|---|---|---|---|
| src01 | mass-general-brigham-venkatesh-lab | https://venkateshlab.org/contact-us | 200 | https://venkateshlab.org/contact-us (0) | 2026-12-18T06:14:12Z | `f6ff34852397b3dcc4157c6f9e7af756c56948b45121080323c4e1e6b165e5b7` |
| src02 | harvard-gsd-just-city | https://www.designforthejustcity.org/ | 200 | https://www.designforthejustcity.org/ (0) | 2026-12-18T06:14:12Z | `c3d9d3b0a420e4cb6a02317935ced44c9d7095dfdc501863c2b1a49ddb3bc118` |
| src03 | mass-general-brigham-nehs-neurometabolism-lab | https://nehslab.mgh.harvard.edu/contact-us/ | 200 | https://nehslab.mgh.harvard.edu/contact-us/ (0) | 2026-12-18T06:14:12Z | `71d06e197d5fc73299301c95fff8edca5142984fd8a7ee587aaa074ebbd544f0` |
| src04 | mass-general-brigham-tesfaigzi-lab | https://tesfaigzi.bwh.harvard.edu/team/ | 200 | https://tesfaigzi.bwh.harvard.edu/team/ (0) | 2026-12-18T06:14:13Z | `b0e2aa9b365609e84daa65fab46acdbd47c932a0a814b122f1b18c8abd5b4206` |
| src05 | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/contact/ | 200 | https://sites.harvard.edu/angcui-lab/contact/ (0) | 2026-12-18T06:14:16Z | `4d6a63ebc7f9694725136a2a0c7ac740713873095cd852e7eb48f6abfd193f19` |
| src06 | mass-general-brigham-rajagopal-lab | https://www.rajagopallab.com/contact | 200 | https://www.rajagopallab.com/contact (0) | 2026-12-18T06:14:16Z | `153f94291a7f66349557eeb11210c66b356d66092540e3c40e53874a2c4746e8` |
| src07 | mass-general-brigham-bar-peled-lab | https://www.barpeledlab.org/contact | 200 | https://www.barpeledlab.org/contact (0) | 2026-12-18T06:14:17Z | `cebad12cf1e6585f6e84aeea337803980dd91017010db1f80fb18ef88e3009e0` |
| src08 | mass-general-brigham-the-galloway-lab | https://labgalloway.wixsite.com/website | 200 | https://labgalloway.wixsite.com/website (0) | 2026-12-18T06:14:17Z | `cb4a91e1696cc39c3f58486a307f5aa24f1ed1e8912b614f4c9f34e181505fa1` |
| src09 | mass-general-brigham-the-petti-lab | https://pettilab.mgh.harvard.edu/homepage/positions/ | 200 | https://pettilab.mgh.harvard.edu/homepage/positions/ (0) | 2026-12-18T06:14:17Z | `a86a1b8f73c5a3df1029e74f17c04a04d4b4a69b725828ebaf8648cb25180155` |
| src10 | mass-general-brigham-solt-laboratory | https://www.soltlab.com/ | 200 | https://www.soltlab.com/ (0) | 2026-12-18T06:14:18Z | `cada54fe09fe6b830db44f7ac64851cdbb4aa6e086f14ab965bda93a9857ad14` |
| src11 | mass-general-brigham-shin-lab | https://www.suryonshin.com/ | 200 | https://www.suryonshin.com/ (0) | 2026-12-18T06:14:18Z | `679a89e5bad9a75fc6d96bb39c8bccd90c468e7aa7bc715fee91c81bb194fadb` |
| src12 | mass-general-brigham-bankova-lab | https://bankovalab.bwh.harvard.edu/ | 200 | https://bankovalab.bwh.harvard.edu/ (0) | 2026-12-18T06:14:19Z | `953df0074a1c7330da297420820ef9a15630ba323213f3040e277efb23d6777c` |
| src13 | mass-general-brigham-mentzer-lab | https://mentzerlab.org/contact.html | 200 | https://mentzerlab.org/contact.html (0) | 2026-12-18T06:14:21Z | `35c25c8bb0ee081b3ce37af72590a23872b2d6f04fefda165ecd39311ff23452` |
| src14 | mass-general-brigham-the-kleinstiver-lab | https://www.kleinstiverlab.org/ | 200 | https://www.kleinstiverlab.org/ (0) | 2026-12-18T06:14:21Z | `7fd2b72f8f994dff9d6a1e033c7cdfc2def151191524f30697d96e97d45f37f8` |
| src15 | mass-general-brigham-mempel-lab | https://mempellab.mgh.harvard.edu/index.php | 200 | https://mempellab.mgh.harvard.edu/index.php (0) | 2026-12-18T06:14:21Z | `51258b3cd2aec913990dcf6268954792621e7a75a8cee898ba0aee200c2e30aa` |
| src16 | harvard-whited-lab | https://www.whitedlab.com/contact.html | 200 | https://www.whitedlab.com/contact.html (0) | 2026-12-18T06:14:21Z | `435e5693f0b0013b594e5dab06868483df1a49d30ed1cf23aafb96321089990f` |
| src17 | mass-general-brigham-langenau-lab | https://www.langenaulab.com/contact-us | 200 | https://www.langenaulab.com/contact-us (0) | 2026-12-18T06:14:21Z | `9292fe419f53f0e9cdce49c22df05620d3c13d9b55e5ef4b4c7aee0543ea545f` |
| src18 | mass-general-brigham-boyce-lab | https://jboycelab.com/ | 200 | https://jboycelab.com/ (0) | 2026-12-18T06:14:22Z | `172948cd6ee23fc20223d9dab4467b89155fbf52570f499ea48c57f797071e3d` |
| src19 | mass-general-brigham-van-galen-lab | https://vangalenlab.org/contact.html | 200 | https://vangalenlab.org/contact.html (0) | 2026-12-18T06:14:22Z | `e61381015e776043f184546faf01a03e7bd8e34965126033938bff2b74b4642b` |
| src20 | harvard-hls-a2j | https://a2jlab.org/ | 200 | https://a2jlab.org/ (0) | 2026-12-18T06:14:22Z | `448c5fddcd563d5af22cfc1f915271661def41e2b4343b6d9360ae0408fa8e76` |
| src21 | harvard-university-kahne-research-group | https://kahnelab.chemistry.harvard.edu/contact | 200 | https://kahnelab.chemistry.harvard.edu/contact (0) | 2026-12-18T06:14:22Z | `e0a968d8d8979028d5d6ac574749812e68588a8b94fd1c08c14357a29a18733e` |
| src22 | harvard-government-performance-lab | https://govlab.hks.harvard.edu/about-us/ | 200 | https://govlab.hks.harvard.edu/about-us/ (0) | 2026-12-18T06:14:22Z | `bacc83c099a8fb1edf9656a6d233ef71f180a19d7abc6d29dafdc36a47e75669` |
| src23 | mass-general-brigham-kozberg-lab | https://www.kozberglab.com/post-doc | 200 | https://www.kozberglab.com/post-doc (0) | 2026-12-18T06:14:23Z | `2c3575caf844eaeff5946f34a04e9faeacb7169eb173152b3a364c408d6c3d04` |
| src24 | mass-general-brigham-kahle-lab | https://www.kahlelab.com/ | 200 | https://www.kahlelab.com/ (0) | 2026-12-18T06:14:23Z | `8916c630025f9b137a0d68043048d5ef01785ec9c09c0623f672ce649aeef312` |
| src25 | mass-general-brigham-tokuda-laboratory | https://tokuda-lab.bwh.harvard.edu/about/ | 200 | https://tokuda-lab.bwh.harvard.edu/about/ (0) | 2026-12-18T06:14:24Z | `4aa0b747c2064b1f86831708e085c0bdcc575b3c7c509c7d6d0b4e5085a1ffd3` |
| src26 | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/ | 200 | https://jonathanlilab.bwh.harvard.edu/ (0) | 2026-12-18T06:14:24Z | `e1aca1f35dabb68a2bb08903603b155c3b0145c6c258514a4e20d4881679f0ef` |
| src27 | mass-general-brigham-rao-lab | https://raolab.bwh.harvard.edu/ | 200 | https://raolab.bwh.harvard.edu/ (0) | 2026-12-18T06:14:27Z | `a25417921bd763d596793cd8a9250a19b02bce586d84f5b946ce247626d908d2` |

### Corroborating pages from the same lab sites

| copy | record / page | URL | HTTP | final URL (redirects) | fetched (UTC) | sha256 of reviewer copy |
|---|---|---|---|---|---|---|
| x01home | mass-general-brigham-venkatesh-lab | https://venkateshlab.org/ | 200 | https://venkateshlab.org/ (0) | 2026-12-18T06:15:16Z | `20984bf55c1460dabced1d836c4184a732f2ba94f78ab42b51796f51658e9f3f` |
| x01lab | mass-general-brigham-venkatesh-lab | https://venkateshlab.org/the-lab | 200 | https://venkateshlab.org/the-lab (0) | 2026-12-18T06:15:17Z | `3f887fa3b9f81eedb45a90a01041f22d6e7abca58f467cfc5c174bfce7f1584b` |
| x02about | harvard-gsd-just-city | https://www.designforthejustcity.org/about | 200 | https://www.designforthejustcity.org/about (0) | 2026-12-18T06:15:18Z | `3d5015ce58b45ae6d54652b01a0bca44c1213a83f1cc65b65f26ea9270779fae` |
| x02contact | harvard-gsd-just-city | https://www.designforthejustcity.org/contact | 200 | https://www.designforthejustcity.org/contact (0) | 2026-12-18T06:15:19Z | `c47978555b1ed1d8d33f3cc61a3d1e81672d571e2470f601d75eb6349df02c72` |
| x03home | mass-general-brigham-nehs-neurometabolism-lab | https://nehslab.mgh.harvard.edu/index/ | 200 | https://nehslab.mgh.harvard.edu/index/ (0) | 2026-12-18T06:15:19Z | `9c18154b9f3161c3e50f24d14e2bf93d360ca1bb6adeaf6307c55f4d273e1f64` |
| x03members | mass-general-brigham-nehs-neurometabolism-lab | https://nehslab.mgh.harvard.edu/members/ | 200 | https://nehslab.mgh.harvard.edu/members/ (0) | 2026-12-18T06:15:21Z | `0fabd773ce250a983c3c762ae59de91b023c909ec4bc56a99b263e8499472a58` |
| x04home | mass-general-brigham-tesfaigzi-lab | https://tesfaigzi.bwh.harvard.edu/ | 200 | https://tesfaigzi.bwh.harvard.edu/ (0) | 2026-12-18T06:15:23Z | `f3212e1e20e0117354c57f9d74f2b32365f15abcc3960fcf0891c3403b099fa3` |
| x04contact | mass-general-brigham-tesfaigzi-lab | https://tesfaigzi.bwh.harvard.edu/contact-us-2/ | 200 | https://tesfaigzi.bwh.harvard.edu/contact-us-2/ (0) | 2026-12-18T06:15:25Z | `910c7b6b9799d1fce5a4545602b60d43982cd143d1dd22b5449d43c64d362321` |
| x05home | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/ | 200 | https://sites.harvard.edu/angcui-lab/ (0) | 2026-12-18T06:15:28Z | `ccf68cbc45ead232dbf2bff87c04ab95718f0f312f1d0886f2ed13e6c52e80f6` |
| x05pi | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/ang-cui-ph-d/ | 200 | https://sites.harvard.edu/angcui-lab/ang-cui-ph-d/ (0) | 2026-12-18T06:15:29Z | `9c847e1a7eb0b10904359bafb1ac96bb231f586c8bd54397fa0fc73a946d6bab` |
| x05team | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/team/ | 200 | https://sites.harvard.edu/angcui-lab/team/ (0) | 2026-12-18T06:15:30Z | `40553537164bc4d232f6c7e897c474fc0e254d9825dc620a74da29acf162202d` |
| x05join | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/join/ | 200 | https://sites.harvard.edu/angcui-lab/join/ (0) | 2026-12-18T06:15:30Z | `c852fc2d08f281d8936ad9b68ea6a24d574d98045672b9e4b94ab410a3d3ad43` |
| x06home | mass-general-brigham-rajagopal-lab | https://www.rajagopallab.com/ | 200 | https://www.rajagopallab.com/ (0) | 2026-12-18T06:15:31Z | `35c8fc4f28a4ebcf89df3d246bcc2cc89220537af7f9216efb5faf2d9250fb57` |
| x06team | mass-general-brigham-rajagopal-lab | https://www.rajagopallab.com/team | 200 | https://www.rajagopallab.com/team (0) | 2026-12-18T06:15:32Z | `43d2d715e7cd357052e9cc16bceefd9e0ebdc88e0fcf3dfbee6f0f70828f4066` |
| x07home | mass-general-brigham-bar-peled-lab | https://www.barpeledlab.org/ | 200 | https://www.barpeledlab.org/ (0) | 2026-12-18T06:15:32Z | `e7715d1530a6d8c1bc3d3607df9fd0db54cf9f519607715840cf7a30835a0e5a` |
| x07people | mass-general-brigham-bar-peled-lab | https://www.barpeledlab.org/new-page-1 | 200 | https://www.barpeledlab.org/new-page-1 (0) | 2026-12-18T06:15:33Z | `8b4ab2dae87ceb5234ec20c4cc17181b38d1f176880a7b6cd97f72b2b6773734` |
| x08contact | mass-general-brigham-the-galloway-lab | https://labgalloway.wixsite.com/website/copy-of-contact | 200 | https://labgalloway.wixsite.com/website/copy-of-contact (0) | 2026-12-18T06:15:34Z | `5011b84ec97f4f775f93c6f2c7817586db27771d12878a0e0d71b404b8bd5d7e` |
| x08members | mass-general-brigham-the-galloway-lab | https://labgalloway.wixsite.com/website/copy-of-current-members-1 | 200 | https://labgalloway.wixsite.com/website/copy-of-current-members-1 (0) | 2026-12-18T06:15:35Z | `2a53fdee7367f4e5fd2e0f6ea9a525b4d8f8a1e73778e48673826fa2dc36d298` |
| x09home | mass-general-brigham-the-petti-lab | https://pettilab.mgh.harvard.edu/ | 200 | https://pettilab.mgh.harvard.edu/ (0) | 2026-12-18T06:15:35Z | `3bc9a7a0d5968fa2092fe8d479bfe46dee348b194193fb96578ce53809dca227` |
| x09people | mass-general-brigham-the-petti-lab | https://pettilab.mgh.harvard.edu/homepage/people/ | 200 | https://pettilab.mgh.harvard.edu/homepage/people/ (0) | 2026-12-18T06:15:39Z | `5ad901fd531015c04a0cb9aed1b0a601a985957b2d1ba5b1fe16da83bb71ec40` |
| x10contact | mass-general-brigham-solt-laboratory | https://www.soltlab.com/contact-us | 200 | https://www.soltlab.com/contact-us (0) | 2026-12-18T06:15:41Z | `fd079ff26e7fae403f242edcde4f4b8c225d1ca6e6232addaaa3f86713a27f3d` |
| x10pi | mass-general-brigham-solt-laboratory | https://www.soltlab.com/ken-solt | 200 | https://www.soltlab.com/ken-solt (0) | 2026-12-18T06:15:41Z | `2bb43c0d784b49b1dedd90c99fd0585ec929be9e65d8b42f6ab866dedbaed783` |
| x11contact | mass-general-brigham-shin-lab | https://www.suryonshin.com/contact-1 | 200 | https://www.suryonshin.com/contact-1 (0) | 2026-12-18T06:15:42Z | `9b645d8eafddb72a0d06b8652ed54e9e90dcbc53057205b2efcae1d0919409c9` |
| x11members | mass-general-brigham-shin-lab | https://www.suryonshin.com/group-members | 200 | https://www.suryonshin.com/group-members (0) | 2026-12-18T06:15:43Z | `2c498facca8bfaebc3230d72e3f9351478d9c4cf997ab2884a9cd73bac5fd6ee` |
| x12contact | mass-general-brigham-bankova-lab | https://bankovalab.bwh.harvard.edu/contact/ | 200 | https://bankovalab.bwh.harvard.edu/contact/ (0) | 2026-12-18T06:15:43Z | `4c782d1d52fe80688d0b220dbe9d7805eb5a6385f7b1268a6176a874e2f9c817` |
| x12team | mass-general-brigham-bankova-lab | https://bankovalab.bwh.harvard.edu/team/ | 200 | https://bankovalab.bwh.harvard.edu/team/ (0) | 2026-12-18T06:15:46Z | `bff2c1faf1fb1dabae7715d11a72511bec7162cc240c7f5b3caa353c912ab6d7` |
| x13home | mass-general-brigham-mentzer-lab | https://mentzerlab.org/index.html | 200 | https://mentzerlab.org/index.html (0) | 2026-12-18T06:15:48Z | `c510e613e479b0929fc80c99c900babcd3179d53f026cd2e97fcbc30b4485f6b` |
| x13people | mass-general-brigham-mentzer-lab | https://mentzerlab.org/people.html | 200 | https://mentzerlab.org/people.html (0) | 2026-12-18T06:15:49Z | `1dee1e7d61c41a80c2939e48aba13a7d4d99e5bd4aa322319edc3fecf8097691` |
| x14contact | mass-general-brigham-the-kleinstiver-lab | https://www.kleinstiverlab.org/contact | 200 | https://www.kleinstiverlab.org/contact (0) | 2026-12-18T06:15:50Z | `ddc12d573c63286f55b3e688121bd766d4be85b87bfdc233a7a9910fa979611d` |
| x14people | mass-general-brigham-the-kleinstiver-lab | https://www.kleinstiverlab.org/people | 200 | https://www.kleinstiverlab.org/people (0) | 2026-12-18T06:15:50Z | `9ab715978920e4323697bdbdf3b561d1c3d81cbe1fe6772da310a08b6d2f5fb8` |
| x15people | mass-general-brigham-mempel-lab | https://mempellab.mgh.harvard.edu/people | 200 | https://mempellab.mgh.harvard.edu/people (0) | 2026-12-18T06:15:51Z | `cc7d32ac972066756a01b983ba5c4c82b3fcc81a89a4599cf13225ca788947ff` |
| x15env | mass-general-brigham-mempel-lab | https://mempellab.mgh.harvard.edu/environment | 200 | https://mempellab.mgh.harvard.edu/environment (0) | 2026-12-18T06:15:52Z | `d83a098a636483e488bc9e6e158cb18db7b955ba5c5f106ffb5b480530562133` |
| x16home | harvard-whited-lab | https://www.whitedlab.com/ | 200 | https://www.whitedlab.com/ (0) | 2026-12-18T06:15:52Z | `9730630ae0f37922eaf453bb2715652ed8d08bb5c097bb16b4748310f4661d6c` |
| x16about | harvard-whited-lab | https://www.whitedlab.com/about.html | 200 | https://www.whitedlab.com/about.html (0) | 2026-12-18T06:15:53Z | `16ae488ba9c546af4b26dbff08fddbc1f7e1f7251cb6bac8a1f18ab34d6c2595` |
| x17home | mass-general-brigham-langenau-lab | https://www.langenaulab.com/ | 200 | https://www.langenaulab.com/ (0) | 2026-12-18T06:15:54Z | `125efb3b959d9937e4f8c7fd1130a66b7029c682d5c71f2a5c2cab2b54f2868f` |
| x17people | mass-general-brigham-langenau-lab | https://www.langenaulab.com/people | 200 | https://www.langenaulab.com/people (0) | 2026-12-18T06:15:55Z | `2f5228077d80933f43c79aa70214216205c9b9a3b3fb13fa1c6873fc6189145c` |
| x18contact | mass-general-brigham-boyce-lab | https://jboycelab.com/contact/ | 200 | https://jboycelab.com/contact/ (0) | 2026-12-18T06:15:55Z | `9b6c08c0128b0585877bcbed2754880eec31dbc103d1d946a960bd418cd34a0a` |
| x18team | mass-general-brigham-boyce-lab | https://jboycelab.com/team/ | 200 | https://jboycelab.com/team/ (0) | 2026-12-18T06:15:56Z | `3f164d66af1e5511aebb0397764b48fa9fa3bb97f4df5ddd1efd55faaf69b351` |
| x19home | mass-general-brigham-van-galen-lab | https://vangalenlab.org/index.html | 200 | https://vangalenlab.org/index.html (0) | 2026-12-18T06:15:56Z | `fdceee630ae8e1088a655414c3129a42673895da6baccaee24aa5331479ecb62` |
| x19people | mass-general-brigham-van-galen-lab | https://vangalenlab.org/people.html | 200 | https://vangalenlab.org/people.html (0) | 2026-12-18T06:15:57Z | `7776f5e433cfb354120de99853402e3acba75b5d47c9bf23c0ec263cb5566817` |
| x20about | harvard-hls-a2j | https://a2jlab.org/about/ | 200 | https://a2jlab.org/about/ (0) | 2026-12-18T06:15:58Z | `67154f31fd36d032cb824d5d489d6855751f4cbc41ed15d909721c8d4f344920` |
| x20connect | harvard-hls-a2j | https://a2jlab.org/about-us/connect-with-us/ | 200 | https://a2jlab.org/about-us/connect-with-us/ (0) | 2026-12-18T06:15:58Z | `2a5da159fb98342e599a86d47b7af2a0bdc9c913b6bbec64e07357292da6df4c` |
| x21recordurl | harvard-university-kahne-research-group | https://www.kahnelabharvard.com/ | 200 | https://kahnelab.chemistry.harvard.edu/ (1) | 2026-12-18T06:15:59Z | `2a71b61930eb2c05c31924931b5fc5dfcd2cdfbc01f55126da690229b5ff4ab1` |
| x21home | harvard-university-kahne-research-group | https://kahnelab.chemistry.harvard.edu/ | 200 | https://kahnelab.chemistry.harvard.edu/ (0) | 2026-12-18T06:16:00Z | `2a71b61930eb2c05c31924931b5fc5dfcd2cdfbc01f55126da690229b5ff4ab1` |
| x22home | harvard-government-performance-lab | https://govlab.hks.harvard.edu/ | 200 | https://govlab.hks.harvard.edu/ (0) | 2026-12-18T06:16:01Z | `a9c0c050a811797189eb1b598bcc4eae0e3f00265fd2ccd8ad321413f214588e` |
| x22contact | harvard-government-performance-lab | https://govlab.hks.harvard.edu/contact-us/ | 200 | https://govlab.hks.harvard.edu/contact-us/ (0) | 2026-12-18T06:16:03Z | `2460c0ae99f9be0af11899aacaba26883369d12f90244da9356bdce946b340ac` |
| x23home | mass-general-brigham-kozberg-lab | https://www.kozberglab.com/ | 200 | https://www.kozberglab.com/ (0) | 2026-12-18T06:16:04Z | `9ee78c0ad9a850d6fa542ce435f50003c6421550da879f4cb4fab829718cae29` |
| x23contact | mass-general-brigham-kozberg-lab | https://www.kozberglab.com/contact | 200 | https://www.kozberglab.com/contact (0) | 2026-12-18T06:16:05Z | `f3744bd7be05f2a37f79e11c662a5f125904bf0fe1a0f8a379bd5235f0f6647d` |
| x23team | mass-general-brigham-kozberg-lab | https://www.kozberglab.com/ourteam | 200 | https://www.kozberglab.com/ourteam (0) | 2026-12-18T06:16:06Z | `a6d4be4fd4a19e23fe582ff30c8d8e4dca7a612565d018f19043d563671de7f8` |
| x24people | mass-general-brigham-kahle-lab | https://www.kahlelab.com/people | 200 | https://www.kahlelab.com/people (0) | 2026-12-18T06:16:07Z | `462be9c4edf0ace5543e25f1740b4d66f0a475a945ce0c41f601116249f917e4` |
| x25home | mass-general-brigham-tokuda-laboratory | https://tokuda-lab.bwh.harvard.edu/ | 200 | https://tokuda-lab.bwh.harvard.edu/ (0) | 2026-12-18T06:16:07Z | `cb170a0990d0d318200edb49224a10df86b0b1367e7349fd90f220a6f09bb507` |
| x25team | mass-general-brigham-tokuda-laboratory | https://tokuda-lab.bwh.harvard.edu/team/ | 200 | https://tokuda-lab.bwh.harvard.edu/team/ (0) | 2026-12-18T06:16:08Z | `81c7d34b34acc9b3718fe4001941c2bd17b5fc11ee4a2406cf436521e8c8d677` |
| x26contact | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/contact-us/ | 200 | https://jonathanlilab.bwh.harvard.edu/contact-us/ (0) | 2026-12-18T06:16:08Z | `687486be84f32095500d2015be82bc0b8d0c93c9d74558061e0db603ed6cf0e1` |
| x26bio | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/bio/ | 200 | https://jonathanlilab.bwh.harvard.edu/bio/ (0) | 2026-12-18T06:16:12Z | `32dab3c1fffbd24df65a3ef9c6b0a627ebcd434eb02cd34ba25f361477a0ddde` |
| x26drli | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/dr-li-2/ | 200 | https://jonathanlilab.bwh.harvard.edu/dr-li-2/ (0) | 2026-12-18T06:16:16Z | `b330983b2bd6e934c45b9f0ffb4f3b6045b8259ef86a29fc30384a277cd5d4fe` |
| x26current | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/current/ | 200 | https://jonathanlilab.bwh.harvard.edu/current/ (0) | 2026-12-18T06:16:20Z | `7588c2ebe4a6c64f7924e47d78a3c3c70f24be2aff26dbb85f1695353b2b169a` |
| x26opps | mass-general-brigham-li-lab | https://jonathanlilab.bwh.harvard.edu/current-opportunities/ | 200 | https://jonathanlilab.bwh.harvard.edu/current-opportunities/ (0) | 2026-12-18T06:16:23Z | `e097fd6dae7e1934a5d7bfda61f05b2d8d0acfa61d6ad62e15a2179396a85cb3` |
| x27contact | mass-general-brigham-rao-lab | https://raolab.bwh.harvard.edu/contact-2/ | 200 | https://raolab.bwh.harvard.edu/contact-2/ (0) | 2026-12-18T06:16:27Z | `694c9db26b0615b1b4f930c2db54bf83dd29a46e390260db005979e07646b14b` |
| x27team | mass-general-brigham-rao-lab | https://raolab.bwh.harvard.edu/team/ | 200 | https://raolab.bwh.harvard.edu/team/ (0) | 2026-12-18T06:16:29Z | `34e8d7ca77732a5ac88997901a94079889076c7a8ccb0a5c7c91f0b2c85898c9` |
| x05research | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/research/ | 200 | https://sites.harvard.edu/angcui-lab/research/ (0) | 2026-12-18T06:17:46Z | `99fb4294be3fdc2d6194f2604a57e8cef5ba05beb67bc9af65d9cb36ebe3d84b` |
| x05media | mass-general-brigham-laboratory-of-ang-cui-phd | https://sites.harvard.edu/angcui-lab/media-2/ | 200 | https://sites.harvard.edu/angcui-lab/media-2/ (0) | 2026-12-18T06:17:47Z | `b6df8eeda0e8d3d8bb0c2d4c8bb77acf95844bbd73fb8ade5f28fbd5d23ea420` |
| x13news | mass-general-brigham-mentzer-lab | https://mentzerlab.org/news.html | 200 | https://mentzerlab.org/news.html (0) | 2026-12-18T06:18:27Z | `4cde8de226c0ae9a8a47aede629f3fffd522f005ce7507c35084b7b9e3b221e6` |
| x24contact | mass-general-brigham-kahle-lab | https://www.kahlelab.com/contact-information | 200 | https://www.kahlelab.com/contact-information (0) | 2026-12-18T06:22:09Z | `8f77fea0a5644a07ed4b1f48527a378ec434184f85d2f8d80d5ac98fcd4c5e3b` |

`x21recordurl` is the record's `website_url` (https://www.kahnelabharvard.com/), fetched to confirm its 301 redirect to the cited site.

### held.json spot-check pages

| copy | record / page | URL | HTTP | final URL (redirects) | fetched (UTC) | sha256 of reviewer copy |
|---|---|---|---|---|---|---|
| h01 | mass-general-brigham-translational-neuro-oncology-lab | https://cahill.mgh.harvard.edu/ | 200 | https://cahill.mgh.harvard.edu/ (0) | 2026-12-18T06:20:07Z | `cffe23d79cdc8cf7608ea4d3feeb7a753f369132704856559e42e24e345c8083` |
| h02 | harvard-university-shakhnovich-research-group | https://shakhnovich.faculty.chemistry.harvard.edu/ | 403 | https://shakhnovich.faculty.chemistry.harvard.edu/ (0) | 2026-12-18T06:20:12Z | `30cc49ac8fec3d87d8a9b53ca48946980c9a680d6e7b99439564b49393965ba5` |
| h03 | mass-general-brigham-neural-prosthetic-lab | https://friedlab.mgh.harvard.edu/ | 200 | https://friedlab.mgh.harvard.edu/ (0) | 2026-12-18T06:20:12Z | `974c61f13dc10f7338ee9d530320850d533ef6b2b97eab8b83e9926ec3dcb39b` |
| h10 | ragon-institute-of-mass-general-brigham-mit-and-harvard-liu-lab | https://liulab.bio/ | 200 | https://liulab.bio/ (0) | 2026-12-18T06:20:15Z | `49daeabf716bd9648d1cd61cfa9cb484b4940774a5f1ae31646ef5f951927198` |
| h14 | mass-general-brigham-bennett-alzheimers-lab | https://www.bennettalzlab.com/ | 200 | https://www.bennettalzlab.com/ (0) | 2026-12-18T06:20:15Z | `fdbeaa84c1109bd7cf2532e45468051fc212f7945a09ec5e50cdc11dd3a6e13e` |
| h20 | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/ | 200 | https://senlab.mgh.harvard.edu/ (0) | 2026-12-18T06:20:16Z | `15ba2efbf570513b6bb92e2a216c6fbe6f110d09f7a2bf441b0bccdac7ee3220` |
| h22 | ragon-institute-of-mass-general-brigham-mit-and-harvard-ghebremichael-lab | https://ragon.partners.org/musiebiostats/ | 200 | https://ragon.partners.org/musiebiostats/ (0) | 2026-12-18T06:20:17Z | `55dddca13d8a6378a9b05bdaeaa292c678142325e6e20f544a5b38c8282b2b8c` |
| h30 | harvard-university-balskus-research-group | https://www.microbialchemist.com/ | 200 | https://www.microbialchemist.com/ (0) | 2026-12-18T06:20:17Z | `0ffed55f261c13f86900f44a66c74d0af42ed94b37a57257ac7aec029a345255` |
| h51 | mass-general-brigham-wein-lab | https://weinlab.mgh.harvard.edu/ | 200 | https://weinlab.mgh.harvard.edu/ (0) | 2026-12-18T06:20:17Z | `9019a937a6ee8faf107965190120f643e1179fa2aae27809bac426f6e0005645` |
| h56 | mass-general-brigham-hwang-lab | https://whwanglab.mgh.harvard.edu/ | 200 | https://whwanglab.mgh.harvard.edu/ (0) | 2026-12-18T06:20:24Z | `abd8f454e36ce0736131b061c72ee04e3c3cdaeb8c88f95bc4ab9f4cf3d7a0c3` |
| h68 | mass-general-brigham-bhattacharyya-lab | https://www.bhattacharyyalab.org/ | 200 | https://www.bhattacharyyalab.org/ (0) | 2026-12-18T06:20:26Z | `36301602cfddba3a4c647d4b50d32499188dfec25863a82827edf840aa1f1a05` |
| h72 | harvard-university-bellono-lab | https://www.bellonolab.com/ | 200 | https://www.bellonolab.com/ (0) | 2026-12-18T06:20:26Z | `66eb2d32f039470fae89d406ce46b9e22b34c825b4fb9291bd8102fe05a744da` |
| h78 | mass-general-brigham-abudayyeh-lab | https://www.abugootlab.org/ | 200 | https://www.abugootlab.org/ (0) | 2026-12-18T06:20:26Z | `96f4231e2b3d894419a53676b3f63bc4da71dd715ac12ad7877d0816d1279373` |
| h92 | harvard-rubin-lab | https://hscrb.harvard.edu/labs/rubin-lab/ | 200 | https://hscrb.harvard.edu/labs/rubin-lab/ (0) | 2026-12-18T06:20:26Z | `4042e2a29d43191243480c5def797d8a99025f0cd6eca6c04e36e559c3d885b2` |
| h95 | mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | https://www.drcrlab.com/ | 200 | https://www.drcrlab.com/ (0) | 2026-12-18T06:20:27Z | `a8da8a8a0478a08bb6aa0cc36e64d4a25e41c077ddd14611c3a0c603ce8fd1fd` |
| h97 | harvard-university-liu-research-group | https://www.liugroup.us/ | 200 | https://www.liugroup.us/ (0) | 2026-12-18T06:20:28Z | `45ef423f485d57db42c3a7e2856c0d995ac938ab107f4d90f36aa590b21f3881` |
| h01members | mass-general-brigham-translational-neuro-oncology-lab | https://cahill.mgh.harvard.edu/about-us-2/ | 200 | https://cahill.mgh.harvard.edu/about-us-2/ (0) | 2026-12-18T06:20:37Z | `c116b3288ff5e8b1a4b4fa481fcd2fd40151416429716508d0ef16cd264ac397` |
| h14people | mass-general-brigham-bennett-alzheimers-lab | https://www.bennettalzlab.com/people | 200 | https://www.bennettalzlab.com/people (0) | 2026-12-18T06:20:40Z | `2232396f2d0e418655c06ffc539f105ae124955346b71404a576bdbce7f57b49` |
| h20contact | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/contact/ | 200 | https://senlab.mgh.harvard.edu/contact/ (0) | 2026-12-18T06:20:41Z | `94f46850ce5a1de359a56557e57c3060ee6588b6aaec9a487f8583e9a14c4ecd` |
| h20team | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/team/ | 200 | https://senlab.mgh.harvard.edu/team/ (0) | 2026-12-18T06:20:42Z | `6a6adb1f131fde4977a4e1aa3e61a7d02fefebdfbf94efd3f57413f298b0026c` |
| h30contact | harvard-university-balskus-research-group | https://www.microbialchemist.com/contact | 200 | https://www.microbialchemist.com/contact (0) | 2026-12-18T06:20:53Z | `e90efdaa7c0a00cc5feac3be0184dbc252851639c88eb755fb837dcd5af68887` |
| h51members | mass-general-brigham-wein-lab | https://weinlab.mgh.harvard.edu/lab-members/ | 200 | https://weinlab.mgh.harvard.edu/lab-members/ (0) | 2026-12-18T06:20:53Z | `6b5cee4ec0d37be6f5040a1fc0a643bf92330cca51fbc28a3079c23b0e169493` |
| h56contact | mass-general-brigham-hwang-lab | https://whwanglab.mgh.harvard.edu/contact-2/ | 200 | https://whwanglab.mgh.harvard.edu/contact-2/ (0) | 2026-12-18T06:20:56Z | `82e978fd88cca0285d805605a4c5e47277e108d1d381c977215ae028bb343d04` |
| h56team | mass-general-brigham-hwang-lab | https://whwanglab.mgh.harvard.edu/team/ | 200 | https://whwanglab.mgh.harvard.edu/team/ (0) | 2026-12-18T06:20:58Z | `3f325f5e7319a8e862fcbe412f7a9621eabc4b4887e7fa494b8676670be697e9` |
| h68contact | mass-general-brigham-bhattacharyya-lab | https://www.bhattacharyyalab.org/contact | 200 | https://www.bhattacharyyalab.org/contact (0) | 2026-12-18T06:21:23Z | `fa597387fe6397ca2b7f296c6b01fcf9bbf87f253322906bba7ad75ba259ea00` |
| h92people | harvard-rubin-lab | https://hscrb.harvard.edu/labs/rubin-lab/people/ | 200 | https://hscrb.harvard.edu/labs/rubin-lab/people/ (0) | 2026-12-18T06:21:24Z | `a5f0d5b4616df749cdd7b4ad7ed2108524d9616a5278a3b8e97523e6ee4e81c8` |
| h95contact | mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | https://www.drcrlab.com/contact | 200 | https://www.drcrlab.com/contact (0) | 2026-12-18T06:21:24Z | `ee00efc467df09891d68dec815817e4cd59e58250e8d06527511b4ba25393604` |
| h95team | mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | https://www.drcrlab.com/our-team | 200 | https://www.drcrlab.com/our-team (0) | 2026-12-18T06:21:25Z | `e3d0c8dec163a818bc20ffbdd38bf920f6095149a82a12685a1991ab5e2c3593` |
| h97members | harvard-university-liu-research-group | https://www.liugroup.us/group-members/ | 200 | https://www.liugroup.us/group-members/ (0) | 2026-12-18T06:21:25Z | `411ba3956c65db37195f87ac85c1dcdd64eccb970df67d2286cb82b75b90ae73` |
| h72people | harvard-university-bellono-lab | https://www.bellonolab.com/people | 200 | https://www.bellonolab.com/people (0) | 2026-12-18T06:21:25Z | `cd5fde1ac774ef3745513aba27df56cf0b3b87669afda75a1fcff40bfd1b5794` |

### Logo images opened (Venkatesh home page, unlabeled affiliate strip)

| file | URL | sha256 |
|---|---|---|
| blob-4170e36.png (MGB Brigham Research Institute) | https://img1.wsimg.com/isteam/ip/6f348e93-f177-4f6c-ada5-f690215141d8/blob-4170e36.png/:/rs=h:100,cg:true | `0d76199b48780c2fa9b6b7b5a59e1d843a67d46c766563b94b766bd64fbfeb87` |
| blob-cd0310b.png (Harvard Medical School) | https://img1.wsimg.com/isteam/ip/6f348e93-f177-4f6c-ada5-f690215141d8/blob-cd0310b.png/:/rs=h:100,cg:true | `e61643f6a5b406e6357c7ce9f2e50c882376da0057daefca404da8239201a662` |
| blob-f4f491b.png (Dana-Farber Cancer Institute) | https://img1.wsimg.com/isteam/ip/6f348e93-f177-4f6c-ada5-f690215141d8/blob-f4f491b.png/:/rs=h:100,cg:true | `e2284cbe73724682c4b26b20c20ae846bb02585af2dfb89ca6a62e4bb9f961a7` |
