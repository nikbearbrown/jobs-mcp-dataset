# Research institute headquarters area review notes (batch 57), 2026-12-18

## Summary

I checked all 114 lines in full; none were sampled. I accepted 100 and marked 14 `needs_evidence`. No line is rejected or in conflict.

| Lines | Accepted | Needs evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 114 | 100 | 14 | 0 | 0 | 0 |

The 14 holds fall into five groups:

- **Postal places that are not municipalities (6).** Chestnut Hill: `bc-boisi`, `bc-center-on-aging-work`, `bc-chrij`, `bc-clough`, `bc-schiller`. North Grafton: `tufts-conservation-medicine`. These follow batch 02 and the batch 55 convention.
- **Not checked (2).** `harvard-cmsa` and `harvard-jchs`. curl got Cloudflare bot-check pages, and the rules forbid loading those in the browser.
- **Host-school address with nothing of the centre's own (5).** HKS: `hks-cpl` and `hks-wiener`. The shared Fletcher-centre footer: `tufts-cilg`, `tufts-css` and `tufts-hitachi`.
- **Record identity (1).** `tufts-fletcher` is a record for "Fletcher School research centers", but the cited block is the School's own address.

Before applying, the applier must make four changes; details are under "For the applier":

1. Remove the four umb.edu entries from `new-sources.json`.
2. Widen the reuse lines of the reused sources.
3. Handle the double registration of ragon's URL.
4. Pass one locator override, for `mit-ccse`.

I am a separate reviewer. I did not open the proposer's scratchpad or other reviewers' folders. I wrote only `verdicts.jsonl` and this note. I did not change records, sources, receipts, scripts or git state. The checks ran from 07:00 to 07:20 UTC on 2026-12-18 and were rechecked at HEAD `f68dddc`.

## Fetches

- **curl.** I fetched every proposal URL once with curl, using a generic browser User-Agent with no contact details, at one URL per second, between 07:07:49 and 07:10:30 UTC. 110 returned HTTP 200 and 4 returned HTTP 403. None redirected: every cited URL is the final URL. The appendix gives each page's time and sha256.
- **The four 403s:**
  - `broad`: Akamai "Access Denied", a plain error page. I read it in my own new built-in-browser tab. The footer "Address" block gives Cambridge, MA 02142, and the page shows "© Broad Institute 2026".
  - `nber`: Varnish "403 Forbidden", a plain error page. I read it in the same tab. The footer block "National Bureau of Economic Research / Contact Us" gives Cambridge, MA 02138.
  - `harvard-cmsa`: Cloudflare "Just a moment..." challenge. I did not load it in the browser, so it is not checked.
  - `harvard-jchs`: Cloudflare "Attention Required!" with a CAPTCHA. I did not load it in the browser, so it is not checked.

  I closed my browser tab afterwards and did not touch any other tab.
- **One comparison fetch.** I fetched https://www.hks.harvard.edu/ at 07:12:06 UTC (HTTP 200, sha256 `8722e965f0b60b9d…`) to compare its sitewide footer with the HKS centre pages.
- **Proposer browser reads.** The proposer read `harvard-cmsa`, `harvard-jchs` and the held `harvard-kempner` in the built-in browser after curl got Cloudflare challenges. Under this review's rules I could not repeat that.

## Checks

1. **The quoted text is on the page.** I extracted each page's text and matched every quoted fragment in each locator. Then I read the text around each address by eye, to confirm that the fragment sits in the block the locator describes. All quotes match except two:
   - `mit-ccse` quotes "... Science and Engineering", but the page has "Science & Engineering". The corrected text is in `checked_locator`.
   - `mit-imes` has a line break inside the institute name on the page. That is not a misquote.

   Some locators show markup spacing, such as "Cambridge , MA" for `mit-sloan-climate-policy` and `mit-sloan-gcfp`. The text matches.
