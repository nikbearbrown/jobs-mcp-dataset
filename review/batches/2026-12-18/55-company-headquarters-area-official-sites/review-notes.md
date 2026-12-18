# Review notes: batch 55, company headquarters_area from official sites

Reviewer: independent reviewer, 2026-12-18 (UTC). I did not open the proposer's scratchpad or any other reviewer's folder.

## Summary

**18 accepted, 2 needs_more_evidence.** The quoted wording is on every page, and every page is on the record's own website_url host (Microsoft's is its newsroom subdomain). Each value follows its wording.

**Needs more evidence:**
- **commonwealth-fusion-systems:** the HQ location is clear, but "Devens" is a postal place, not a municipality. That is the same convention question still holding Boston College from batch 02.
- **xyz-robotics:** the page supports Shanghai for the group that runs xyzrobotics.com, but the Dec 17 queue's identity question is open, and the two candidate entities sit in different places.

**Before applying:**
1. **Trim 8 locators that quote a street address:** craniosense, greensight, isee, kraken-robotics, quera, sec-789019, ubiros, woho. This breaks check 6 and the batch's own reuse line ("no street address"). Every `checked_locator` in verdicts.jsonl already has the street replaced by `[street omitted]` and can be used as is.
2. **Synthium:** widen the reuse line of `startup-site-synthium`. Also, the state *is* on the site: its schema.org Organization block says Boston, MA, US. Drop "inferred".
3. **Microsoft:** better to cite https://www.microsoft.com/en-us/about/office-locations, which says "Microsoft’s global headquarters are located … in Redmond, Washington". The cited newsroom page only says "Corporate Address".

No phone numbers, emails or person names are in any proposal or source entry; checked by script.

## 1. Fetching

All fetches were curl GETs with a generic desktop-browser User-Agent, and I didn't need the built-in browser. Redirects were followed manually, and any redirect to a captcha or challenge URL would have been refused; none occurred. No SiteGround bot-check was hit.

Several pages load reCAPTCHA or Turnstile scripts for their contact forms. I only read the page text and touched no form. Files are in `<scratch>/reviewer-55/`.

| Time (UTC) | URL | HTTP |
|---|---|---|
| 07:07:24 | https://www.bridgeappliances.com/contact | 200 |
| 07:07:25 | https://www.cfs.energy/devens-campus/overview/ | 200 |
| 07:07:25 | https://www.craniosense.com/contact | 200 |
| 07:07:26 | https://evoloh.com/about | 200 |
| 07:07:27 | https://www.greensightag.com/about | 200 |
| 07:07:29 | https://thehumanoid.ai/careers/ | 200 |
| 07:07:30 | https://hyperlightcorp.com/company | 200 |
| 07:07:31 | https://www.isee.ai/contact | 200 |
| 07:07:32 | https://www.krakenrobotics.com/contact/ | 200 |
| 07:07:33 | https://luminousrobotics.com/contact | 200 |
| 07:07:34 | https://www.mvprobotics.com/who-we-are | 200 |
| 07:07:35 | https://www.optigon.us/about | 200 |
| 07:07:36 | https://www.quera.com/contact-us | 200 |
| 07:07:37 | https://www.riserobotics.com/company | 200 |
| 07:07:38 | https://news.microsoft.com/facts-about-microsoft/ | 200 |
| 07:07:39 | https://www.synthium.xyz/ | 200 |
| 07:07:40 | https://www.ubiros.com/contact/ | 200 |
| 07:07:41 | https://veir.com/about | 200 |
| 07:07:42 | https://www.woho.us/contact | 200 |
| 07:07:45 | https://www.xyzrobotics.com/contact | 200 |
| 07:08:35 | https://www.xyzrobotics.com/about | 200 |
| 07:08:38 | https://www.xyzrobotics.com/privacy-policy | 200 |
| 07:08:39 | https://www.greensightag.com/contact | 200 |
| 07:08:39 | https://www.greensightag.com/ | 200 |
| 07:08:40 | https://www.greensightag.com/career/career | 200 |
| 07:08:41 | https://www.synthium.xyz/team | 200 |
| 07:08:42 | https://www.synthium.xyz/careers | 200 |
| 07:08:43 | https://luminousrobotics.com/careers | 200 |
| 07:08:44 | https://www.quera.com/about | 200 |
| 07:08:48 | https://www.microsoft.com/en-us/contact | 404 |
| 07:08:50 | https://www.microsoft.com/en-us/about/office-locations | 200 |
| 07:08:51 | https://thehumanoid.ai/ | 200 |
| 07:08:52 | https://www.cfs.energy/ | 200 |
| 07:10:49 | https://www.boston.gov/neighborhood/charlestown | 200 |

