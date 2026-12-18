# Notes: batch 86, company `description` (own-site meta descriptions)

Proposer's fetch log, 2026-12-18. Base commit `265d6642a136ac72c80a126dbba0786c6f259cce`. This batch changed no records, sources, scripts or git state.

## Result

- **Targets:** 146 company records with a website and a `not_researched` description.
- **Proposed:** 44. Each value is one plain sentence and starts with "A" or "An". Each says what the company makes or does, and for whom where the tag says so.
- **Held:** 102, each with a reason in `held.json`:

| Reason | Count |
|---|---|
| Not attempted in the time box (page has a tag that was not reviewed) | 46 |
| No description tag (16), or the tags are present but empty (6) | 22 |
| Slogan or marketing only | 16 |
| Bot check: HTTP 202 SiteGround CAPTCHA page (`/.well-known/sgcaptcha/` redirect) | 13 |
| Generic or off-topic tag (tatum-robotics: the name only; riibotics: the name and a tagline; scalable-robotics: patents only) | 3 |
| Blocked: sangtera, HTTP 403 | 1 |
| Not fetched: amazon-web-services (amazon.com excluded tonight) | 1 |

- **Sources.** Every proposal reuses the record's registered `startup-site-<id>` homepage source with the same URL, so `new-sources.json` is empty and `reused-sources.json` lists 44 ids.
  - Each target URL also matches other registered sources, which I did not cite:
    - `startup-route-<id>-1` (a careers navigation-link source), for 24 of the 44
    - `sec-company-identity-<id>`, for 5 of the 44
  - No URL is cited for two records.
- **The 44 `startup-site-*` reuse lines must be widened.** Their current text is "Company operating name and public homepage URL only; no source prose."
  - Suggested new line: "Company operating name, public homepage URL, and a short paraphrased self-description (page meta description) only; no other source prose."
  - For sublime-systems and acumino, say "(page og:description tag)" instead of "(page meta description)".

## Method

- **Fetch.** One `curl` request per site root, 10 in parallel, between 10:33:05 and 10:33:10 UTC:
  - a generic desktop Chrome User-Agent
  - `Accept` and `Accept-Language: en-US` headers
  - `--compressed`, following redirects, with a 25-second limit
  - No header carried contact details. The browser was not used, and nothing was retried.
  - aws.amazon.com and sec.gov were not fetched.
- **Reading.** A standard-library parser read the `name="description"`, `og:description` and `twitter:description` meta tags.
- **Choosing the tag.**
  - 42 values use `name="description"`.
  - Two use `og:description`:
    - sublime-systems, which has no name tag
    - acumino, where the og tag is the plain form of the name tag without the ROI claim
  - Each locator names the tag used.
- **Writing.**
  - Marketing words are dropped ("revolutionary", "leading", "first", "cutting-edge", "next-gen", "low-cost").
  - So are figures and forward claims: store counts, price per hour, capacity and loss multiples, availability dates and funding mentions.
  - Nothing comes from the page title or from memory.
- **Copying check.** I measured the longest run of words each value shares with its tag (lowercased, punctuation and hyphens removed, "&" read as "and"). No run is longer than 4 words. The 12 four-word runs are subject terms or plain connectors:
  - subject terms: "fault tolerant quantum computers", "onco selective mrna therapeutics", "aem electrolyzer stacks for", "an autonomous manufacturing platform"
  - plain connectors: "to discover and develop", "on the shop floor", "for mission critical industries"
- **Field state.** At the base commit, all 44 records have `description.value` null and `value_status.description` `not_researched`, and each record's `website_url` equals the fetched URL.
- **Shape.** `scripts/check_proposals.py` passes: "44 candidate lines pass format checks".
- **No tag text in this folder.** No tag text is copied into any file here; the reviewer should re-fetch the pages.

## For the reviewer

1. **Bot checks.**
   - 13 sites returned HTTP 202 with a SiteGround CAPTCHA redirect page:
     - osmoses, sanaheal, form-energy, droplet-biosciences, electrified-thermal-solutions, matrisome-bio, contactile
     - quantivly, via-separations, copernic-catalysts, untill, black-i-robotics, idx20
   - sangtera returned 403.
   - All 14 are held.
   - None of the 44 proposed pages was a challenge page. All returned HTTP 200 with normal content.