2. **The page is the institute's own.** For every line, the page title or heading names the institute, and the URL is the institute's own domain, subdomain or section of its host's site. One identity problem: `tufts-fletcher` (see "Holds").
3. **The block is the institute's own.** My test was whether the block itself carries something of the institute's own: its name, its own email, phone or room, or, on an independent domain, the only address on the site. A copy of the host's sitewide address in a host template does not pass. See "Host-labelled blocks".
4. **Field state.** All 114 targets, and all 36 held records, have `headquarters_area` null with status `not_researched` at HEAD `f68dddc`. Fifteen target records changed after base `871f073`, through Wikidata IDs, host organization and similar fields. None of those changes touched `headquarters_area`.
5. **Sources.**
   - There are 109 new-source IDs and 109 new URLs; none is a duplicate and all are used.
   - 105 are not registered.
   - The four umb.edu entries (`/cgs/`, `/cpm/`, `/csp/`, `/cwppp/`) were registered by batch 62 under the same IDs, but with different titles and reuse lines (see "For the applier").
   - The other 5 lines reuse registered sources.
6. **No street, room, phone or person names in the locators.** None of the 114 locators contains one. Some quote institute names that include a namesake, such as Boisi, Taubman or Gastón. Those are organization names, not contact details. The proposals' `ambiguity` text for `mit-cis`, `mit-deshpande` and `mit-orc` does quote room numbers. That text does not enter records, but it should not be copied into receipts.
7. **Coverage.** The 114 proposals plus 36 holds account for all 150 research_institute records, with no duplicates.

## Weighed questions

**Postal places that are not municipalities.** I held all six, following batch 02 and the batch 55 convention.

- In each case the page text checks out, and the block belongs to the institute. Only the city convention is open.
- For Chestnut Hill, the municipality could be Newton, Brookline or Boston depending on the building. For North Grafton, it is the Town of Grafton.
- No other proposed city is a postal place:
  - Newton, Weston, Westford, Burlington, Waltham, Medford, Somerville, Cambridge, Boston, Seattle and Portland are all municipalities.
  - "Beacon Hill, Boston" (`boston-global-forum`) is a Boston neighbourhood and is correctly given as Boston.
  - HBS at Soldiers Field is in Allston, and its page gives Boston.

**Host-labelled blocks.** Taking the institutes the coordinator named one by one:

- **`hks-cpl`: held.** The block reads "Harvard Kennedy School" and then the school's address. Its address lines are the same as the hks.harvard.edu homepage footer, and nothing in it is CPL's own. **`hks-wiener`**, which the proposer also flagged, is the same case: the address lines alone, with no name, email or room. I held it too.
  - Accepted, because each block carries the centre's name or email: `hks-carr-ryan` (own email), `hks-cid`, `hks-mrcbg` and `hks-taubman` (headed by the centre's name), and `hks-ash` (a "Physical Address" block naming the Center).
  - `hks-belfer` is accepted: belfercenter.org is the Center's own independent domain, and its footer is the only address on the site.
- **`northeastern-cyber`: accepted.** The block is headed by Khoury College, but it carries the Institute's own room and email, `cyberinstitute@`. curl's HTML contains it.
- **`mit-lcau`, `mit-cis`, `mit-deshpande`, `mit-orc`: accepted.** Each block is headed by MIT or the School, but each carries the centre's own room on the centre's own site, and `mit-cis` adds its own email. They are not the MIT sitewide footer.
- **Fletcher centres: split.** Each centre's site has a "Contact:" footer with The Fletcher School's street address.
  - `tufts-cierp` (own phone and email), `tufts-ibgc` (own email) and `tufts-leir` (own phone line) are **accepted**.
  - `tufts-cilg`, `tufts-css` and `tufts-hitachi` are **held**. Their block is identical: the School's address and the School's main phone, which is the number in the fletcher.tufts.edu footer, under "Quick Links: The Fletcher School / Tufts University". Nothing in it is the centre's own.
  - The real city is almost certainly Medford for all six, but for the three held centres this evidence is the parent's. A centre contact page or staff-directory statement would settle them.
- **Similar cases, accepted:**
  - `mit-sloan-climate-policy`: the Center's "Contact Us" line has its own email, though the street is Sloan's.
  - `mit-sloan-leadership` and `mit-sloan-gcfp`: Center-headed blocks with their own suite and email.
  - `mit-dcm`: the block names the Division and has its own email.
  - `mit-kuo-sharper` and `mit-stone-center`: own building, floor or room.