I also fetched, just before the page fetches (exact time not logged), the startup directory the company records come from: `raw.githubusercontent.com/nikbearbrown/startup-jobs/10277b8…/data/companies.json`, pinned at the same commit as source `startup-jobs-pinned-directory`.

## 2. Per-line checks

**Locators:** every quoted phrase was found on the cited page. The only differences are line breaks and spacing; `checked_locator` has the exact text. The street-address problem is in the last column.

**Target state:** every target is null and `not_researched` at HEAD e31dd31, re-checked at 292e1ee. Since the base commit 55fe52a, the only company record that changed is form-energy, which is not in this batch.

**Sources:**
- None of the 19 new IDs or URLs is registered.
- Synthium's URL resolves to existing `startup-site-synthium`. The same URL is also registered as `startup-route-synthium-1`. That duplicate predates this batch; cite `startup-site-synthium`.
- `official_organization_page` fits all of them.

| Record | Verdict | Value | Street in proposed locator? |
|---|---|---|---|
| bridge-appliances | accepted | Portsmouth, New Hampshire, US | no |
| commonwealth-fusion-systems | needs_more_evidence | (Devens, Massachusetts, US) | no |
| craniosense | accepted | Bedford, Massachusetts, US | **yes, trim** |
| evoloh | accepted | Santa Clara, California, US | no |
| greensight | accepted | Boston, Massachusetts, US | **yes, trim** |
| humanoid | accepted | London, England, GB | no |
| hyperlight | accepted | Cambridge, Massachusetts, US | no |
| isee | accepted | Cambridge, Massachusetts, US | **yes, trim** |
| kraken-robotics | accepted | Mount Pearl, Newfoundland and Labrador, CA | **yes, trim** |
| luminous | accepted | Boston, Massachusetts, US | no |
| mvp-robotics | accepted | Bradford, Vermont, US | no |
| optigon | accepted | Somerville, Massachusetts, US | no |
| quera | accepted | Boston, Massachusetts, US | **yes, trim** |
| rise-robotics | accepted | Somerville, Massachusetts, US | no |
| sec-789019 | accepted | Redmond, Washington, US | **yes, trim** |
| synthium | accepted | Boston, Massachusetts, US | no |
| ubiros | accepted | Framingham, Massachusetts, US | **yes, trim** |
| veir | accepted | Woburn, Massachusetts, US | no |
| woho | accepted | Cambridge, Massachusetts, US | **yes, trim** |
| xyz-robotics | needs_more_evidence | (Shanghai, Shanghai, CN) | no |

**Agreement with batch 48's Form D holds:**
- Kraken: the 2018 Form D said St. John's, NL; the site now says Mount Pearl, NL (same province, adjacent city).
- VEIR: Woburn in both (2023 Form D).
- Microsoft: Redmond in both (2020 Form D).
- CFS: the 2021 Form D said Cambridge; the site now says Devens.

The current sites update or confirm the stale filings.

## 3. The 8 ambiguity notes

- **bridge-appliances and ubiros ("Main Office"): accept.** "Main office" means principal office, which is what headquarters means.
  - Bridge's only other site is a "Test Kitchen", and its footer gives Portsmouth, NH as the company address.
  - Ubiros lists a single office, captioned "Main office location".
  - Requiring the literal word "headquarters" would reject the clearest statement each company makes.
- **CFS ("corporate offices", Devens): the HQ location is fine; the city value waits on a convention.**
  - The campus page says the Devens campus includes "CFS corporate offices", and the site footer gives the company address as Devens, MA 01434. Devens is current HQ wording, and it supersedes the 2021 Cambridge Form D.
  - But Devens is a USPS place name and regional enterprise zone, not a municipality. That is exactly the batch 02 Boston College / Chestnut Hill question, and Boston College is still `not_researched` at HEAD because the convention is undecided. I relied on the proposer's note and your brief that Devens lies in Ayer, Harvard and Shirley, and did not map which town the street address is in.
  - If the maintainer picks **postal city**, accept the line as is. If **municipality**, it needs the town from a parcel or municipal source.
  - Decide both lines together.
- **GreenSight (Boston vs Charlestown): accept Boston.**
  - The about and contact pages say Boston, MA; the careers page says "Charlestown, MA (HQ)".
  - Charlestown is a City of Boston neighborhood (boston.gov/neighborhood/charlestown). As with Roslindale in batch 53, both readings give Boston.
  - The contact page's ZIP 02120 is almost certainly a typo for 02129 and does not affect the city.
