# Review notes: batch 21 (company recruiting routes) and batch 22 (lab host organization)

Reviewer: independent reviewer agent (reviewer-2122), 2026-12-18. Repository branch `overnight/2026-12-18-dataset-batches`, HEAD `7427480a44f723471dccfdcd2ea9bf05d3298b94`. Read-only review: no record, `dataset/sources.json`, receipt, script, branch or git state was changed. The only files written are the two `verdicts.jsonl` files and this note.

## Summary

- **Batch 22 (48 lines, `subtype_details.host_organization_id` on labs): 47 accepted, 1 conflict.** The conflict is `mass-general-brigham-henske-lab`. Its home-page title says Brigham and Women's Hospital, but its own contact page gives the lab's address as MGH's Krantz Family Center for Cancer Research at the Navy Yard.
- **Batch 21 (1 line, Boost Robotics `recruiting_routes`): accepted.** Applier note: the new source's URL is the same as the existing `startup-site-boost-robotics` URL. This is the registry's usual pairing, but it means `apply_reviewed_batch.py` needs `--source-id startup-route-boost-robotics-1`.
- **held.json spot-check (16 of 128, seed 2122):** 10 holds are justified. 1 is justified but its reason text is wrong. 5 are over-cautious and look provable from the page; they are listed under Leads.

## Method