**`mgh-wellman`: accepted.** The "Contact Us" block on the Center's own site names the Center and gives Boston (MGH's Blossom Street). Under "Wellman Center Map" the page lists two more sites: Assembly Row, Somerville, and Charlestown Navy Yard. Charlestown is part of Boston under the batch 55 convention, so two of the three sites are in Boston. The single contact address under the Center's name is a fair reading of its headquarters. A maintainer who wants "main" to be stated explicitly could hold it instead.

**`bmrb`: accepted.** The "Mail" block is a street address with a suite number, not a PO box, so it is an office. The massbudget hold was for a PO box plus remote work, and does not apply here.

**`mit-sloan-gcfp`: accepted.** The "Connect with MIT GCFP" block names the Center, with its own suite and email, and says Cambridge, MA. A ZIP code adds nothing to a city field.

**`tufts-fletcher`: held for identity.** The record's display_name is "Fletcher School research centers", a group, but the evidence is The Fletcher School's own homepage footer. The group spans more than one city: the World Peace Foundation, affiliated with the School, gives Somerville. A maintainer should decide whether this record is the School itself (then Medford is supported) or should be renamed or split.

**`mit-cci`: accepted, with a warning.** The page has a hidden, off-screen spam link ("Kratom ...", via a bit.ly URL) injected directly after the Center's contact block, so the site looks compromised. The block itself (Center name, MIT building, Cambridge 02142) is plausible. A second source, such as an MIT directory page, would be better evidence. No other fetched page had this kind of injection.

**Reused sources (`broad`, `mit-isn`, `ragon`, `tufts-circle`, `whitehead`): values accepted; reuse lines must change first.** These lines cite already-registered sources whose reuse lines allow name and website only. Following the precedent of 871f073, change the lines to:

- `org-home-broad`, `org-home-whitehead`, `org-home-ragon`: "Name, organization type, link, and main location city and state only; no street address, phone or other page text."
- `org-id-check-mit-isn`, `org-id-check-tufts-circle`, `org-id-check-ragon`: "Official organization or campus name, website, and main location city and state only; no street address, phone or other page text."

**Ragon's URL is registered twice**, as `org-home-ragon` and `org-id-check-ragon`. `apply_reviewed_batch.py` requires the URL to match exactly one registry entry, so the batch will stop at line 88 as it stands. Either apply ragon on its own with `--source-id org-home-ragon`, holding it from the main run with `--hold`, or merge the duplicate registry entries first. Then widen whichever entry is cited.

## For the applier

1. **Remove the four umb.edu entries from `new-sources.json`:** `org-page-umass-boston-cgs-location`, `-cpm-`, `-csp-` and `-cwppp-`. Batch 62 registered them under the same IDs with different titles and a reuse line that already covers city and state. Passing them unchanged makes `apply_reviewed_batch.py` stop with "already registered with different content".
2. **Widen the six reuse lines** above, and resolve ragon's double registration.
3. **Pass a locator override for `mit-ccse`:**
   `{"mit-ccse": "homepage footer address on the Center's own site: \"Cambridge, MA 02139\"; footer \"© 2026 MIT Center for Computational Science & Engineering\""}`
4. **Recheck the baseline.** Confirm each target is still null and `not_researched` when applying. HEAD has moved since `871f073`.
5. **Leave the 14 needs_evidence lines and the 36 proposer holds `not_researched`.** I did not re-research the proposer's 36 holds. I confirmed only that their records are still empty.

## Appendix: per-line fetch record

