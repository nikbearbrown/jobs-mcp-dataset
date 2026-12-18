# Notes: batch 86b, company `description` (own-site meta descriptions, pass 2)

Proposer's fetch log, 2026-12-18. Base commit `265d6642a136ac72c80a126dbba0786c6f259cce`. This batch covers the 46 records that batch 86 held as "not attempted in the time box". It changed no records, sources, scripts or git state.

## Result

- **Proposed:** 37. Each value is one plain sentence starting with "A" or "An", 7 to 23 words long, saying what the company makes or does.
- **Held:** 9, each with a reason in `held.json`:
  - **Marketing or slogan only:** rstream, algorized, robigo, dawn-industries, palmr.
  - **Not a description of the company:** phagepro (describes the team's commitments), cerulion (a usage example), kinetic-blocks (wordplay and a call to action).
  - **Too thin:** cor-platform (a four-word og phrase).
- **Sources.**
  - Each proposal cites the record's registered `startup-site-<id>` source, and its URL matches the record's `website_url`. `reused-sources.json` lists all 37; `new-sources.json` is empty.
  - No URL is cited for two records.
  - These reuse lines need the same widening as batch 86. Three values use og:description, so their lines should say "(page og:description tag)": synthium, dephy and pison-technology.

## Method

The method is the same as batch 86:
- **Fetch.** One `curl` request per site root, 10 in parallel, at 10:38:28 to 10:38:29 UTC on 2026-12-18:
  - a generic desktop Chrome User-Agent
  - `Accept` and `Accept-Language: en-US` headers
  - `--compressed`, following redirects
  - No header carried contact details, and the browser was not used.
  - All 46 returned HTTP 200 at their own URL, and none was a challenge page.
- **Tags.**
  - 34 values use `name="description"`.
  - 3 use `og:description`:
    - synthium: the og tag is the plain form, without the name tag's comparison with another company.
    - dephy: the og tag avoids the name tag's "world's first" claim.
    - pison-technology: og is the only tag.
- **Writing.** Marketing words and unverifiable figures are dropped, including:
  - launch time, savings and percentage figures
  - warranty and trial terms
  - "best", "breakthrough", "revolutionizing", "cutting-edge" and "airport-grade"
- **Copying check.** No value shares a run of more than 4 words with its tag (lowercased, punctuation and hyphens removed, "&" read as "and"). The 4-word runs are subject terms or plain connectors, for example:
  - "hardware in the loop"
  - "integrated sensing and communications"
  - "ceiling or hoyer lifts"
  - "launches from its dock"
- **Field state.** At the base commit, all 37 proposed records have a null description, status `not_researched`, and a `website_url` equal to the fetched URL.
- **Shape.** `scripts/check_proposals.py` passes: "37 candidate lines pass format checks".
- **No tag text in this folder.** No tag text is copied into any file here.

## For the reviewer

1. **Thin values.** These rest on short or mostly promotional tags:
   - humanoid: builds humanoid robots meant for daily life.
   - magnendo: robotic technologies for neurovascular care.
   - inndura-therapeutics: engineered polytypic cell therapies.
   - innotech-precision-medicine: a diagnostics platform that needs minimal equipment.
   - Reject any of them you judge to be a slogan.
2. **Truncated or run-on tags.** Each of these values uses only the complete opening sentences:
   - revimo and nexterity: the tags are cut off near their ends.
   - pison-technology: the og tag runs on into page text.
3. **Renderings to check.**
   - volta-labs: "For sequencing" restates the tag's short-read and long-read wording.
   - mente: "Operating rooms" restates "OR".
   - logicboots: "Railway and metro transport" restates "transport (railways & metro)".

## Fetch log

All times are UTC on 2026-12-18. "name", "og" and "twitter" stand for non-empty `name="description"`, `og:description` and `twitter:description` tags.

| Record | URL fetched | Time | HTTP | Final URL | html sha256 | Tags present | Outcome |
|---|---|---|---|---|---|---|---|
| algorized | https://www.algorized.com/ | 10:38:28 | 200 | same | `40eca7457ad66bd4` | name, og, twitter | held |
| pison-technology | https://pison.com/ | 10:38:28 | 200 | same | `64259012ea0f3ccb` | og | proposed (og) |
| rstream | https://www.rstreamrecycling.com/ | 10:38:28 | 200 | same | `45a2b970a138a6ad` | name, og, twitter | held |
| brecourt-solutions | https://brecourtsolutions.com/ | 10:38:28 | 200 | same | `d02e34b05b2bdaf1` | name, og, twitter | proposed (name) |
| phagepro | https://www.phageproinc.com/ | 10:38:28 | 200 | same | `767711c530b25f89` | name, og, twitter | held |
| bridge-appliances | https://www.bridgeappliances.com/ | 10:38:28 | 200 | same | `83a2678eacf8ab43` | name, og, twitter | proposed (name) |
| synthium | https://www.synthium.xyz/ | 10:38:28 | 200 | same | `783499eb06c2e7d2` | name, og, twitter | proposed (og) |
| magnendo | https://www.magnendo.com/ | 10:38:28 | 200 | same | `535b9eccf4f9dcde` | name, og, twitter | proposed (name) |
| foray-bioscience | https://foraybio.com/ | 10:38:28 | 200 | same | `8f16d15aad89d621` | name, og, twitter | proposed (name) |
| logicboots | https://logicboots.com | 10:38:28 | 200 | https://logicboots.com/ | `f77d5484e8285f38` | name | proposed (name) |
| cor-platform | https://www.corp-ldig.com/home | 10:38:28 | 200 | same | `79bf964e5830aecc` | og | held |
| dawn-industries | https://www.dawnxr.com/ | 10:38:28 | 200 | same | `4d85faa1576ced4f` | name | held |
| maglev-aero | https://maglevaero.com/ | 10:38:28 | 200 | same | `77fedfdaea62117e` | name | proposed (name) |
| onyx | https://www.onyxresearch.ai/ | 10:38:28 | 200 | same | `2283c6b3a5da3698` | name, og, twitter | proposed (name) |
| greensight | https://www.greensightag.com/ | 10:38:28 | 200 | same | `4ed2d92e77c1e4ab` | name, og, twitter | proposed (name) |
| rhoman-aerospace | https://www.rhoman.aero/ | 10:38:28 | 200 | same | `d80ec7ca5b3bac12` | name, og, twitter | proposed (name) |
| nexterity | https://www.nexterity.tech/ | 10:38:28 | 200 | same | `ead589e78b634fce` | name, og, twitter | proposed (name) |
| prosperous-robotics | https://prosperousrobotics.com/ | 10:38:28 | 200 | same | `cf85eaedf68fec02` | name, og | proposed (name) |
| cambridge-terahertz | https://www.thzcorp.com/ | 10:38:28 | 200 | same | `5106d6bfce62bd68` | name, og | proposed (name) |
| gaia-ai | https://www.gaia-ai.eco/ | 10:38:28 | 200 | same | `bf9bff0369162600` | name, og, twitter | proposed (name) |
| robigo | https://www.robigo.bio/ | 10:38:28 | 200 | same | `4f0c5300b00eee78` | name, og, twitter | held |
| activ-surgical | https://www.activsurgical.com/ | 10:38:28 | 200 | same | `429e378d8191859c` | name, og | proposed (name) |
| realtime-robotics | https://rtr.ai/ | 10:38:28 | 200 | same | `9282d8899a08b7de` | name, og | proposed (name) |
| tennibot | https://www.tennibot.com/ | 10:38:28 | 200 | same | `951b99521d009142` | name, og | proposed (name) |
| cerulion | https://cerulion.com | 10:38:28 | 200 | https://cerulion.com/ | `1ee6c0941f1a6ce4` | name, og, twitter | held |
| inndura-therapeutics | https://www.inndura.com/ | 10:38:29 | 200 | same | `ae479504b1a8d782` | name, og, twitter | proposed (name) |
| mente | https://www.mentemedical.com/ | 10:38:29 | 200 | same | `e9925993771d8161` | name, og, twitter | proposed (name) |
| dusty-robotics | https://www.dustyrobotics.com/ | 10:38:29 | 200 | same | `31046bbc07a02bfc` | name, og, twitter | proposed (name) |
| vectorwave | https://www.vectorwave.com/ | 10:38:29 | 200 | same | `c3c274b1ab9be5ac` | name, og, twitter | proposed (name) |
| innotech-precision-medicine | https://innotechprecisionmed.com/ | 10:38:29 | 200 | same | `1f8745e702c672d0` | name, og | proposed (name) |
| hyperlight | https://hyperlightcorp.com/home | 10:38:29 | 200 | same | `a6b64bd598938843` | name | proposed (name) |
| revimo | https://www.revimo.care/ | 10:38:29 | 200 | same | `b42b32d6ed5b1f8f` | name, og, twitter | proposed (name) |
| robot-on-rails | https://www.robotonrails.com/ | 10:38:29 | 200 | same | `548e62705b06a1eb` | name, og, twitter | proposed (name) |
| whelix | https://whelix.com/ | 10:38:29 | 200 | same | `a7e5e39f75c3702e` | name, og, twitter | proposed (name) |
| palmr | https://palmr.ai/ | 10:38:29 | 200 | same | `7a80c71c12fb76ad` | name, og | held |
| kytopen | https://www.kytopen.com/ | 10:38:29 | 200 | same | `cfdef3bb1ec16ac2` | name, og, twitter | proposed (name) |
| isee | https://www.isee.ai/ | 10:38:29 | 200 | same | `c885d340c0eaf370` | name, og, twitter | proposed (name) |
| kinetic-blocks | https://kineticblocks.com/ | 10:38:29 | 200 | same | `cc5b7711ce437c0c` | name, og, twitter | held |
| peke-labs | https://pekelabs.com/ | 10:38:29 | 200 | same | `c6b3368ddff0edb1` | name, og, twitter | proposed (name) |
| dephy | https://dephy.com/ | 10:38:29 | 200 | same | `d5a31fedae1846e4` | name, og, twitter | proposed (og) |
| aura-intelligent-systems | https://www.auraisystems.com/ | 10:38:29 | 200 | same | `a23fb6873eb402b9` | name | proposed (name) |
| volta-labs | https://www.voltalabs.com/ | 10:38:29 | 200 | same | `ee633c87732f4c8b` | name, og, twitter | proposed (name) |
| g5-labs | https://g5labs.ai/ | 10:38:29 | 200 | same | `bbae86419db96d5a` | name, og, twitter | proposed (name) |
| ubiros | https://www.ubiros.com/ | 10:38:29 | 200 | same | `af96cd745fe168b9` | name | proposed (name) |
| humanoid | https://thehumanoid.ai/ | 10:38:29 | 200 | same | `5166f6df6631718d` | name, og | proposed (name) |
| foundation-alloy | https://foundationalloy.com/ | 10:38:29 | 200 | same | `a8f6b711613bbe22` | name, og, twitter | proposed (name) |