- **Humanoid (London, "England" derived): accept.**
  - The page says "London (HQ)", and its job listings say "UK, London". London, UK lies entirely within England (ISO 3166-2 GB-ENG), so the derivation is safe. Keep the ambiguity note.
  - This and Kraken are the dataset's first non-US headquarters_area values, so they set the convention: region as the full subdivision name, as with US states. That means "England", "Newfoundland and Labrador" and "Shanghai".
- **Synthium (no state): resolved on the site itself.** The page's schema.org Organization JSON-LD (`id="ld-org-website"`) gives `"legalName":"Synthium Inc."` and `"address":{"addressLocality":"Boston","addressRegion":"MA","addressCountry":"US"}`.
  - Add that to the locator and replace the ambiguity note.
  - Widen the reuse line of `startup-site-synthium`, currently "Company operating name and public homepage URL only; no source prose." Suggested: "Company operating name, public homepage URL, and headquarters city, state and country (footer and schema.org address); no source prose."
- **Microsoft ("Corporate Address"): accept the value; switch to the better page.**
  - https://www.microsoft.com/en-us/about/office-locations is on microsoft.com, the record's website_url host. It has the heading "Our headquarters" and says "Microsoft’s global headquarters are located on 500 acres in Redmond, Washington …". The URL is not registered.
  - Suggested source entry, keeping the batch's ID: `org-page-sec-789019-hq` → title "Microsoft: office locations (About Microsoft)", url `https://www.microsoft.com/en-us/about/office-locations`, `official_organization_page`, with the batch's reuse line.
  - Suggested locator: `"Our headquarters": "Microsoft’s global headquarters are located on 500 acres in Redmond, Washington"`.
  - The newsroom page can stay as a second piece of evidence if wanted. Either way, its locator must drop the street.
- **XYZ Robotics ("China Headquarters"): needs_more_evidence, for identity, not wording.**
  - **The site supports Shanghai as HQ of the group behind it.** Its about page says "2018 Headquartered in Shanghai". Its privacy policy names the operator as "XYZ Robotics China Inc., and its subsidiaries and affiliates". "China Headquarters" is the only HQ-labelled location; the US site (Suwanee, GA) and the others are "Office".
  - **The record's entity is undecided.** The Dec 17 queue (`review/to-review/2026-12-17/README.md`) puts XYZ Robotics under "Resolve identity and jurisdiction first … A parent, subsidiary, or foreign entity is not interchangeable". Its two legal-name candidates are "XYZ ROBOTICS INC." (MA registry entity 001326207) and "XYZ Robotics China Inc.".
  - The record came in through the Boston startup directory as a "directory-reported resident affiliation; physical office unverified" in Boston, and the site lists no Boston office.
  - **The two candidates sit in different places**, so this field depends on the identity decision:
    - If the record is the group operating xyzrobotics.com, accept the line as is.
    - If it is the MA corporation, Shanghai is not that entity's office. Its principal office would come from the MA registry, a search form I did not use.

## 4. Identity checks for GreenSight and QuEra

Both records' website_url is the cited site, so the record and the site are the same operating company.

The Dec 17 queue's questions are about legal-name spelling or entity, and both candidate names belong to the same company at the same HQ:
- GreenSight: "GreenSight Agronomics, Inc." (2017 Form D) vs "GREENSIGHT INC." (2023 SBIR). The site footer says "© 2026 GreenSight Inc.".
- QuEra: "QUERA COMPUTING INCORPORATED" (MA registry) vs "QuEra Computing, Inc." (contact page).

So headquarters_area can be applied now. The legal_name question stays in the queue.

## 5. Other notes

- **Evoloh:** the startup directory lists Lowell, MA, but the site calls Lowell its "Manufacturing center" and Santa Clara its "Headquarters". The HQ value is right.
- **WoHo:** the footer reads "© 2022 by WoHo Systems, Inc.", so the site may not have been updated since 2022. It is still the company's live statement, so accepted, but it is the line most likely to go stale.
- **ID prefix:** `org-page-*-hq` follows the `org-page-` prefix now used by batches 53 and 56.

## 6. Files written

- `review/batches/2026-12-18/55-company-headquarters-area-official-sites/verdicts.jsonl`: 20 lines in proposal order.
- `review/batches/2026-12-18/55-company-headquarters-area-official-sites/review-notes.md`: this file.

I changed no records, sources, receipts, scripts or git state. I did not review the 159 held lines in held.json, beyond noting the hold categories.