| # | record_id | verdict | HTTP | UTC | page sha256 (first 16) |
|---|---|---|---|---|---|
| 1 | allen-institute-for-ai | accepted | 200 | 07:07:49 | `209d47c699c15a5a` |
| 2 | bc-boisi | needs_evidence | 200 | 07:07:51 | `c4ccee1af49bb4ba` |
| 3 | bc-center-on-aging-work | needs_evidence | 200 | 07:07:52 | `6a4a6ed8d6510979` |
| 4 | bc-chrij | needs_evidence | 200 | 07:07:53 | `47f9ee9b713e7ceb` |
| 5 | bc-clough | needs_evidence | 200 | 07:07:54 | `7d02c939b99849a7` |
| 6 | bc-isr | accepted | 200 | 07:07:56 | `9fd9f05fe31f53b2` |
| 7 | bc-rappaport | accepted | 200 | 07:07:57 | `067aac6c557b2fe0` |
| 8 | bc-schiller | needs_evidence | 200 | 07:07:58 | `1f9152d550aa84ea` |
| 9 | bc-weston-observatory | accepted | 200 | 07:07:59 | `07a5813f663cb837` |
| 10 | boston-global-forum | accepted | 200 | 07:08:01 | `5ad30bef3ae476fd` |
| 11 | boston-municipal-research-bureau | accepted | 200 | 07:08:02 | `292390a0b3f6cd2a` |
| 12 | brandeis-crown | accepted | 200 | 07:08:05 | `4b6c759d8b23ef29` |
| 13 | brandeis-gordon-center | accepted | 200 | 07:08:06 | `ca339a6fb9485a95` |
| 14 | brandeis-mrsec | accepted | 200 | 07:08:07 | `7ed39ed39f791a1b` |
| 15 | brandeis-rosenstiel | accepted | 200 | 07:08:09 | `473ff22de5afb328` |
| 16 | brandeis-volen | accepted | 200 | 07:08:10 | `b27b6687032422dc` |
| 17 | broad | accepted | 403 | 07:08:11 | `197e7fc86db525fa` |
| 18 | bu-ceid | accepted | 200 | 07:08:12 | `a974895ee1549a73` |
| 19 | bu-cise | accepted | 200 | 07:08:14 | `c26d77d680320513` |
| 20 | bu-crem | accepted | 200 | 07:08:17 | `75668726d331374c` |
| 21 | bu-gdp | accepted | 200 | 07:08:19 | `41dae137d169d4b3` |
| 22 | bu-igs | accepted | 200 | 07:08:20 | `5512592878c03223` |
| 23 | bu-mechanobiology | accepted | 200 | 07:08:23 | `cc14ed66fc2821b5` |
| 24 | bu-photonics | accepted | 200 | 07:08:24 | `19efa13ec59082ad` |
| 25 | forsyth | accepted | 200 | 07:08:26 | `8410feb67a1a367d` |
| 26 | harvard-cmsa | needs_evidence | 403 | 07:08:27 | `7b9e9a23f732074a` |
| 27 | harvard-gsd-cgbc | accepted | 200 | 07:08:28 | `149f8767621d36c3` |
| 28 | harvard-gse-developing-child | accepted | 200 | 07:08:29 | `98a91b810aa46a03` |
| 29 | harvard-hbs-bigs | accepted | 200 | 07:08:30 | `6692a1db054b4b0f` |
| 30 | harvard-hls-clje | accepted | 200 | 07:08:32 | `c0137aba59e38e07` |
| 31 | harvard-hls-clp | accepted | 200 | 07:08:33 | `c09ebcbaef3e7612` |
| 32 | harvard-hls-iglp | accepted | 200 | 07:08:34 | `001be9a10c496111` |
| 33 | harvard-hls-petrie-flom | accepted | 200 | 07:08:36 | `07b4ea8d0ae8332d` |
| 34 | harvard-hms-bioethics | accepted | 200 | 07:08:37 | `a9c7158034aef4b6` |
| 35 | harvard-iop | accepted | 200 | 07:08:38 | `f72ec065baece0e1` |
| 36 | harvard-jchs | needs_evidence | 403 | 07:08:39 | `66836412cecfee9f` |
| 37 | harvard-mrsec | accepted | 200 | 07:08:40 | `f15613378b82cc6c` |
| 38 | hks-ash | accepted | 200 | 07:08:42 | `8f15c58b22b39e07` |
| 39 | hks-belfer | accepted | 200 | 07:08:43 | `b8191371abb9a635` |
| 40 | hks-bloomberg-cities | accepted | 200 | 07:08:44 | `5983f732a83bd2aa` |
| 41 | hks-carr-ryan | accepted | 200 | 07:08:45 | `a8c4496f071a3afd` |
| 42 | hks-cid | accepted | 200 | 07:08:49 | `1cce0a92d4a2bf6f` |
| 43 | hks-cpl | needs_evidence | 200 | 07:08:53 | `1d00c5ea915d9b8c` |
| 44 | hks-mrcbg | accepted | 200 | 07:08:54 | `cf463b92ce386c8e` |
| 45 | hks-taubman | accepted | 200 | 07:08:56 | `24532100b45037a5` |
| 46 | hks-wiener | needs_evidence | 200 | 07:08:57 | `05c23fcb6fc6288a` |
| 47 | lincoln-institute | accepted | 200 | 07:08:59 | `3d639709ddf5cf55` |
| 48 | mass-taxpayers-foundation | accepted | 200 | 07:09:00 | `366e9ba8fdd0c512` |
| 49 | massinc | accepted | 200 | 07:09:01 | `ab1397c7e309715a` |
| 50 | mgh-cgm | accepted | 200 | 07:09:02 | `c7094a4847d92aa7` |
| 51 | mgh-csb | accepted | 200 | 07:09:06 | `e8202604b1064b7d` |
| 52 | mgh-wellman | accepted | 200 | 07:09:07 | `aac70e37fa10a727` |
| 53 | mit-cci | accepted | 200 | 07:09:08 | `140c006338381dbd` |
| 54 | mit-ccse | accepted | 200 | 07:09:10 | `a2d49443e48ea9d7` |
| 55 | mit-cctr | accepted | 200 | 07:09:11 | `bc46725b828bb675` |
| 56 | mit-ceepr | accepted | 200 | 07:09:12 | `9a0abfc59a0d3d91` |
| 57 | mit-cehs | accepted | 200 | 07:09:14 | `8c478f3987dde5d5` |
| 58 | mit-cis | accepted | 200 | 07:09:16 | `5b67c5fc99113356` |
| 59 | mit-cre | accepted | 200 | 07:09:17 | `1a0d38f649e7b252` |
| 60 | mit-cs3 | accepted | 200 | 07:09:19 | `3e4d60c0d27a6eae` |
| 61 | mit-dcm | accepted | 200 | 07:09:20 | `874fc3113b210d05` |
| 62 | mit-deshpande | accepted | 200 | 07:09:21 | `4854d51c4b24dbee` |
| 63 | mit-edgerton | accepted | 200 | 07:09:22 | `1ed6326937970695` |
| 64 | mit-haystack | accepted | 200 | 07:09:23 | `8c1833f372289968` |
| 65 | mit-imes | accepted | 200 | 07:09:25 | `3bb9f800c944e37e` |
| 66 | mit-ipc | accepted | 200 | 07:09:26 | `fd5bb40becb11189` |
| 67 | mit-isn | accepted | 200 | 07:09:27 | `b240fedc97c77d5d` |
| 68 | mit-kuo-sharper | accepted | 200 | 07:09:28 | `4b86f8d42335938f` |
| 69 | mit-lcau | accepted | 200 | 07:09:29 | `db5f0ee81cdfca88` |
| 70 | mit-mcgovern | accepted | 200 | 07:09:31 | `bb55573678fbeceb` |
| 71 | mit-orc | accepted | 200 | 07:09:32 | `35a9fc0e3981ff4f` |
| 72 | mit-picower | accepted | 200 | 07:09:33 | `196c6f6cd1da7e31` |
| 73 | mit-scsb | accepted | 200 | 07:09:34 | `1fda060e6d21e373` |
| 74 | mit-sloan-climate-policy | accepted | 200 | 07:09:36 | `265b4b03a30460de` |
| 75 | mit-sloan-gcfp | accepted | 200 | 07:09:37 | `3678880654d4f4b7` |
| 76 | mit-sloan-leadership | accepted | 200 | 07:09:38 | `c65f667c658cf019` |
| 77 | mit-ssrc | accepted | 200 | 07:09:39 | `8e78a37452a80625` |
| 78 | mit-stone-center | accepted | 200 | 07:09:40 | `7223a7019e9cb144` |
| 79 | mit-trust-center | accepted | 200 | 07:09:42 | `b3477c8ce0768d9b` |
| 80 | nber | accepted | 403 | 07:09:43 | `311d3cf242bb9160` |
| 81 | northeastern-barnett | accepted | 200 | 07:09:44 | `d873632d11a05776` |
| 82 | northeastern-cyber | accepted | 200 | 07:09:46 | `d9a936cf4c82fc31` |
| 83 | northeastern-dukakis | accepted | 200 | 07:09:47 | `a3c9e5071a6f49a4` |
| 84 | northeastern-insi | accepted | 200 | 07:09:49 | `ca96cdfad0db7674` |
| 85 | northeastern-kostas | accepted | 200 | 07:09:50 | `0fd82444b9f279df` |
| 86 | northeastern-roux | accepted | 200 | 07:09:51 | `fe6474e27b5ab950` |
| 87 | pioneer-institute | accepted | 200 | 07:09:52 | `f1cd9eef58c316bc` |
| 88 | ragon | accepted | 200 | 07:09:54 | `eec4479fc2f8398c` |
| 89 | tufts-cierp | accepted | 200 | 07:09:55 | `354beb7457b5911b` |
| 90 | tufts-cilg | needs_evidence | 200 | 07:09:56 | `d073efbd3b36ab2c` |
| 91 | tufts-circle | accepted | 200 | 07:09:58 | `1360124a49e10ffe` |
| 92 | tufts-conservation-medicine | needs_evidence | 200 | 07:10:00 | `a585c3300d4fd424` |
| 93 | tufts-cspa | accepted | 200 | 07:10:01 | `5f58ff4c1c551648` |
| 94 | tufts-css | needs_evidence | 200 | 07:10:02 | `c3b45125e3cea510` |
| 95 | tufts-epsilon | accepted | 200 | 07:10:03 | `877755d405819de0` |
| 96 | tufts-feinstein | accepted | 200 | 07:10:05 | `51b1ac5e19eed449` |
| 97 | tufts-fletcher | needs_evidence | 200 | 07:10:07 | `5fa946e87b9e3dc1` |
| 98 | tufts-gdae | accepted | 200 | 07:10:08 | `dfbddfec7a156780` |
| 99 | tufts-hitachi | needs_evidence | 200 | 07:10:09 | `f59c643e355d9422` |
| 100 | tufts-hnrca | accepted | 200 | 07:10:13 | `7c6298328503fa23` |
| 101 | tufts-ibgc | accepted | 200 | 07:10:14 | `4bacc8ed6d2fa0e9` |
| 102 | tufts-leir | accepted | 200 | 07:10:16 | `c5ae46fbf8fba7b9` |
| 103 | tufts-wpf | accepted | 200 | 07:10:18 | `9b48216692f1345e` |
| 104 | umass-boston-cgs | accepted | 200 | 07:10:19 | `cebecff565e31581` |
| 105 | umass-boston-cpct | accepted | 200 | 07:10:20 | `99434077b5de078b` |
| 106 | umass-boston-cpm | accepted | 200 | 07:10:21 | `8bc7df6f2891bdab` |
| 107 | umass-boston-csp | accepted | 200 | 07:10:22 | `3fa0e1126324fb01` |
| 108 | umass-boston-csr | accepted | 200 | 07:10:23 | `e9e858ef451eafec` |
| 109 | umass-boston-cwppp | accepted | 200 | 07:10:24 | `16eb21fa3eeb13a3` |
| 110 | umass-boston-gaston | accepted | 200 | 07:10:26 | `1c807d3d192d6d92` |
| 111 | umass-boston-gerontology | accepted | 200 | 07:10:27 | `9b0ed3fac11d0777` |
| 112 | umass-boston-green-chemistry | accepted | 200 | 07:10:28 | `335c74b094dbc4a1` |
| 113 | whitehead | accepted | 200 | 07:10:29 | `6b5b7d19eaa8b2b1` |
| 114 | wyss | accepted | 200 | 07:10:30 | `c52339c671dae928` |

The HTTP column shows the curl status. For broad (17) and nber (80), curl's 403 was a plain error page, and the value was checked in the built-in browser instead. For harvard-cmsa (26) and harvard-jchs (36), the 403 was a bot-check page, so those lines were not checked.