2. **Truncated tags.** The tags for terrestrial-bio and sublime-systems are cut off near their ends, so their values use only the complete sentences.
3. **Thinnest values.** These rest on short tags:
   - qunett: hardware for connecting quantum devices
   - veir: superconducting power line technology
   - skyline-therapeutics: a gene therapy company
   - venova-technologies: birth control for women
   - Each is a factual statement of what the company makes, not a slogan.
4. **Renderings to check.**
   - "Production agriculture" became "farming" (rowbot-systems).
   - "4D" became "four dimensions" (chronospace).
   - "Open SDK" became "open software development kit" (modalai).
   - "Lower-carbon" restates the tag's claim of a much smaller carbon footprint (sublime-systems).
   - "Lowers physical strain" restates "reduces physical burden" (able-innovations).
   - kernal-biologics's place, "Cambridge, Massachusetts", is in its tag ("Cambridge, MA").
5. **Not attempted.** 46 held records have a tag that I did not review in the time box. Some of them may give usable lines in a later batch, for example rstream, magnendo, humanoid, isee, kytopen, whelix and dusty-robotics.

## Fetch log

All times are UTC on 2026-12-18. "name", "og" and "twitter" stand for non-empty `name="description"`, `og:description` and `twitter:description` tags.

| Record | URL fetched | Time (UTC) | HTTP | Final URL | html sha256 | Tags present | Outcome |
|---|---|---|---|---|---|---|---|
| ascend-robotics | https://www.ascendrobotics.com/ | 10:33:05 | 200 | same | `40efe02c889234aa` | name, og, twitter | held: slogan or marketing only |
| algorized | https://www.algorized.com/ | 10:33:05 | 200 | same | `40eca7457ad66bd4` | name, og, twitter | held: not attempted in the time box |
| scalable-robotics | https://scalablerobotics.ai/ | 10:33:05 | 200 | same | `3f4da976b03852b3` | og | held: not a self-description |
| pearl-bio | https://www.pearlbio.com/ | 10:33:05 | 200 | same | `c7f3125b8fd0bcf3` | name, og, twitter | proposed (name) |
| wibotic | https://www.wibotic.com/ | 10:33:05 | 200 | same | `33ce2b8f35c1d78f` | name, og, twitter | proposed (name) |
| active-surfaces | https://www.activesurfaces.xyz/ | 10:33:05 | 200 | same | `d37bc4d20698c2f7` | none | held: no usable description tag |
| canvair | https://www.canvair.co/ | 10:33:05 | 200 | same | `61398926aee335d1` | name | proposed (name) |
| craniosense | https://www.craniosense.com/ | 10:33:05 | 200 | same | `74a7da0d061bc3e4` | none | held: no usable description tag |
| dynocardia | https://www.dynocardia.care/ | 10:33:05 | 200 | same | `3d288ce4f762109a` | none | held: no usable description tag |
| cartesian-systems | https://www.cartesian.systems/ | 10:33:05 | 200 | same | `a343bc1302267309` | name, og, twitter | proposed (name) |
| air-robotics | https://www.airoboticstudio.com/ | 10:33:06 | 200 | same | `8e3beddc2fc3f34e` | none | held: no description tag |
| pison-technology | https://pison.com/ | 10:33:06 | 200 | same | `c7a1cabf7f327413` | og | held: not attempted in the time box |
| almetra | https://www.almetra.ai/ | 10:33:06 | 200 | same | `703e2a78dd310983` | name, og, twitter | proposed (name) |
| finwave | https://finwavesemi.com/ | 10:33:06 | 200 | same | `abd0f99d630da037` | name | held: slogan or marketing only |
| osmoses | https://osmoses.com/ | 10:33:06 | 202 | SiteGround CAPTCHA page | `3b11fbb12c8af489` | none | held: bot check |
| chronospace | https://chronospace.ai/ | 10:33:06 | 200 | same | `e9a5d4327667f762` | name, og, twitter | proposed (name) |
| veir | https://veir.com/ | 10:33:06 | 200 | same | `c2c750167406e342` | name, og, twitter | proposed (name) |
| axiomatic-ai | https://axiomatic.ai/ | 10:33:06 | 200 | same | `88caf0ff6e591bb7` | name, og, twitter | proposed (name) |
| sanaheal | https://sanaheal.com/ | 10:33:06 | 202 | SiteGround CAPTCHA page | `d48331abbd7466ab` | none | held: bot check |
| mantel | https://mantelcapture.com/ | 10:33:06 | 200 | same | `82de0b7c4a813944` | none | held: no description tag |
| amide | https://www.amidetech.com/ | 10:33:06 | 200 | same | `787937e045d769c0` | name, og | proposed (name) |
| tutor-intelligence | https://tutorintelligence.com/ | 10:33:06 | 200 | same | `b898ab89e8052d69` | name, og, twitter | proposed (name) |
| xyz-robotics | https://www.xyzrobotics.com/ | 10:33:06 | 200 | same | `ed1b4d67e4187276` | name | proposed (name) |
| spacerake | https://spacerake.net/ | 10:33:06 | 200 | same | `b6f120f62056933f` | name, og, twitter | held: slogan or marketing only |
| emvolon | https://www.emvolon.com/ | 10:33:06 | 200 | same | `9f57a9058c90c3ea` | name, og, twitter | proposed (name) |
| rstream | https://www.rstreamrecycling.com/ | 10:33:06 | 200 | same | `45a2b970a138a6ad` | name, og, twitter | held: not attempted in the time box |
| postera | https://postera.ai/ | 10:33:06 | 200 | same | `cff7d562e17a6b57` | name, og | proposed (name) |
| bloomer-tech | https://www.bloomertech.com/ | 10:33:06 | 200 | same | `4f6f2d727f5c85fb` | none | held: no usable description tag |
| evoloh | https://evoloh.com/ | 10:33:06 | 200 | same | `a68b052162a3acca` | name, og, twitter | proposed (name) |
| acumino | https://acumino.ai/ | 10:33:06 | 200 | same | `1e3bf926400e2b2f` | name, og, twitter | proposed (og) |
| modalai | https://www.modalai.com/ | 10:33:06 | 200 | same | `97e727d714f630ee` | name, og, twitter | proposed (name) |
| skyline-therapeutics | https://www.skytx.com/ | 10:33:06 | 200 | same | `3617f45e669df2f7` | name | proposed (name) |
| terrestrial-bio | https://www.terrestrialbio.com/ | 10:33:06 | 200 | same | `b83f648990a9ab9a` | name, og, twitter | proposed (name) |
| venova-technologies | https://www.venovatechnologies.com/ | 10:33:06 | 200 | same | `99137854f08c05e6` | name, og, twitter | proposed (name) |
| thinking-robots | https://thinkingrobots.ai/ | 10:33:06 | 200 | same | `7958174dee7f930a` | none | held: no description tag |
| neurobionics | https://neurobionics.io/ | 10:33:07 | 200 | same | `973820dd08cb8c2f` | name, og | proposed (name) |
| sublime-systems | https://sublime-systems.com/ | 10:33:07 | 200 | same | `139703e8554d9502` | og | proposed (og) |
| qunett | https://www.qunett.com/ | 10:33:07 | 200 | same | `e67c5f21912079f6` | name, og, twitter | proposed (name) |
| kraken-robotics | https://www.krakenrobotics.com/ | 10:33:07 | 200 | same | `3378a6a00295a7f5` | name, og, twitter | proposed (name) |
| hypervend | https://hypervend.com/ | 10:33:07 | 200 | same | `d40be8316ac1b84a` | none | held: no description tag |
| ori | https://www.oriliving.com/ | 10:33:07 | 200 | same | `9be1cd4889778ca4` | name, og, twitter | held: slogan or marketing only |
| brecourt-solutions | https://brecourtsolutions.com/ | 10:33:07 | 200 | same | `d02e34b05b2bdaf1` | name, og, twitter | held: not attempted in the time box |
| revolute-robotics | https://revoluterobotics.com/ | 10:33:07 | 200 | same | `d56db1d2ead2dfeb` | none | held: no description tag |
| addis-energy | https://addisenergy.com/ | 10:33:07 | 200 | same | `5038606ce2d2ff64` | none | held: no description tag |
| kairox-systems | https://www.kairoxsys.com/ | 10:33:07 | 200 | same | `da088036ba75f1d6` | name, og | proposed (name) |
| window-therapeutics | https://windowtx.com/ | 10:33:07 | 200 | same | `7ed663005850bcb1` | none | held: no description tag |
| general-robotics | https://www.general-robotics.com/ | 10:33:07 | 200 | same | `332f4ad0537bb782` | name, og, twitter | proposed (name) |
| cleo | https://cleorobotics.com/ | 10:33:07 | 200 | same | `f82ec4590d8d7412` | none | held: no description tag |
| rise-robotics | https://www.riserobotics.com/ | 10:33:07 | 200 | same | `f6e16fb95c2f017e` | name, og, twitter | held: slogan or marketing only |
| phagepro | https://www.phageproinc.com/ | 10:33:07 | 200 | same | `767711c530b25f89` | name, og, twitter | held: not attempted in the time box |
| bridge-appliances | https://www.bridgeappliances.com/ | 10:33:07 | 200 | same | `dc0195f0b094a8f9` | name, og, twitter | held: not attempted in the time box |
| sangtera | https://www.sangtera.com/ | 10:33:07 | 403 | same | `098945e5ca0dc9d8` | none | held: blocked |
| quera | https://www.quera.com/ | 10:33:07 | 200 | same | `effe95721df637a1` | name, og, twitter | proposed (name) |
| ras-labs | https://raslabs.com/ | 10:33:07 | 200 | same | `1b50f7bb1d1bd6f5` | name, og, twitter | proposed (name) |
| synthium | https://www.synthium.xyz/ | 10:33:08 | 200 | same | `783499eb06c2e7d2` | name, og, twitter | held: not attempted in the time box |
| magnendo | https://www.magnendo.com/ | 10:33:08 | 200 | same | `535b9eccf4f9dcde` | name, og, twitter | held: not attempted in the time box |
| glidance | https://www.glidance.io/ | 10:33:08 | 200 | same | `78f9fd1996d6878c` | name, og, twitter | proposed (name) |
| adden-energy | https://addenenergy.com | 10:33:08 | 200 | https://addenenergy.com/ | `2260d06b216004c3` | none | held: no description tag |
| form-energy | https://formenergy.com/ | 10:33:08 | 202 | SiteGround CAPTCHA page | `42657f38f1991cff` | none | held: bot check |
| sora-fuel | https://www.sorafuel.com/ | 10:33:08 | 200 | same | `e87882f3b53ef49d` | name | held: slogan or marketing only |
| droplet-biosciences | https://dropletbiosci.com/ | 10:33:08 | 202 | SiteGround CAPTCHA page | `2b1f17f72b59f2ca` | none | held: bot check |
| foray-bioscience | https://foraybio.com/ | 10:33:08 | 200 | same | `8f16d15aad89d621` | name, og, twitter | held: not attempted in the time box |
| mvp-robotics | https://www.mvprobotics.com/ | 10:33:08 | 200 | same | `7e5d78b7f5d9e921` | name, og, twitter | proposed (name) |
| axoft | https://axoft.us/ | 10:33:08 | 200 | same | `d0bcafc2228366be` | name, og, twitter | held: slogan or marketing only |
| electrified-thermal-solutions | https://electrifiedthermal.com/ | 10:33:08 | 202 | SiteGround CAPTCHA page | `89848172834fc0c0` | none | held: bot check |
| kano | https://kanotherapeutics.com/ | 10:33:08 | 200 | same | `2218a13c84d2ef94` | none | held: no description tag |
| optigon | https://www.optigon.us/ | 10:33:08 | 200 | same | `e78c432f39fb1a77` | name, og, twitter | proposed (name) |
| logicboots | https://logicboots.com | 10:33:08 | 200 | https://logicboots.com/ | `f77d5484e8285f38` | name | held: not attempted in the time box |
| cor-platform | https://www.corp-ldig.com/home | 10:33:08 | 200 | same | `b278db3e01480af7` | og | held: not attempted in the time box |
| dawn-industries | https://www.dawnxr.com/ | 10:33:08 | 200 | same | `4d85faa1576ced4f` | name | held: not attempted in the time box |
| zulusolar | https://www.zulusolar.com/ | 10:33:08 | 200 | same | `2d74390ef68d5d20` | none | held: no description tag |
| kernal-biologics | https://www.kernalbio.com/ | 10:33:08 | 200 | same | `4ab9277a659950c8` | name, og, twitter | proposed (name) |
| predicta | https://www.predictabiosciences.com | 10:33:08 | 200 | https://www.predictabiosciences.com/ | `93a76cfb755dc2e5` | none | held: no description tag |
| contactile | https://contactile.com | 10:33:08 | 202 | SiteGround CAPTCHA page | `f50a8f51422b6cf8` | none | held: bot check |
| matrisome-bio | https://matrisomebio.com/ | 10:33:08 | 202 | SiteGround CAPTCHA page | `28c423a9098b5ae0` | none | held: bot check |
| tatum-robotics | https://tatumrobotics.com/ | 10:33:08 | 200 | same | `6874d00d3b437837` | og, twitter | held: generic tag |
| maglev-aero | https://maglevaero.com/ | 10:33:08 | 200 | same | `77fedfdaea62117e` | name | held: not attempted in the time box |
| riibotics | https://www.riibotics.io | 10:33:08 | 200 | https://www.riibotics.io/ | `533fe40dcf0a6222` | name, og | held: generic tag |
| highland-instruments | https://www.highlandinstruments.us/ | 10:33:08 | 200 | same | `b24a8e358dd2ad26` | none | held: no usable description tag |
| boost-robotics | https://www.boostrobotics.ai/ | 10:33:08 | 200 | same | `8c1d869bfc38d768` | name, og, twitter | held: slogan or marketing only |
| onyx | https://www.onyxresearch.ai/ | 10:33:09 | 200 | same | `2283c6b3a5da3698` | name, og, twitter | held: not attempted in the time box |
| luminous | https://luminousrobotics.com/ | 10:33:09 | 200 | same | `5ca612d2c65cef13` | name, og | proposed (name) |
| greensight | https://www.greensightag.com/ | 10:33:09 | 200 | same | `4ed2d92e77c1e4ab` | name, og, twitter | held: not attempted in the time box |
| rhoman-aerospace | https://www.rhoman.aero/ | 10:33:09 | 200 | same | `d80ec7ca5b3bac12` | name, og, twitter | held: not attempted in the time box |
| evodenovo | https://evodenovo.us/ | 10:33:09 | 200 | same | `0b044cbd4cce9391` | name, og, twitter | proposed (name) |
| nexterity | https://www.nexterity.tech/ | 10:33:09 | 200 | same | `ead589e78b634fce` | name, og, twitter | held: not attempted in the time box |
| prosperous-robotics | https://prosperousrobotics.com/ | 10:33:09 | 200 | same | `cf85eaedf68fec02` | name, og | held: not attempted in the time box |
| cambridge-terahertz | https://www.thzcorp.com/ | 10:33:09 | 200 | same | `33fba166275650da` | name, og | held: not attempted in the time box |
| gaia-ai | https://www.gaia-ai.eco/ | 10:33:09 | 200 | same | `bf9bff0369162600` | name, og, twitter | held: not attempted in the time box |
| rowbot-systems | https://www.rowbot.com/ | 10:33:09 | 200 | same | `d988f49d22620255` | name, og, twitter | proposed (name) |
| robigo | https://www.robigo.bio/ | 10:33:09 | 200 | same | `4f0c5300b00eee78` | name, og, twitter | held: not attempted in the time box |
| activ-surgical | https://www.activsurgical.com/ | 10:33:09 | 200 | same | `78d35fb08f51bd3d` | name, og | held: not attempted in the time box |
| realtime-robotics | https://rtr.ai/ | 10:33:09 | 200 | same | `9282d8899a08b7de` | name, og | held: not attempted in the time box |
| sereact | https://sereact.ai/en | 10:33:09 | 200 | same | `ca03bd8ec8799707` | name, og | held: slogan or marketing only |
| tennibot | https://www.tennibot.com/ | 10:33:09 | 200 | same | `951b99521d009142` | name, og | held: not attempted in the time box |
| cellino | https://cellinobio.com/ | 10:33:09 | 200 | same | `7f644e97697d26e1` | name, og | held: slogan or marketing only |
| flexxbotics | https://flexxbotics.com/ | 10:33:09 | 200 | same | `6d5b6d87742421ce` | name, og | proposed (name) |
| atdev | https://assistivetech.dev/ | 10:33:09 | 200 | same | `cd75bb99dfc868cd` | name, og, twitter | proposed (name) |
| cerulion | https://cerulion.com | 10:33:09 | 200 | https://cerulion.com/ | `1ee6c0941f1a6ce4` | name, og, twitter | held: not attempted in the time box |
| crabi-robotics | https://www.crabi-robotics.com/ | 10:33:09 | 200 | same | `c28760ff62d060ad` | name | proposed (name) |
| haply-robotics | https://www.haply.co/ | 10:33:09 | 200 | same | `fd25327c71b0dc96` | name, og | proposed (name) |
| inndura-therapeutics | https://www.inndura.com/ | 10:33:09 | 200 | same | `ae479504b1a8d782` | name, og, twitter | held: not attempted in the time box |
| cobionix | https://www.cobionix.com/ | 10:33:09 | 200 | same | `8b5468241d9e5faf` | name, og, twitter | held: slogan or marketing only |
| mente | https://www.mentemedical.com/ | 10:33:09 | 200 | same | `e9925993771d8161` | name, og, twitter | held: not attempted in the time box |
| dusty-robotics | https://www.dustyrobotics.com/ | 10:33:09 | 200 | same | `31046bbc07a02bfc` | name, og, twitter | held: not attempted in the time box |
| vectorwave | https://www.vectorwave.com/ | 10:33:09 | 200 | same | `c3c274b1ab9be5ac` | name, og, twitter | held: not attempted in the time box |
| innotech-precision-medicine | https://innotechprecisionmed.com/ | 10:33:09 | 200 | same | `76723a4e8d0d5893` | name, og | held: not attempted in the time box |
| hyperlight | https://hyperlightcorp.com/home | 10:33:09 | 200 | same | `a6b64bd598938843` | name | held: not attempted in the time box |
| quantivly | https://quantivly.com/ | 10:33:09 | 202 | SiteGround CAPTCHA page | `fa82248ea82ad2bb` | none | held: bot check |
| able-innovations | https://www.ableinnovations.com/ | 10:33:09 | 200 | same | `98cfb42a16cb4d1c` | name, og, twitter | proposed (name) |
| revimo | https://www.revimo.care/ | 10:33:10 | 200 | same | `b42b32d6ed5b1f8f` | name, og, twitter | held: not attempted in the time box |
| gelsight | https://www.gelsight.com/ | 10:33:10 | 200 | same | `4680b2185263c85a` | name, og, twitter | held: slogan or marketing only |
| via-separations | https://viaseparations.com/ | 10:33:10 | 202 | SiteGround CAPTCHA page | `f8d4270735eaab48` | none | held: bot check |
| robot-on-rails | https://www.robotonrails.com/ | 10:33:10 | 200 | same | `548e62705b06a1eb` | name, og, twitter | held: not attempted in the time box |
| untill | https://untill.ag/ | 10:33:10 | 202 | SiteGround CAPTCHA page | `cdc18d6d39b902cf` | none | held: bot check |
| whelix | https://whelix.com/ | 10:33:10 | 200 | same | `a7e5e39f75c3702e` | name, og, twitter | held: not attempted in the time box |
| copernic-catalysts | https://coperniccatalysts.com/ | 10:33:10 | 202 | SiteGround CAPTCHA page | `fc391394ae991072` | none | held: bot check |
| palmr | https://palmr.ai/ | 10:33:10 | 200 | same | `7a80c71c12fb76ad` | name, og | held: not attempted in the time box |
| cellarray | https://www.cellarraytech.com/ | 10:33:10 | 200 | same | `d46c1e94e38c416b` | none | held: no usable description tag |
| nabla-bio | https://www.nabla.bio/ | 10:33:10 | 200 | same | `e8a986e91e2f48bc` | none | held: no description tag |
| kytopen | https://www.kytopen.com/ | 10:33:10 | 200 | same | `cfdef3bb1ec16ac2` | name, og, twitter | held: not attempted in the time box |
| isee | https://www.isee.ai/ | 10:33:10 | 200 | same | `c885d340c0eaf370` | name, og, twitter | held: not attempted in the time box |
| limax-biosciences | https://www.limaxbiosciences.com/ | 10:33:10 | 200 | same | `edd18a183bed63ba` | name, og, twitter | proposed (name) |
| kinetic-blocks | https://kineticblocks.com/ | 10:33:10 | 200 | same | `cc5b7711ce437c0c` | name, og, twitter | held: not attempted in the time box |
| teradar | https://teradar.com/ | 10:33:10 | 200 | same | `758a08dfc875b97e` | name, og | proposed (name) |
| code-metal | https://www.codemetal.ai/ | 10:33:10 | 200 | same | `606c5a69baa5ca69` | name, og, twitter | proposed (name) |
| commonwealth-fusion-systems | https://www.cfs.energy/ | 10:33:10 | 200 | same | `587452d10a344dbc` | name, og, twitter | held: slogan or marketing only |
| macrocycle | https://macrocycle.tech/ | 10:33:10 | 200 | same | `367cb170433f0d77` | name, og, twitter | held: slogan or marketing only |
| koi-biotherapeutics | https://www.koibiotherapeutics.com/ | 10:33:10 | 200 | same | `9739ace8acbbcf1b` | name, og, twitter | proposed (name) |
| airanaculus | https://airanaculus.com/ | 10:33:10 | 200 | same | `c1f8f48f2591a0fc` | name, og, twitter | held: slogan or marketing only |
| anthology | https://anthology.bio/ | 10:33:10 | 200 | same | `021b9d61afeb4dad` | none | held: no description tag |
| nanopath | https://nanopath.com/ | 10:33:10 | 200 | same | `bfd3ae618eb4fce6` | name, og, twitter | held: slogan or marketing only |
| peke-labs | https://pekelabs.com/ | 10:33:10 | 200 | same | `eeeba37de3a7a660` | name, og, twitter | held: not attempted in the time box |
| smartdrone | https://smartdrone.com/ | 10:33:10 | 200 | same | `ecfd6ee58068c3ce` | name, og, twitter | proposed (name) |
| aeroshield | https://aeroshield.tech/ | 10:33:10 | 200 | same | `89d8fef26c2b4935` | none | held: no description tag |
| amazon-web-services | https://aws.amazon.com/ | not fetched | | | | | held (amazon.com excluded) |
| dephy | https://dephy.com/ | 10:33:10 | 200 | same | `9e296ba4c9f8f442` | name, og, twitter | held: not attempted in the time box |
| black-i-robotics | https://www.blackirobotics.com/ | 10:33:10 | 202 | SiteGround CAPTCHA page | `c453de9fba65f539` | none | held: bot check |
| aura-intelligent-systems | https://www.auraisystems.com/ | 10:33:10 | 200 | same | `a23fb6873eb402b9` | name | held: not attempted in the time box |
| volta-labs | https://www.voltalabs.com/ | 10:33:10 | 200 | same | `ee633c87732f4c8b` | name, og, twitter | held: not attempted in the time box |
| idx20 | https://idx20.us/ | 10:33:10 | 202 | SiteGround CAPTCHA page | `58f4b5774e41cd2d` | none | held: bot check |
| g5-labs | https://g5labs.ai/ | 10:33:10 | 200 | same | `bbae86419db96d5a` | name, og, twitter | held: not attempted in the time box |
| woho | https://www.woho.us | 10:33:10 | 200 | https://www.woho.us/ | `1acc3c3ddfa055b8` | none | held: no description tag |
| ubiros | https://www.ubiros.com/ | 10:33:10 | 200 | same | `af96cd745fe168b9` | name | held: not attempted in the time box |
| humanoid | https://thehumanoid.ai/ | 10:33:10 | 200 | same | `5166f6df6631718d` | name, og | held: not attempted in the time box |
| foundation-alloy | https://foundationalloy.com/ | 10:33:10 | 200 | same | `a8f6b711613bbe22` | name, og, twitter | held: not attempted in the time box |
