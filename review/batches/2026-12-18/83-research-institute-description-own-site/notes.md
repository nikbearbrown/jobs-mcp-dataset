# Notes: batch 83, research institute `description` (own-site meta descriptions)

Proposer's fetch log, 2026-12-18. Base commit `bb43c90c4c4dc7a6ceb0b75d78a4b1950d800931`. This batch changed no records, sources, scripts or git state; it wrote only this folder and the scratch folder `<scratch>/ri-desc83/`.

## Result

- **Targets:** 88 research institute records (description `not_researched`, website at the institute's own site root).
- **Proposed:** 21. Each value is one plain sentence, starts with "A" or "An", and is 10 to 22 words long.
- **Held:** 67, each with a reason in `held.json`:

| Reason | Count |
|---|---|
| Skipped as instructed (harvard-cmsa, harvard-jchs) | 2 |
| Blocked or bot check (Kempner Cloudflare challenge; Broad and NBER HTTP 403; HMS primary care redirects to an Incapsula stub) | 4 |
| A CAPTCHA widget in a form on the page (nanosi, roux, burning-glass, stone-center, tufts-wpf); the tags are otherwise usable | 5 |
| No name="description" or og:description tag (whitehead has only twitter:description) | 35 |
| Generic tag ("Homepage", the name only, a tagline, "at Northeastern", the parent's name, a "Fill" placeholder, a slogan or a "Read More" fragment) | 14 |
| Tag is page text, news or promotion, not a self-description | 7 |

- **Sources:** 9 proposals cite a registered source with the same URL (`reused-sources.json`), and 12 cite a new `org-home-<organization_id>` entry (`new-sources.json`). No URL is cited for two records.

## Method

- **Fetch.** One `curl` request per site root: a generic desktop Chrome User-Agent, `Accept` and `Accept-Language: en-US` headers, `--compressed`, following redirects, a 30-second limit. No header carried an email or any contact detail. The browser was not used and sec.gov was not fetched. Every site was fetched once, between 10:12 and 10:13 UTC, with no retries.
- **Reading.** A standard-library HTML parser read the `name="description"`, `og:description` and `twitter:description` meta tags. Only `name="description"` and `og:description` were used.
- **Choosing the tag.** `name="description"` was used where it was a real self-description. `og:description` was used in two cases where `name="description"` was only a tagline (mit-haystack, northeastern-burnes). Each proposal's locator names the tag used.
- **Writing.** Each value keeps only the kind of unit, its subject or mission area, and a host or place where the tag names one. Promotional words ("leading", "world-renowned", "pioneering", "global hub", "transformative", "national senior care leader") are dropped. A host the tag does not name (Tufts for CIRCLE, Harvard for Bloomberg Cities and the Center on the Developing Child) is left out, even when the page title names it.
- **Copying check.** I measured the longest run of words each value shares with its tag (lowercased, punctuation removed, "&" read as "and"). No run is longer than 4 words. The 4-word runs are proper names ("the Harvard Kennedy School", "in the United States", "part of Hebrew SeniorLife") or subject terms ("AI and digital technologies", "science and technology policy", "psychiatric and neurological disease", "radio astronomy, geodesy, geospace").
- **Field state.** At the base commit, all 21 proposed records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **Shape.** `python3 scripts/check_proposals.py` passes: "21 candidate lines pass format checks".
- **No meta text in this folder.** No meta text is copied into any file in this folder, so the reviewer should re-fetch the pages.

## How bot checks and CAPTCHAs were handled

- **Real bot checks** were found on three sites, which were held:
  - harvard-kempner returned HTTP 403 with a Cloudflare "Just a moment..." page.
  - broad returned an Akamai-style "Access Denied" 403.
  - nber returned a 403.
  - harvard-hms-primarycare redirected to an Incapsula script stub.
- **Form CAPTCHAs (my judgement call).** Five pages served full content with HTTP 200, but their markup includes a CAPTCHA widget inside a contact or newsletter form (reCAPTCHA: nanosi, roux; Cloudflare Turnstile: burning-glass, stone-center, tufts-wpf). The instruction says to hold a page that shows *any* CAPTCHA, so I held all five, even though the widget does not gate the page. If the rule is meant only for gates, these five can be proposed later, because their tags are usable.
- **Pages proposed although a keyword search flagged them.** A plain keyword search also matched these proposed pages, but none has a CAPTCHA widget or a challenge:
  - mit-deshpande, mit-ipc and harvard-gse-developing-child load Cloudflare's passive `/cdn-cgi/challenge-platform/scripts/jsd/main.js` script on an otherwise normal 200 page, with no challenge shown.
  - northeastern-insi, harvard-hbs-ai-institute, northeastern-burnes and tufts-feinstein contain only a forms plugin's error-message strings ("reCAPTCHA verification failed", "Turnstile verification failed", "Captcha"). They have no widget element and no CAPTCHA script.
  - The reviewer may want to confirm this reading.

## For the reviewer

1. **Redirects.**
   - `https://cpl.hks.harvard.edu/` (hks-cpl) redirects to `https://www.hks.harvard.edu/centers/cpl`, the Center's page on the Kennedy School site. The tag there is about the Center. The new source cites the record's `website_url`.
   - Three sites redirect only to add a trailing slash or "www": `https://cities.harvard.edu` (to www), `https://fic.tufts.edu` and `https://iop.harvard.edu`. Their new sources keep the record's `website_url` exactly, without the slash.
2. **Thin or mission-style tags.** These were proposed, but the values are as thin as their tags:
   - tufts-feinstein is a one-line mission statement.
   - northeastern-insi is a vision statement ("we envision").
   - hks-bloomberg-cities is a tagline about training city leaders.
   - Each value states only the subject the tag names. Reject any of them if you judge the tag a slogan.
3. **Word changes.**
   - massbudget: the value writes "Massachusetts" where the tag says "the Commonwealth"; Massachusetts is in the organization's own name.
   - harvard-hls-clje and harvard-gse-developing-child: "fairer" restates "equitable" or "more equitable".
   - harvard-iop: "in memory of" restates "as a living memorial to".
4. **Truncation.** The harvard-mrsec tag is cut off near its end, so the value uses only its complete first sentence.
5. **Different tags on one page.**
   - harvard-hls-iemi's three tags state the same aim in three lengths; the value uses `name="description"`.
   - On northeastern-burnes, `name="description"` is a learner-facing tagline, so the value uses `og:description`.
   - On hsl-marcus, `og:description` is only the name, so the value uses `name="description"`.
6. **Reuse lines must be widened.** All 9 reused sources have narrower reuse lines that do not cover a description:
   - 8 `org-page-*-location` entries: "Main location city and state only; no street address, phone or other page text."
   - `org-id-check-tufts-circle`: "Official organization or campus name, website, and main location city and state only; …".
   - The applier needs to widen each line as in batch 82.
7. **Hashes.** Many of these pages carry per-request markup, such as Cloudflare ray IDs and nonces. Their html hashes will likely differ on a re-fetch; the tag content is what matters.
8. **Whitehead.** whitehead has a usable self-description, but only in `twitter:description`. It is held under the method. Allow twitter:description if you want it.

## Fetch log

All times are UTC on 2026-12-18. "name", "og" and "twitter" stand for `name="description"`, `og:description` and `twitter:description`.

| Record | URL fetched | Time (UTC) | HTTP | Final URL | html sha256 | Tags present | Outcome |
|---|---|---|---|---|---|---|---|
| boston-municipal-research-bureau | https://bmrb.org | 10:12:45 | 200 | https://www.bmrb.org/ | `35c35f2fd770f93b` | none | held |
| mit-deshpande | https://deshpande.mit.edu/ | 10:12:51 | 200 | same | `fb6b9563ab0ae073` | name, og (identical) | proposed (name) |
| northeastern-icbh | https://cbh.northeastern.edu/ | 10:12:51 | 200 | same | `63b7f1b8162d9587` | none | held |
| mit-cbmm | https://cbmm.mit.edu/ | 10:12:52 | 200 | same | `e7eca1d61bd8d752` | none | held |
| harvard-cmsa | https://cmsa.fas.harvard.edu/ | not fetched | | | | | held (skipped as instructed) |
| harvard-hls-iemi | https://endmassincarceration.org/ | 10:12:52 | 200 | same | `ff96a4b12ee8a439` | name, og, twitter (differ) | proposed (name) |
| mit-haystack | https://www.haystack.mit.edu/ | 10:12:52 | 200 | same | `8c1833f372289968` | name, og (differ) | proposed (og) |
| mit-mcgovern | https://mcgovern.mit.edu | 10:12:52 | 200 | https://mcgovern.mit.edu/ | `54e0b94dbb09912e` | name, og (identical) | proposed (name) |
| northeastern-qmsi | https://quantum.northeastern.edu/ | 10:12:53 | 200 | same | `8b5f2d6dde71ba3d` | none | held |
| tufts-cellag | https://cellularagriculture.tufts.edu/ | 10:12:53 | 200 | same | `5aa6b06750e47027` | name | held |
| mit-edgerton | https://edgerton.mit.edu/ | 10:12:53 | 200 | same | `1ed6326937970695` | none | held |
| mit-trust-center | https://entrepreneurship.mit.edu/ | 10:12:53 | 200 | same | `b3477c8ce0768d9b` | name, og (identical) | proposed (name) |
| mit-cre | https://cre.mit.edu/ | 10:12:54 | 200 | same | `bd6d141d2563afa2` | name, og, twitter (identical) | held |
| whitehead | https://wi.mit.edu/ | 10:12:54 | 200 | same | `6b5b7d19eaa8b2b1` | twitter | held |
| tufts-circle | https://circle.tufts.edu/ | 10:12:54 | 200 | same | `1360124a49e10ffe` | name, og, twitter (identical) | proposed (name) |
| northeastern-chphr | https://chphr.northeastern.edu/ | 10:12:54 | 200 | same | `f2086222896ba8a3` | none | held |
| bu-crem | https://crem.bu.edu/ | 10:12:55 | 200 | same | `75668726d331374c` | name, og, twitter (identical) | held |
| harvard-kempner | https://kempnerinstitute.harvard.edu/ | 10:12:55 | 403 | same | `d64d84d3edf50df6` | none | held |
| mit-isn | https://isn.mit.edu/ | 10:12:56 | 200 | same | `b240fedc97c77d5d` | none | held |
| burning-glass-institute | https://www.burningglassinstitute.org/ | 10:12:56 | 200 | same | `0b1aa90f84735f10` | name, og, twitter (identical) | held |
| mit-dcm | https://comp-med.mit.edu/ | 10:12:56 | 200 | same | `874fc3113b210d05` | none | held |
| hks-cpl | https://cpl.hks.harvard.edu/ | 10:12:56 | 200 | https://www.hks.harvard.edu/centers/cpl | `58812b0f0f042244` | name, og, twitter (identical) | proposed (name) |
| northeastern-nanosi | https://nanosi.northeastern.edu/ | 10:12:57 | 200 | same | `e2201615381037d4` | name, og (identical) | held |
| mit-stone-center | https://shapingwork.mit.edu/ | 10:12:57 | 200 | same | `e6abfb9dfe07be88` | name, og (identical) | held |
| mit-cehs | https://cehs.mit.edu/ | 10:12:57 | 200 | same | `c74ee3d9a04b759d` | none | held |
| harvard-gse-digital-thriving | https://digitalthriving.gse.harvard.edu/ | 10:12:57 | 200 | same | `e58f1835a7197936` | none | held |
| hks-ash | https://ash.harvard.edu/ | 10:12:58 | 200 | same | `dfcb4a095a72f7fe` | none | held |
| massbudget | https://massbudget.org/ | 10:12:58 | 200 | same | `04ebda2167968198` | name, og (identical) | proposed (name) |
| mass-taxpayers-foundation | https://www.masstaxpayers.org/ | 10:12:58 | 200 | same | `f72b5e6035f2b9d3` | none | held |
| hks-bloomberg-cities | https://cities.harvard.edu | 10:12:58 | 200 | https://www.cities.harvard.edu/ | `cfc7e7d136735ad7` | name, og (identical) | proposed (name) |
| northeastern-roux | https://roux.northeastern.edu/ | 10:12:59 | 200 | same | `221dcc7468881c97` | name, og (identical) | held |
| harvard-hls-petrie-flom | https://petrieflom.law.harvard.edu/ | 10:12:59 | 200 | same | `6f09e98593941bc0` | name, og, twitter (identical) | held |
| tufts-feinstein | https://fic.tufts.edu | 10:12:59 | 200 | https://fic.tufts.edu/ | `94a76a112ba48dea` | name, og (identical) | proposed (name) |
| mgh-cgm | https://cgm.massgeneral.org/ | 10:13:00 | 200 | same | `ff9b002f6c673557` | name, og (identical) | held |
| northeastern-insi | https://insi.northeastern.edu/ | 10:13:04 | 200 | same | `f5d545c3933cb87b` | name, og, twitter (identical) | proposed (name) |
| northeastern-kostas | https://kostas.northeastern.edu/ | 10:13:04 | 200 | same | `0fd82444b9f279df` | none | held |
| northeastern-chew | https://chew.sites.northeastern.edu/ | 10:13:04 | 200 | same | `203798acc5e6e3c6` | none | held |
| tufts-fletcher | https://fletcher.tufts.edu | 10:13:05 | 200 | https://fletcher.tufts.edu/ | `5fa946e87b9e3dc1` | none | held |
| massinc | https://massinc.org/ | 10:13:05 | 200 | same | `289d6c052b3b480c` | name, og, twitter (identical) | held |
| harvard-iop | https://iop.harvard.edu | 10:13:05 | 200 | https://iop.harvard.edu/ | `471440ac0cce1cd8` | name | proposed (name) |
| lincoln-institute | https://www.lincolninst.edu/ | 10:13:05 | 200 | same | `a1c099b6bf617786` | none | held |
| mit-ccse | https://cse.mit.edu/ | 10:13:05 | 200 | same | `0e868f66fdb7ba31` | name, og (identical) | held |
| harvard-gsd-cgbc | https://harvardcgbc.org/ | 10:13:05 | 200 | same | `149f8767621d36c3` | og | held |
| harvard-jchs | https://www.jchs.harvard.edu/ | not fetched | | | | | held (skipped as instructed) |
| harvard-hbs-ai-institute | https://aiinstitute.hbs.edu/ | 10:13:06 | 200 | same | `9ab37c0b6ae8ea4d` | name, og (identical) | proposed (name) |
| mit-cctr | https://cctr.mit.edu/ | 10:13:06 | 200 | same | `bc46725b828bb675` | none | held |
| mit-cis | https://cis.mit.edu | 10:13:06 | 200 | https://cis.mit.edu/ | `a40ac0e6d0c580fd` | none | held |
| northeastern-ifm | https://mechanobiology.northeastern.edu/ | 10:13:06 | 200 | same | `eff2560b7ab16f16` | og | held |
| harvard-hls-clp | https://clp.law.harvard.edu/ | 10:13:07 | 200 | same | `a43863d04c73485e` | name, og (identical) | held |
| harvard-mrsec | https://www.mrsec.harvard.edu/ | 10:13:07 | 200 | same | `4bcffe2afef16cd8` | name | proposed (name) |
| mit-cci | https://cci.mit.edu/ | 10:13:07 | 200 | same | `8cd34de5d8cbbb07` | none | held |
| mit-ssrc | https://ssrc.mit.edu/ | 10:13:08 | 200 | same | `8e78a37452a80625` | none | held |
| mgh-wellman | https://wellman.massgeneral.org/ | 10:13:08 | 200 | same | `999702066584fcfb` | name | held |
| harvard-gse-developing-child | https://developingchild.harvard.edu/ | 10:13:09 | 200 | same | `0918974413b029f0` | name, og (identical) | proposed (name) |
| mit-orc | https://orc.mit.edu/ | 10:13:09 | 200 | same | `32a3ac3f6624bf69` | none | held |
| mit-lcau | https://lcau.mit.edu/ | 10:13:09 | 200 | same | `db5f0ee81cdfca88` | none | held |
| tufts-cspa | https://cspa.tufts.edu/ | 10:13:09 | 200 | same | `5f58ff4c1c551648` | name | held |
| tufts-epsilon | https://epsilon.tufts.edu/ | 10:13:09 | 200 | same | `877755d405819de0` | name | held |
| mgh-research-institute | https://research.massgeneralbrigham.org/ | 10:13:09 | 200 | same | `5974df709994bbb3` | name, og, twitter (identical) | held |
| mit-cs3 | https://cs3.mit.edu/ | 10:13:10 | 200 | same | `3e4d60c0d27a6eae` | none | held |
| broad | https://www.broadinstitute.org/ | 10:13:10 | 403 | same | `e21e6c056367465e` | none | held |
| forsyth | https://forsyth.org/ | 10:13:10 | 200 | same | `dc8b479d80f1610a` | none | held |
| mit-ceepr | https://ceepr.mit.edu/ | 10:13:10 | 200 | same | `6fe93e7821b2c2d0` | none | held |
| northeastern-burnes | https://burnes.northeastern.edu/ | 10:13:10 | 200 | same | `de4c358802ffc3e7` | name, og (differ) | proposed (og) |
| mit-picower | https://picower.mit.edu | 10:13:11 | 200 | https://picower.mit.edu/ | `196c6f6cd1da7e31` | name | proposed (name) |
| harvard-hms-primarycare | https://primarycare.hms.harvard.edu/ | 10:13:11 | 200 | https://hms.harvard.edu/education-admissions/md-program/curriculum/primary-care-education | `d02032286070b4dd` | none | held |
| harvard-hms-bioethics | https://bioethics.hms.harvard.edu/ | 10:13:11 | 200 | same | `8037a82201967988` | none | held |
| northeastern-cyber | https://cyber.northeastern.edu | 10:13:11 | 200 | https://cyber.northeastern.edu/ | `d9a936cf4c82fc31` | none | held |
| harvard-salata | https://salatainstitute.harvard.edu/ | 10:13:12 | 200 | same | `44aa2846ee553f89` | none | held |
| mgh-csb | https://csb.mgh.harvard.edu/ | 10:13:12 | 200 | same | `ee6bb05258a3575c` | name | held |
| mit-ipc | https://ipc.mit.edu/ | 10:13:13 | 200 | same | `dc3f11889158c832` | name, og (identical) | proposed (name) |
| mit-scsb | https://scsb.mit.edu/ | 10:13:13 | 200 | same | `1fda060e6d21e373` | none | held |
| wyss | https://wyss.harvard.edu/ | 10:13:13 | 200 | same | `a653bab427df6166` | name, og, twitter (identical) | held |
| nber | https://www.nber.org/ | 10:13:13 | 403 | same | `b3febbbf7774409a` | none | held |
| tufts-hnrca | https://hnrca.tufts.edu/ | 10:13:13 | 200 | same | `7c6298328503fa23` | name | held |
| harvard-hls-olin | https://laweconcenter.law.harvard.edu/ | 10:13:13 | 200 | same | `6101e1c978fd2d60` | none | held |
| umass-boston-ai-institute | https://ai.umb.edu | 10:13:14 | 200 | https://ai.umb.edu/ | `e9972e5d04189769` | none | held |
| harvard-hls-clje | https://clje.law.harvard.edu/ | 10:13:14 | 200 | same | `54f16c8eca6eb27c` | name, og, twitter (identical) | proposed (name) |
| ragon | https://ragoninstitute.org/ | 10:13:14 | 200 | same | `ca768c1d5cfe1bcc` | none | held |
| hsl-marcus | https://www.marcusinstituteforaging.org/ | 10:13:15 | 200 | same | `ab7caa9a93e7dbaa` | name, og (differ) | proposed (name) |
| mit-imes | https://imes.mit.edu/ | 10:13:15 | 200 | same | `3bb9f800c944e37e` | none | held |
| mit-cisr | https://cisr.mit.edu/ | 10:13:15 | 200 | https://mitsloan.mit.edu/centers-initiatives/mit-center-information-systems-research/about-center-information-systems-research | `18a5b96146a64f68` | name, og, twitter (identical) | held |
| tufts-icdo | https://icdorgs.org | 10:13:15 | 200 | https://icdorgs.org/ | `4c70b4aa957f6a03` | name | held |
| harvard-hls-iglp | https://iglp.law.harvard.edu/ | 10:13:16 | 200 | same | `8667f1d54d7aaf01` | og | held |
| tufts-wpf | https://worldpeacefoundation.org/ | 10:13:16 | 200 | same | `3afaac87a33e9a23` | name, og (identical) | held |
| boston-global-forum | https://bostonglobalforum.org/ | 10:13:16 | 200 | same | `be25b295d88421a5` | none | held |
| pioneer-institute | https://pioneerinstitute.org/ | 10:13:16 | 200 | same | `f16a4276340b108e` | og | held |
| hks-belfer | https://www.belfercenter.org/ | 10:13:16 | 200 | same | `b8191371abb9a635` | name | proposed (name) |