1. Read README.md, CONTRIBUTING.md, review/PASSES.md, dataset/research-jobs-import.md (host ID = organizational relationship, not legal employer; no single host for joint entities), proposals/proposal.schema.json, the `recruiting_routes` and `host_organization_id` parts of dataset/record.schema.json, and scripts/apply_reviewed_batch.py (to see how verdicts, locators and new sources are consumed).
2. Did not open the proposer's scratch work or cached pages. Every page was fetched again with `curl -L` and a generic desktop-browser User-Agent (no contact details), and saved under the reviewer's own scratch folder. All Python that read the downloaded pages ran with `python3 -I`, from a separate scripts folder.
3. Batch 22, for each line:
   - Fetched `source.url` and confirmed it equals the record's `website_url.value`. Recorded HTTP status, final URL and redirects.
   - Extracted the `<title>` and visible text, including image alt text, and confirmed the quoted locator phrase appears after normalizing curly vs straight quotes, dashes and whitespace.
   - Scanned the text for about 35 candidate host institutions (BWH, MGH, MGB, HMS, Broad, Dana-Farber, MIT, Boston Children's, BIDMC, McLean, Spaulding, Mass Eye and Ear, Ragon, Wyss, Joslin, Martinos, Whitehead, HSCI, HHMI and others) and read each hit in context.
   - Where the home page's only host evidence was the site title or an unattributed address, also fetched the lab's own contact, team or people page. That second read found the Henske conflict.
   - Checked lab identity (display name and PI against the page), the research-jobs source institution in the record's display_name evidence, that the host record exists, that the target field is null with value_status equal to `current_status`, and that `base_commit` equals HEAD.
   - Validated all proposal lines against proposals/proposal.schema.json.
4. Batch 22 `new-sources.json`: one entry per lab, keyed `lab-site-<record_id>` (keys truncated at 69 characters for 4 long IDs, which is harmless). Each entry's `url` equals the proposal's `source.url`. No key or URL duplicates `dataset/sources.json`, including after normalizing `www` and the trailing slash. Titles match `<display_name> official website`; `checked_on` 2026-12-18; `source_type` official_organization_page. The 2 entries for www hosts that redirect to the apex, and the Thompson Lab entry that redirects to a deeper path on the same site, keep the record's `website_url`, which is correct for the URL lookup.
5. Batch 21:
   - Fetched the employer homepage and the Gem board.
   - Confirmed the homepage `Careers` anchor points to the board, and that the board's title and og metadata name the company.
   - Validated the proposed item against the working `recruiting_routes` item schema, with evidence and review_status added as the applier does.
   - Compared it with the existing `verified_board` routes (Rippling, Polymer, Gusto, Lever, Paylocity, JobScore), checked for duplicate routes and URLs, and checked target-file drift since `base_commit` 1def6ef. The record and schema are unchanged; `sources.json` only gained entries.
   - No vacancy titles, counts or posting text were read for the record or recorded.

## Convention check (hospital labs and HMS)

I agree with the existing convention:

- Hospital-based labs record the hospital as host. That matches the existing MGH, Dana-Farber and BIDMC lab records, and the existing `mgh-*` research institutes hosted by MGH.
- Harvard Medical School named alongside a hospital is the faculty's academic appointment, not a competing host.
- Harvard school or department labs record `harvard-university`. That matches the 8 existing Harvard labs, including `harvard-gse-creative-computing`, and all Harvard academic units.

Two refinements for later, neither blocking:

1. Narrower host records already exist for some labs. `mgh-cgm` (Center for Genomic Medicine) fits the Eichler Lab. `harvard-gse` fits the Child-Centered AI, Blair and Gaab labs, and `harvard-scrb` fits the Segel Lab.
2. PI-level Broad or DFCI memberships, seen on the Villani and Jonas lab sites, belong in the future typed affiliations list, not in `host_organization_id`.

## Batch 22: notable line-level findings

- **Conflict, `mass-general-brigham-henske-lab`.**
  - The proposed BWH host rests only on the home-page `<title>`. On the bwh.harvard.edu WordPress platform, the home title is `<site name> – <tagline>`, and the tagline appears to be the platform's 'Brigham and Women's Hospital' default.
  - The lab's own Contact page (https://henskelab.bwh.harvard.edu/contact-us/, HTTP 200) lists the lab under the Center for LAM Research and Clinical Care and the Krantz Family Center for Cancer Research, Massachusetts General Hospital, Navy Yard, 149 13th St.
  - Patient appointments go through BWH.
  - Hold until the lab's current location or affiliation is resolved. A typed multi-affiliation may fit.
- **Title-only BWH lines were all corroborated from a second page of the same lab site:**
  - Kovacheva: address 75 Francis St.
  - Barrett: contact page, BWH Department of Medicine, Hale Building.
  - Jia: contact page, BWH Thorn building.
  - Stern: Hale Building; people page.
  - HERO: team in BWH OB/GYN.
  - Jonas: team page, PI in BWH Radiology.
  - Yang: clinic at BWH; people page.
  - Rezende: hero text names BWH.
  - This matters because Henske shows the bwh.harvard.edu title tagline can stay after a lab moves.
- **Yang Lab (accepted, noted).** The bench lab is at 65 Landsdowne St, Cambridge, and the site does not say whose building it is. The Abudayyeh-Gootenberg lab site (held.json spot-check) labels that address as MGB's Gene & Cell Therapy Institute. That fits a BWH lab in a system building and is not contrary evidence. A web search did not tie the address to BWH specifically.
- **Villani Lab (accepted, noted).** A Broad Institute logo sits in the footer next to MGH and HMS. The contact page places the lab at MGH Charlestown Navy Yard Building 149. The proposer's ambiguity field was null and did not mention the Broad logo.
- **Jonas Lab (accepted, noted).** The team page lists the PI's Dana-Farber (Joint Center for Cancer Precision Medicine) and Broad associate-member appointments. The site subtitle places the lab itself at BWH.
- **NICC (accepted).** An unlabeled logo strip shows MGH, BWH, MIT, Spaulding, Harvard and CNTR. The text explicitly calls it the Mass General Hospital lab, with an MGH address.
- **mol.bio pages (Sadreyev, Orefice, Lee; accepted).** These are the MGH Department of Molecular Biology's faculty profiles, which the records use as website_url, not standalone lab sites. The located phrase is the PI and lab contact block, not a site-wide footer. Each page describes 'our lab' and links 'Lab members'.
- **Image Guided Neurosurgery Laboratory (accepted).** The home page calls itself 'Golby Lab' and never uses the record's display name. The PI, URL and research match, and search results show the display name on golbylab.bwh.harvard.edu posts. This is an identity note for the record, not for this field.
- **Locator quality, Child-Centered AI Lab.** The proposer's fragment `Harvard Graduate School of Education, advances research` leaves out the operative words `housed at`. `apply_reviewed_batch.py` writes the proposer's locator into record evidence and uses `checked_locator` only in the receipt, so the applier may want to substitute the checked phrase.
- **Long locators.** Three proposer locators run 16-21 words: PNL (16), CNL-SD (21) and ESNL (20). They are factual affiliation statements, but trimming them to the operative clause would match the 'short phrase' reuse basis better.
- **sha256 values differ** from the proposer's `release_or_version` prefixes for 30 of 48 pages. The pages are dynamic (WordPress nonces, Wix and Squarespace builds), and every locator phrase was still present.

## Batch 21: Boost Robotics

- Homepage https://www.boostrobotics.ai/ returned HTTP 200 with no redirect. Its single recruiting link is the anchor text 'Careers', `href="https://jobs.gem.com/boost-robotics"`.
- https://jobs.gem.com/boost-robotics returned HTTP 200 with no redirect. It is on Gem's hosted job-board domain; `<title>`, `og:title` and `application-name` are 'Boost Robotics Careers'; `og:url` is the same URL. The board body is JS-rendered and was not read.
- Field check:
  - `route_type` verified_board, `ats_provider` 'Gem', `link_ownership` employer, `board_key` null, `verification_status` verified, `verified_on` 2026-12-18, `geography_scope` [] and scope text all match the working schema and the existing company `verified_board` routes. Those routes use `link_ownership` employer for employer boards on an ATS domain, and leave `board_key` null for slug-style boards.
  - The record had `recruiting_routes` [] with value_status not_researched. No record in the dataset uses a jobs.gem.com URL.
- Source: `startup-route-boost-robotics-1` is a new key. Its URL equals `startup-site-boost-robotics` (checked_on 2026-12-15), which follows the registry's established `startup-route-*` / `startup-site-*` pattern (73 of the 81 existing `startup-route-*` entries share their URL with a `startup-site-*` entry). Use `--source-id startup-route-boost-robotics-1` when applying.

## Fetch log (2026-12-18, UTC)

### Batch 22 lab pages (proposal `source.url`)

| record_id | HTTP | final URL (redirects) | fetched (UTC) | sha256 of reviewer copy |
|---|---|---|---|---|
| mass-general-brigham-laboratory-for-bio-micro-devices | 200 | https://jonaslab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:16Z | `f9566e3d71b086a9a628e7d7881687a40cad2c7ca8ac2be392a8813a66d0e250` |
| mass-general-brigham-laidlaw-lab | 200 | https://laidlawlab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:18Z | `5231253e31454f833d853f563dccac3bc13e5802a083b2997937a04613dc35e5` |
| mass-general-brigham-drug-use-lab | 200 | https://druguselab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:20Z | `a2f6cf0b39cd9462895a955aa96dbc1fd0b035c5cd8cf7fc65f9c1400a391a7c` |
| mass-general-brigham-vesela-kovacheva-lab | 200 | https://kovachevalab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:22Z | `e34e5ca5c0e801433444e9887307668e0abf41b0bf35497340f10c10f021ad6d` |
| mass-general-brigham-image-guided-neurosurgery-laboratory | 200 | https://golbylab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:24Z | `c81b2d0436ec90700cb27c7dc3a0c39157d1d4cdeaf829f20c4fefdacbc5cee8` |
| mass-general-brigham-the-hollenhorst-laboratory | 200 | https://hollenhorst.bwh.harvard.edu/ (0) | 2026-12-18T05:56:26Z | `051c17bb3ce33a34b5c6c9d0f62eae05237846fd44f19ee95422b22e0100329c` |
| mass-general-brigham-rezende-lab | 200 | https://rezendelab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:26Z | `e15af96d88b84fa31cbb6d51d8ab720c25e3f693ea5647a8edfd0f555d5f7648` |
| mass-general-brigham-henske-lab | 200 | https://henskelab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:29Z | `9c26b8116fa7b1403271c745537917ec55aef8810200011d133e656a0fdf474c` |
| mass-general-brigham-hyun-sik-yang-lab | 200 | https://yanglab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:32Z | `bbe150867c901c53ccedef2336fdec4be8456e648163420c7eda4bea66b3673f` |
| mass-general-brigham-the-dwyer-lab | 200 | https://dwyerlab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:33Z | `e9ed324545ebe31f7e9a54e4dfb8c33b287992a9dd4636951add801c0aa9f0f7` |
| mass-general-brigham-hero-lab | 200 | https://herolab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:36Z | `6e08df4e38f3122ce413de425157a5139f5ba0d404529c77cccd16a1b4d290cf` |
| mass-general-brigham-dettmer-lab | 200 | https://dettmerlab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:37Z | `27f16f7d9eb4d3899b79b43db897ea38762305a3ee6063a8bd4b2e9a74d97fdd` |
| mass-general-brigham-gopal-lab | 200 | https://gopal.bwh.harvard.edu/ (0) | 2026-12-18T05:56:42Z | `6bfe47fe770af9e4328d4a01c0ec2dd78d5b0e9a34e46808941f264c5578cdad` |
| mass-general-brigham-laboratory-for-surgical-and-metabolic-research | 200 | https://surgery.bwh.harvard.edu/ (0) | 2026-12-18T05:56:44Z | `9070064721cb24409a5b277b32c1c4e6fa3baaafacead682d3ab3db1f0a4cd9e` |
| mass-general-brigham-jia-lab | 200 | https://jialab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:47Z | `67382d22caa91608ce6aa397eb4bec792ffee13529d880d4c092c3250da50945` |
| mass-general-brigham-barrett-lab | 200 | https://barrettlab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:52Z | `24d13638ac6de0bbb97cfc99e4ea5fcc9682604836492e30ce7bbf597f13f5a0` |
| mass-general-brigham-stern-lab | 200 | https://sternlab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:54Z | `c200bf2260eed5273e3f6bc451fac960140d622b4f61dbda226891e0cc6f2b0c` |
| mass-general-brigham-genital-tract-biology-research-lab | 200 | https://fichorovalab.bwh.harvard.edu/ (0) | 2026-12-18T05:56:56Z | `95df70b76b5149ae22564792ffb52b68ee43bc282b1e31d462eb0d0967a2023e` |
| mass-general-brigham-psychiatry-neuroimaging-laboratory | 200 | https://pnl.bwh.harvard.edu/ (0) | 2026-12-18T05:56:57Z | `8a00e8a06fb936f91cea77176a4e8022cd87b8ded2ab7e11842396b2f8e4d858` |
| mass-general-brigham-borges-lab | 200 | https://borgeslab.mgh.harvard.edu/ (0) | 2026-12-18T05:56:59Z | `d36abdb78ebda4126655851dea10a3fc18c227c7df050efb7e1e00c9a0b5afb9` |
| mass-general-brigham-laboratory-for-neuroimaging-of-coma-and-consciousness | 200 | https://www.comarecoverylab.org/ (0) | 2026-12-18T05:56:59Z | `a661e71e9adf791257f41868dc61a25c3678f524bff5aa833d2369af231a6660` |
| mass-general-brigham-oh-lab | 200 | https://www.ohlabs.org/ (0) | 2026-12-18T05:56:59Z | `5d1346ccc6051e1f037e3d43d4c11096bb83694a370f31530277a41970380d6f` |
| mass-general-brigham-haobo-li-lab | 200 | https://lilab.mgh.harvard.edu/ (0) | 2026-12-18T05:57:02Z | `c52a3bc1cd9023a7b832b9a01c78c3b281124e196f98226d985e38cc60afffe7` |
| mass-general-brigham-villani-lab | 200 | https://villani.mgh.harvard.edu/ (0) | 2026-12-18T05:57:02Z | `63507fad203d125e5772ed693a3b1dbb52e57ba2a2e86e8558a8588cf744f6fd` |
| mass-general-brigham-mansour-lab | 200 | https://mansourlab.com/ (0) | 2026-12-18T05:57:02Z | `7285c7dc495a014119fdb937e788dfc9937f9be81538cea9724aa39dc5cabc2a` |
| mass-general-brigham-edlow-lab | 200 | https://edlowlab.org/ (0) | 2026-12-18T05:57:02Z | `55b7510aa5e34564b970eb5edfb84b3c97caeec79de715f5a6ee4f0365cbbf00` |
| mass-general-brigham-the-clinical-neuroscience-laboratory-of-sex-differences-in-the-brain | 200 | https://www.cnl-sd.mgh.harvard.edu/ (0) | 2026-12-18T05:57:03Z | `06e79742bae20b48858abfa13c2d00dbc82a123e9a77840cbee7cff815b041b9` |
| mass-general-brigham-sadreyev-lab | 200 | https://mol.bio/faculty/271 (0) | 2026-12-18T05:57:03Z | `b9b5b170e21fa39e0b9679c5d291e041fc4006accd2d7d25dc8c433bfac4af89` |
| mass-general-brigham-orefice-lab | 200 | https://mol.bio/faculty/2680 (0) | 2026-12-18T05:57:03Z | `28707f8a5a6deb2c03bb6a5c1a2d2d56dcbb0e9b056c248e71b2d61cc44878cf` |
| mass-general-brigham-lee-lab | 200 | https://mol.bio/faculty/176 (0) | 2026-12-18T05:57:03Z | `8e7e6bb92808d87d6479a313aa18b4dfe0d71b6f85bf74dfb11a366e19786733` |
| mass-general-brigham-serrano-pozo-lab | 200 | https://www.serranopozolab.org/ (0) | 2026-12-18T05:57:03Z | `29407b2dbe9594b3c20c4649403c7c9abdbc4a93c454ba5eab401bef8c178d30` |
| mass-general-brigham-mandinova-lab | 200 | https://mandinovalab.com/ (0) | 2026-12-18T05:57:04Z | `9b63d58712d3b0e431fc10615f0ae2a647e99ca3b014d1690d559dfac0e7917c` |
| mass-general-brigham-allan-lab | 200 | https://madsen-allan-lab.mgh.harvard.edu/ (0) | 2026-12-18T05:57:06Z | `c0c9b1d585b63011084f5516c9b7c787cfbb5c884b65a596a2bad288f93752c4` |
| mass-general-brigham-anthony-lab | 200 | https://rmanthonylab.mgh.harvard.edu/ (0) | 2026-12-18T05:57:08Z | `bf7268f77d595ac90d43a57cc30caec686451e2ef0b6ae65238eae6c74a31223` |
| mass-general-brigham-li-tdr-lab-guoping-li-phd | 200 | https://tdrlab.mgh.harvard.edu/research/ (0) | 2026-12-18T05:57:09Z | `b810681520482f85d94adafa14dda5108210d8f5a96ced74291ee17fea9c37e1` |
| mass-general-brigham-eichler-lab | 200 | https://www.eichlerlab.org/ (0) | 2026-12-18T05:57:09Z | `15b801dbca40ddaf82d3ffc34d0043b35589403b2d6a46901895bf9575ed3850` |
| mass-general-brigham-the-laboratory-for-emotion-and-social-neuroscience | 200 | https://holtlab.wixsite.com/esnlab (0) | 2026-12-18T05:57:09Z | `3d13ca6570a7d99eb6b27c68e25e6d504588e8c08997cbad8c74f96eeace391c` |
| mass-general-brigham-gazzaniga-lab | 200 | https://www.gazzanigalab.org/ (0) | 2026-12-18T05:57:09Z | `96ae7f719defd3a771edf35b656f8d496f43764703c3bcbcc02a4322234789e5` |
| harvard-child-centered-ai-lab | 200 | https://childcenteredai.org/ (0) | 2026-12-18T05:57:09Z | `7f0e8ddf1d5b8ce11b1304ecc7ce568a3755221984b36898ac7e9f98c2ff96a0` |
| harvard-university-woo-research-group | 200 | https://www.woolab.org/ (0) | 2026-12-18T05:57:10Z | `fc33308f4c61a1911c9c04ab1d181150597f080f1a026ea44af5921632ea3ca6` |
| harvard-blair-economics-lab-be-lab | 200 | https://www.pqblair.net/ (0) | 2026-12-18T05:57:10Z | `e1ba281e353d086cb0a5495b663fcccd037a68ec2f9f4588f9331254207c3c51` |
| harvard-the-people-lab | 200 | https://peoplelab.hks.harvard.edu/ (1) | 2026-12-18T05:57:10Z | `68e4eac5d22df35b68dfc83e5e90908b36e2cb6bb95ed996d2ad8a0ace90e981` |
| harvard-gaab-lab | 200 | https://www.gaablab.com/ (0) | 2026-12-18T05:57:11Z | `4a037999bc746a72ef38d906b88ce7f319a28f30834c7c3f2c4cba9178373723` |
| harvard-university-thompson-lab | 200 | https://harvardforest.fas.harvard.edu/about/people/thompson-lab/ (1) | 2026-12-18T05:57:11Z | `16594dbffd2f86cbf8d896324c662e774551cae8ef644810bece8d0dc39a6d06` |
| harvard-segel-lab | 200 | https://segel.group/ (1) | 2026-12-18T05:57:11Z | `e79a3cb3e0f3d2e038a4070bf54df1db407fa0cf1402b53e09a304be0651954d` |
| harvard-university-park-research-group | 200 | https://hongkunparklab.com/ (0) | 2026-12-18T05:57:11Z | `946e3ace0eac732330a122e28cb56051b4249eeefe5ceaf212ecc158609d274d` |
| harvard-university-lee-research-group | 200 | https://joonholeegroup.com/ (0) | 2026-12-18T05:57:11Z | `8d5f8d0c5d2ea8b15f3066afe390bcdee7a4413fe12fd8ed9cf474f340262206` |
| harvard-mckinley-lab | 200 | https://www.mckinleylab.org/ (0) | 2026-12-18T05:57:11Z | `6a18b130ff0e9aa76650b6ede0eded823c39913d1866d257758b3b642b99b405` |

### Corroborating pages from the same lab sites

| copy | URL | HTTP | final URL | fetched (UTC) | sha256 |
|---|---|---|---|---|---|
| villani-contact | https://villani.mgh.harvard.edu/contact/ | 200 | https://villani.mgh.harvard.edu/contact/ | 2026-12-18T05:59:58Z | `9bc6c94730ca0827d44b51cf7347541b319d416aee347656ae6d1ab7350c9602` |
| mansour-contact | https://mansourlab.com/contact/ | 200 | https://mansourlab.com/contact/ | 2026-12-18T05:59:59Z | `acc1a151ec20446359fd235f34a5223b4487ab8d5fdafb8671fa0d7131d36c10` |
| cnlsd-contact | https://www.cnl-sd.mgh.harvard.edu/contact | 200 | https://www.cnl-sd.mgh.harvard.edu/contact | 2026-12-18T05:59:59Z | `f3204feabb8ba908f8120def192d18e488201d097b55ea7930c98795dacfb55c` |
| haoboli-contact | https://lilab.mgh.harvard.edu/contact-us/ | 200 | https://lilab.mgh.harvard.edu/contact-us/ | 2026-12-18T06:00:00Z | `a63ca7fc84f00e6bf11f3ff104405a41db124a98afccd2b24f7ef9606b8fb023` |
| jonas-contact | https://jonaslab.bwh.harvard.edu/contact/ | 200 | https://jonaslab.bwh.harvard.edu/contact/ | 2026-12-18T06:00:02Z | `3df5bc08c9bf3672b79a5db7b1b8b1fe4eb437a014c5297c42a2f87a5d5d20d5` |
| hero-team | https://herolab.bwh.harvard.edu/team/ | 200 | https://herolab.bwh.harvard.edu/team/ | 2026-12-18T06:00:04Z | `d80515e7ab24d1b5e34fd670376e6ae6f9752e4ebd03f1ac09d347093f3adb61` |
| barrett-contact | https://barrettlab.bwh.harvard.edu/contact-us/ | 200 | https://barrettlab.bwh.harvard.edu/contact-us/ | 2026-12-18T06:00:06Z | `379b50b5582c7988093c63bc8b98ac2dff91c002ceeb447c910dd01a0da1349d` |
| henske-contact | https://henskelab.bwh.harvard.edu/contact-us/ | 200 | https://henskelab.bwh.harvard.edu/contact-us/ | 2026-12-18T06:00:08Z | `f2c8e6b7f47e45c48b3438c0fd81f315621423ea6c78ed4c8a670e6eef81fb72` |
| jia-contact | https://jialab.bwh.harvard.edu/contact/ | 200 | https://jialab.bwh.harvard.edu/contact/ | 2026-12-18T06:00:10Z | `9dffcf4c89ea53f7884581c46cde292451ab54c36e139425e34c216c2fec1da0` |
| rezende-members | https://rezendelab.bwh.harvard.edu/lab-members/ | 200 | https://rezendelab.bwh.harvard.edu/lab-members/ | 2026-12-18T06:00:12Z | `5cc148b8de5742f95126e25a13c571c7072c010a4173f0ffdb2fece32be9102a` |
| hollenhorst-contact | https://hollenhorst.bwh.harvard.edu/contact/ | 200 | https://hollenhorst.bwh.harvard.edu/contact/ | 2026-12-18T06:00:50Z | `81fff5853e48812de388737060e2eff022ec5201b71f290173aa28484fde2995` |
| dwyer-contact | https://dwyerlab.bwh.harvard.edu/contact/ | 200 | https://dwyerlab.bwh.harvard.edu/contact/ | 2026-12-18T06:00:52Z | `46ae2323749100eeed66e35ca78c9e49473e223513c333ed7668c08a69aa8b22` |
| surgical-contact | https://surgery.bwh.harvard.edu/contact-us/ | 200 | https://surgery.bwh.harvard.edu/contact-us/ | 2026-12-18T06:00:54Z | `86b18165ba3b7c8a199dbba8d326aba10f4320cedb6d2d7fe8e99a5d1b1300f4` |
| fichorova-contact | https://fichorovalab.bwh.harvard.edu/contact/ | 200 | https://fichorovalab.bwh.harvard.edu/contact/ | 2026-12-18T06:00:56Z | `edc704ecacbe8fd9127f8f9019bf19e36a5ca4039253c6b6624bbdc49eeb68cb` |
| yang-people | https://yanglab.bwh.harvard.edu/people/ | 200 | https://yanglab.bwh.harvard.edu/people/ | 2026-12-18T06:00:59Z | `6ee164e24e8b8cbbc77a120651c09c6db28b07c0c9a0cdc09dd661d3d66768a1` |
| anthony-contact | https://rmanthonylab.mgh.harvard.edu/contact-info/ | 200 | https://rmanthonylab.mgh.harvard.edu/contact-info/ | 2026-12-18T06:01:01Z | `ec6373b4dc312270f6bc37137d292a51f6660175c6ba91f1e3609a86067bed9c` |
| guopingli-peoples | https://tdrlab.mgh.harvard.edu/peoples/ | 200 | https://tdrlab.mgh.harvard.edu/peoples/ | 2026-12-18T06:01:03Z | `b012f5db6e994d29ce9ecf25542e98baf9027905e967381b30790709c2db9b88` |
| kovacheva-joinus | https://kovachevalab.bwh.harvard.edu/join-us/ | 200 | https://kovachevalab.bwh.harvard.edu/join-us/ | 2026-12-18T06:01:05Z | `305adcd279bcd2936a987b9fad32ed46fc0ab66378d0ddaebf86fd7e1c6ace31` |
| druguse-contact | https://druguselab.bwh.harvard.edu/contact-us/ | 200 | https://druguselab.bwh.harvard.edu/contact-us/ | 2026-12-18T06:01:07Z | `c57b38fafd21aaf92798572ea4508bc9d5abd37c96c1c266300911bcde66a46d` |
| oh-contact | https://www.ohlabs.org/contact-us | 200 | https://www.ohlabs.org/contact-us | 2026-12-18T06:01:07Z | `dd3d0590cedbf1e807efdf64f9163fdd01a2e90acf383c5ef5a96277778639de` |
| borges-contact | https://borgeslab.mgh.harvard.edu/colibri-wp/contact/ | 200 | https://borgeslab.mgh.harvard.edu/colibri-wp/contact/ | 2026-12-18T06:01:09Z | `0fcafe9b9380d8b711a7635ee512f6e5a7c4c984b6c1f85c3e2a7a1c18b7a2bf` |
| jonas-team | https://jonaslab.bwh.harvard.edu/team/ | 200 | https://jonaslab.bwh.harvard.edu/team/ | 2026-12-18T06:01:10Z | `e34fff5f8e356b9b6a191991a3c398cbc1277a5354570c82efe0f441907cfe63` |
| laidlaw-team | https://laidlawlab.bwh.harvard.edu/team/ | 200 | https://laidlawlab.bwh.harvard.edu/team/ | 2026-12-18T06:01:13Z | `cace913007669981caed0d4a99d4c790e49e1f886d904859905e17c61a2fbfc5` |
| stern-people | https://sternlab.bwh.harvard.edu/people/ | 200 | https://sternlab.bwh.harvard.edu/people/ | 2026-12-18T06:01:15Z | `e1a032cf54fd2ac6e1599f18685014e7f886254f2954e69e1842352040b62441` |
| golby-director | https://golbylab.bwh.harvard.edu/people/director/ | 404 | https://golbylab.bwh.harvard.edu/people/director/ | 2026-12-18T06:01:17Z | `ccab46a632c926cb673972b7560a1e87329a17711aa17347d9e32e9a7c8161c6` |
| peoplelab-about | https://peoplelab.hks.harvard.edu/about/ | 200 | https://peoplelab.hks.harvard.edu/about/ | 2026-12-18T06:02:04Z | `1ca57f554f107069edf6e9b9702c7c04773cf8c53e56ffecff796488d5c5b5f5` |
| peoplelab-contact | https://peoplelab.hks.harvard.edu/contact/ | 200 | https://peoplelab.hks.harvard.edu/contact/ | 2026-12-18T06:02:05Z | `36180af148ab2e2e8b08585c92d066975b2e938a1cd4515fcd2e31970fea8dfd` |
| segel-contact | https://segel.group/contact.html | 200 | https://segel.group/contact.html | 2026-12-18T06:02:05Z | `097f09169225eede2a47589e9fd8f4047299f236629a0660c68b2e4b731d2f78` |
| mckinley-people | https://www.mckinleylab.org/people | 200 | https://www.mckinleylab.org/people | 2026-12-18T06:02:05Z | `a2b6ad09e056851a0a888e3635bdcb9250cde9d320bb33db77ab11fa68db7a18` |
| yang-science | https://yanglab.bwh.harvard.edu/science/ | 200 | https://yanglab.bwh.harvard.edu/science/ | 2026-12-18T06:02:08Z | `cf826bda12f222893566bf55a197f8c7a16181e6c192809b5f35e1c3ff606dcc` |
| rezende-home-check | https://rezendelab.bwh.harvard.edu/research-and-publications/ | 404 | https://rezendelab.bwh.harvard.edu/research-and-publications/ | 2026-12-18T06:02:10Z | `9b01e9d68209c0e2ec145cb16d4d9fe24dade7ef5e5ef604163f893540fb05b3` |
| bwh-arc-listing | https://www.brighamandwomens.org/research/departments/center-for-neurologic-diseases/laboratory-listing | 200 | https://cni.bwh.harvard.edu/ | 2026-12-18T06:02:29Z | `1a6e54ce5b0da3df7a8569ae1b250cee0ae61644a2abcd013cdccab71c53f4bc` |

The golby-director and rezende research URLs were guesses and returned 404; they were not needed. `bwh-arc-listing`, a BWH lab-listing page, redirected to an unrelated imaging centre site and was not used.

### Batch 21

| copy | URL | HTTP | final URL (redirects) | fetched (UTC) | sha256 |
|---|---|---|---|---|---|
| boost-home | https://www.boostrobotics.ai/ | 200 | https://www.boostrobotics.ai/ (0) | 2026-12-18T06:04:41Z | `8c1d869bfc38d76819750cc6ec6eb31de3848af9cf263ef5e4042bd5d05f398d` |
| gem-board | https://jobs.gem.com/boost-robotics | 200 | https://jobs.gem.com/boost-robotics (0) | 2026-12-18T06:04:41Z | `e1c513d0b893264df2a37cf27a574fc16e1e7678f0af5c341db4cf5f83bd0dd5` |

### held.json spot-check pages

| record_id | HTTP | final URL | fetched (UTC) | sha256 |
|---|---|---|---|---|
| mass-general-brigham-the-galloway-lab | 200 | https://labgalloway.wixsite.com/website | 2026-12-18T06:02:53Z | `cb4a91e1696cc39c3f58486a307f5aa24f1ed1e8912b614f4c9f34e181505fa1` |
| mass-general-brigham-medoff-lung-immunology-lab | 200 | https://medoff-lab.squarespace.com/ | 2026-12-18T06:02:53Z | `4b56ab82b47cbd66e3bf151f3422d3d89c4b813ec3313b4c9cebcf77b68f2ed0` |
| mass-general-brigham-shin-lab | 200 | https://www.suryonshin.com/ | 2026-12-18T06:02:53Z | `679a89e5bad9a75fc6d96bb39c8bccd90c468e7aa7bc715fee91c81bb194fadb` |
| harvard-digital-reskilling-lab | 200 | https://aiinstitute.hbs.edu/digital-reskilling/ | 2026-12-18T06:02:55Z | `bc65af65037d1a896a77baee0727f8435e04d68e10162dcec5f75035db408103` |
| mass-general-brigham-pourquie-laboratory | 200 | https://pourquielab.github.io/website/ | 2026-12-18T06:02:55Z | `0b88e0d80c23a08fd4776f6157c98fcd766e997bced94bec504490e5690f60b0` |
| mass-general-brigham-mempel-lab | 200 | https://mempellab.mgh.harvard.edu/index.php | 2026-12-18T06:02:55Z | `a952fc34d01b080210f9052d4044b25da7ef8a405b310b14825280fe516686ad` |
| mass-general-brigham-bo-xia-lab | 200 | https://www.boxialab.org/ | 2026-12-18T06:02:55Z | `049a0bd693c50143408aa42be0e5fba372e00ce8708d7116f5639aa43b8ecdb4` |
| mass-general-brigham-van-galen-lab | 200 | https://vangalenlab.org/ | 2026-12-18T06:02:55Z | `fdceee630ae8e1088a655414c3129a42673895da6baccaee24aa5331479ecb62` |
| harvard-wagers-lab | 200 | https://hscrb.harvard.edu/labs/wagers-lab/ | 2026-12-18T06:02:56Z | `479f285140144a865b268d8f128f0531a0442d949b58561111601e76b2bf0a3c` |
| mass-general-brigham-lai-lab | 200 | https://www.lai-lab.com/ | 2026-12-18T06:02:56Z | `4b85eed223b9b51d7b74fafe2e4454f15040f73f2a8c6201a65bd1547e16e4f8` |
| hks-public-interest-tech-lab | 200 | https://techlab.org/ | 2026-12-18T06:02:56Z | `eb5ccb4f3288d46b42ef5728b630d2a536edf4312eadc8771ebf0d5bdb00a8cc` |
| harvard-university-mason-research-group | 200 | https://www.mason.chemistry.harvard.edu/ | 2026-12-18T06:02:56Z | `5e8ac392705733406c52a65cedd524f46fb0a48f93c1fbf87baf7374a297fa87` |
| mass-general-brigham-abudayyeh-lab | 200 | https://www.abugootlab.org/ | 2026-12-18T06:02:56Z | `96f4231e2b3d894419a53676b3f63bc4da71dd715ac12ad7877d0816d1279373` |
| mass-general-brigham-surgical-imaging-and-mechatronics-sim-lab | 200 | https://simlab.bwh.harvard.edu/ | 2026-12-18T06:02:57Z | `54325d6a49b097f36805d27c91f2c1964af3f3a257236fb7e1fbfe35733de418` |
| mass-general-brigham-the-manoach-lab | 200 | https://manoachlab.mgh.harvard.edu/ | 2026-12-18T06:02:58Z | `8515b04887f52045251a27e4cb3cfa67a325b2031296b4a3994a8b5b0a046db1` |
| mass-general-brigham-manguso-lab | 200 | https://www.mangusolab.org/ | 2026-12-18T06:02:58Z | `bef93a6a0ac962ceca2d2092620755fa5db1f43abf2adceaaba8c01c40947e09` |

No site blocked the reviewer, and no logins or forms were used.

## Rights notes

- All pages are third-party sites with no stated open licence. Reviewer copies were kept only in session scratch space for comparison; only sha256 hashes are recorded here.
- The dataset reuses one fact per lab (an organization ID) with a short identifying phrase as locator. The `checked_locator` values in the verdicts are short identifying phrases or page titles.
- The proposed reuse statements (`Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media.` for batch 22, and `Public navigation link only; no posting content, headcount, or vacancy evidence.` for batch 21) fit what is actually taken.
- See 'Long locators' above for three phrases worth trimming.
- Batch 21 records only a navigation link and the ATS name, with no posting content.

## held.json spot-check

Sample: `random.Random(2122).sample(range(128), 16)` over held.json in file order. Indices drawn: 21, 24, 38, 48, 51, 53, 74, 77, 92, 93, 99, 100, 103, 111, 112, 114. Every page returned HTTP 200 (hashes above).

| # | record_id | proposer's hold reason (short) | reviewer read | hold justified? |
|---|---|---|---|---|
| 21 | mass-general-brigham-the-galloway-lab | MGH only in weak context | Header and address block: Galloway Lab, Center for Regenerative Medicine, Massachusetts General Hospital, Simches Research Center, 185 Cambridge St. | No: provable MGH (lead) |
| 24 | mass-general-brigham-medoff-lung-immunology-lab | MGH only in weak context | Text says the lab is 'affiliated with the Division of Pulmonary and Critical Care Medicine in the Department of Medicine at MGH' and with CIID; address MGH CNY 149. | No: provable MGH (lead) |
| 38 | mass-general-brigham-shin-lab | multiple institutions (OTHER, BWH) | The 'OTHER' hits are MIT alumni news. The header gives Harvard Medical School and Brigham and Women's Hospital, with the Shin Lab at Harvard Institutes of Medicine, Rm 544. | Human read was needed; it resolves to BWH (lead) |
| 48 | harvard-digital-reskilling-lab | names no host | Page is on the HBS AI Institute site (aiinstitute.hbs.edu), with footer (c) President and Fellows of Harvard College. The reason text is inaccurate, but holding is right: host could be `harvard-hbs-ai-institute` (an existing research institute) or `harvard-university`. | Yes (reason wording off) |
| 51 | mass-general-brigham-pourquie-laboratory | BWH only in weak context | Branding is 'Pourquié Lab @Harvard Medical School' with 'Harvard Medical School · Brigham and Women's Hospital'. HMS department vs hospital host is ambiguous. | Yes |
| 53 | mass-general-brigham-mempel-lab | MGH only in weak context | Text says 'We are situated in the Charlestown Navy Yard Campus of MGH'; address is the Center for Immunology and Inflammatory Diseases, MGH. | No: provable MGH (lead) |
| 74 | mass-general-brigham-bo-xia-lab | multiple institutions (OTHER, MGH) | Lab is 'entering a new chapter at both Broad and MGH'; footer 'Xia Lab @ Broad Institute of MIT and Harvard & HMS'. Joint. | Yes |
| 77 | mass-general-brigham-van-galen-lab | names no host | Only a funder/affiliation logo strip (BWH, HMS, Harvard Cancer Center, Broad); no statement. | Yes |
| 92 | harvard-wagers-lab | multiple institutions (OTHER, MGH) | HSCRB lab page; lab address Bauer, 7 Divinity Ave. MGH appears only in the department-wide locations footer. PI is also a senior investigator at Joslin (cross-appointment). | Yes (likely `harvard-university` after a decision on the Joslin role) |
| 93 | mass-general-brigham-lai-lab | names no host | Only an address (55 Fruit St, Jackson 816) and an mgh.harvard.edu email; no named institution. | Yes |
| 99 | hks-public-interest-tech-lab | names no host | Static home page names no institution. | Yes |
| 100 | harvard-university-mason-research-group | names no host | Static page has about 200 characters of text and no institution. | Yes |
| 103 | mass-general-brigham-abudayyeh-lab | multiple institutions (OTHER) | Two addresses: MGB Gene & Cell Therapy Institute (65 Landsdowne St) and BIDMC Center for Life Science. Joint or ambiguous. | Yes |
| 111 | mass-general-brigham-surgical-imaging-and-mechatronics-sim-lab | multiple institutions (OTHER, BWH, MGH) | Text says 'The Surgical Imaging and Mechatronics (SIM) Lab at Brigham and Women's Hospital and Harvard Medical School'. Broad (PI research associate) and MGH (PI's past position) are PI-level only. | No: provable BWH (lead) |
| 112 | mass-general-brigham-the-manoach-lab | names no host | Static home page names no institution. | Yes |
| 114 | mass-general-brigham-manguso-lab | multiple institutions (OTHER, MGH) | Lab is 'based at the Broad Institute of MIT and Harvard and the Massachusetts General Hospital Center for Cancer Research'. Joint. | Yes |

Tally: 10 justified, 1 justified with inaccurate wording (digital reskilling), 5 over-cautious (Galloway, Medoff, Shin, Mempel, SIM). The 'weak context' classifier misses header address blocks ('Lab name, Center, Hospital') and 'situated in ... campus of MGH' phrasing. A sweep of the other 29 'weak context' holds is likely to yield more provable hosts.

The other categories were not sampled:

- 5 Ragon holds (joint institute per research-jobs-import.md).
- 6 fetch-failure holds.

Both are justified on their stated grounds.

## Leads (not proposals; each needs its own proposer line and review)

- `mass-general-brigham-the-galloway-lab` → `massachusetts-general-hospital` (header and address: Center for Regenerative Medicine, MGH).
- `mass-general-brigham-medoff-lung-immunology-lab` → `massachusetts-general-hospital` (affiliated with MGH Pulmonary and Critical Care; MGH CNY 149 address).
- `mass-general-brigham-mempel-lab` → `massachusetts-general-hospital` ('situated in the Charlestown Navy Yard Campus of MGH').
- `mass-general-brigham-shin-lab` → `brigham-and-womens-hospital` (header BWH and HMS; lab room in HIM).
- `mass-general-brigham-surgical-imaging-and-mechatronics-sim-lab` → `brigham-and-womens-hospital` ('SIM Lab at Brigham and Women's Hospital and Harvard Medical School').
- `harvard-digital-reskilling-lab` → decide between `harvard-hbs-ai-institute` and `harvard-university`.
- `harvard-wagers-lab` → `harvard-university` if the Joslin senior-investigator role is treated as a PI appointment.
- `mass-general-brigham-henske-lab` → resolve the BWH (title) vs MGH Krantz Family Center (contact page) location before any host is set.
- Optional: `mass-general-brigham-eichler-lab` could later point to `mgh-cgm` if lab hosts are meant to be the narrowest recorded unit.

