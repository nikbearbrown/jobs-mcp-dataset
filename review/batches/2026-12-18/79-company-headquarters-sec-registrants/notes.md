# Batch 79: company headquarters_area for SEC registrants (proposer notes)

Proposer log, 2026-12-18 (UTC). 30 targets: the SEC-registrant records held in batch 55 only because they had no website. **16 proposed, 14 held.** No records, sources.json or git state touched. sec.gov not fetched.

## Method

- **curl:** one GET per URL with a generic desktop-browser User-Agent and no contact details in any header, redirects followed (max 5), about one request a second. HTML saved in the proposer scratch folder with its sha256 (first 16 hex chars in each proposal's `release_or_version`).
- **Wikidata:** one SPARQL query for P159 of the 30 QIDs, used only to know what to look for. Where it disagrees with the company page (BioMarin, Palantir, Teladoc, Zscaler) the line's ambiguity says so; it is never the cited evidence.
- **Built-in browser:** only after curl got a plain refusal (403 Akamai "Access Denied", 400, or 406 with an empty body). One new tab of my own; the `seed` tab was not touched; read only, no clicks, logins, forms or cookie answers; a script read the page text, title, final URL and checked for challenge text. Tab closed at the end. **9 page reads.**
- **Bot checks:** wherever curl got a Cloudflare "Just a moment" / "Attention Required" page I stopped reading for that record and held it (Alphabet, Cadence, Qualcomm, Zebra, NVIDIA, Oracle, HubSpot, Cloudflare). None of these pages was opened in the browser.

## curl fetches

| Time (UTC) | URL | HTTP | Landed on (if different) |
|---|---|---|---|
| 09:50:10 | https://www.nvidia.com/en-us/about-nvidia/ | 200 |  |
| 09:50:11 | https://www.nvidia.com/en-us/contact/ | 200 |  |
| 09:50:12 | https://www.biomarin.com/contact-us/ | 200 |  |
| 09:50:13 | https://www.biomarin.com/about/ | 404 |  |
| 09:50:15 | https://www.manh.com/contact-us | 200 |  |
| 09:50:16 | https://www.manh.com/our-company | 404 |  |
| 09:50:18 | https://www.salesforce.com/company/contact-us/ | 200 | https://www.salesforce.com/company/contact-us/?bc=OTH |
| 09:50:19 | https://www.salesforce.com/company/about-us/ | 200 | https://www.salesforce.com/company/our-story/?bc=OTH |
| 09:50:20 | https://www.palantir.com/contact/ | 200 |  |
| 09:50:21 | https://www.palantir.com/about/ | 200 |  |
| 09:50:22 | https://about.meta.com/company-info/ | 400 |  |
| 09:50:23 | https://www.paloaltonetworks.com/company/contact-us | 200 | https://www.paloaltonetworks.com/company/contact-support |
| 09:50:24 | https://www.paloaltonetworks.com/about-us | 200 |  |
| 09:50:25 | https://www.veeva.com/contact-us/ | 200 |  |
| 09:50:26 | https://www.veeva.com/about/ | 200 | https://www.veeva.com/media/about-77-of-clinical-research-execs-expect-to-run-decentralized-trials-in-next-12-months/ |
| 09:50:27 | https://www.hubspot.com/company/contact | 200 |  |
| 09:50:29 | https://www.hubspot.com/our-story | 200 |  |
| 09:50:30 | https://www.mongodb.com/company | 200 |  |
| 09:50:31 | https://www.mongodb.com/company/contact | 200 |  |
| 09:50:33 | https://www.cloudflare.com/about-overview/ | 200 |  |
| 09:50:34 | https://www.cloudflare.com/contact/ | 403 | https://www.cloudflare.com/plans/enterprise/contact/ |
| 09:50:34 | https://www.teladochealth.com/about | 200 |  |
| 09:50:35 | https://www.teladochealth.com/contact | 200 |  |
| 09:50:36 | https://www.fastly.com/about | 200 | https://www.fastly.com/products |
| 09:50:37 | https://www.fastly.com/contact | 200 | https://www.fastly.com/contact-us |
| 09:51:43 | https://www.biomarin.com/contact-us/locations/ | 200 |  |
| 09:51:44 | https://www.biomarin.com/company/ | 200 |  |
| 09:51:46 | https://www.mongodb.com/company/office-locations | 000 |  |
| 09:52:12 | https://www.hubspot.com/newsroom | 200 |  |
| 09:52:13 | https://www.manh.com/about-us | 200 |  |
| 09:52:14 | https://www.manh.com/contact-us/offices | 404 |  |
| 09:52:15 | https://www.salesforce.com/company/locations/ | 200 | https://www.salesforce.com/company/locations/?bc=OTH |
| 09:52:16 | https://www.salesforce.com/company/salesforce-tower/ | 404 | https://www.salesforce.com/company/salesforce-tower/?bc=OTH |
| 09:52:18 | https://investor.nvidia.com/ir-resources/contact-ir/default.aspx | 403 |  |
| 09:52:19 | https://www.nvidia.com/en-us/about-nvidia/careers/ | 200 |  |
| 09:52:20 | https://www.paloaltonetworks.com/company/locations | 200 | https://www.paloaltonetworks.com/about-us/locations |
| 09:52:21 | https://www.paloaltonetworks.com/company/contact-sales | 200 |  |
| 09:52:22 | https://www.crowdstrike.com/en-us/about-us/ | 200 |  |
| 09:52:23 | https://www.crowdstrike.com/en-us/contact-us/ | 200 |  |
| 09:52:24 | https://www.datadoghq.com/about/contact/ | 200 |  |
| 09:52:25 | https://www.datadoghq.com/about/offices/ | 404 |  |
| 09:52:26 | https://www.zscaler.com/company/contact | 200 |  |
| 09:52:27 | https://www.zscaler.com/company/about-zscaler | 200 |  |
| 09:52:28 | https://www.broadcom.com/company/contact | 200 |  |
| 09:52:29 | https://www.broadcom.com/company/about-us | 200 |  |
| 09:52:29 | https://www.uipath.com/company/contact-us | 200 |  |
| 09:52:30 | https://www.uipath.com/company/about-us | 200 | https://www.uipath.com/about-us |
| 09:52:31 | https://www.amd.com/en/corporate/contact.html | 404 |  |
| 09:52:33 | https://www.amd.com/en/corporate.html | 200 |  |
| 09:52:34 | https://www.ibm.com/contact | 200 | https://www.ibm.com/contact/global |
| 09:52:35 | https://www.qualcomm.com/company/contact | 404 |  |
| 09:52:36 | https://www.qualcomm.com/company/about | 200 | https://www.qualcomm.com/company |
| 09:52:37 | https://www.zebra.com/us/en/about-zebra/contact-zebra.html | 200 |  |
| 09:52:38 | https://www.zebra.com/us/en/about-zebra.html | 200 |  |
| 09:52:39 | https://www.teradyne.com/contact-us/ | 200 | https://www.teradyne.com/company/contact-teradyne/ |
| 09:52:41 | https://www.teradyne.com/about-us/ | 200 | https://www.teradyne.com/company/about-us/ |
| 09:53:29 | https://www.amd.com/en/corporate/contacts.html | 200 |  |
| 09:53:30 | https://www.manh.com/contact-us/office-locations | 200 |  |
| 09:53:31 | https://ir.hubspot.com/ | 403 |  |
| 09:53:32 | https://ir.uipath.com/ | 200 |  |
| 09:53:33 | https://ir.crowdstrike.com/ | 403 |  |
| 09:53:34 | https://investors.broadcom.com/ | 403 |  |
| 09:53:35 | https://www.zebra.com/us/en/about-zebra/company-information/locations.html | 404 |  |
| 09:53:36 | https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/ | 200 |  |
| 09:53:38 | https://www.ibm.com/contact/us/en | 200 | https://www.ibm.com/contact/global |
| 09:53:39 | https://www.meta.com/about/ | 400 |  |
| 09:54:06 | https://ir.tesla.com/ | 403 |  |
| 09:54:07 | https://www.oracle.com/corporate/contact/ | 200 |  |
| 09:54:08 | https://www.adobe.com/about-adobe/contact.html | 403 |  |
| 09:54:09 | https://www.cadence.com/en_US/home/company/contact-us.html | 403 |  |
| 09:54:10 | https://www.rockwellautomation.com/en-us/company/about-us.html | 403 |  |
| 09:54:11 | https://www.arista.com/en/company/contact-us | 406 |  |
| 09:54:12 | https://abc.xyz/investor/ | 403 |  |
| 09:54:13 | https://about.meta.com/ | 400 |  |
| 09:54:14 | https://ir.amd.com/ | 200 |  |
| 09:54:15 | https://www.manh.com/about-us/newsroom/press-releases | 200 |  |
| 09:54:41 | https://www.oracle.com/corporate/ | 200 |  |
| 09:54:42 | https://www.oracle.com/corporate/locations/ | 404 |  |
| 09:54:43 | https://www.nvidia.com/en-us/about-nvidia/headquarters/ | 404 |  |
| 09:54:44 | https://www.qualcomm.com/company/locations | 200 | https://www.qualcomm.com/company#locations |
| 09:54:46 | https://investor.qualcomm.com/ | 403 |  |
| 09:54:47 | https://www.zebra.com/us/en/about-zebra/company-information.html | 200 | https://www.zebra.com/us/en/about-zebra.html |
| 09:54:48 | https://investors.zebra.com/ | 403 |  |
| 09:54:48 | https://www.mongodb.com/company/office-locations | 000 |  |
| 09:55:22 | https://www.mongodb.com/company/office-locations | 200 |  |
| 09:55:59 | https://www.oracle.com/corporate/contact/global.html | 200 |  |
| 09:56:00 | https://investor.oracle.com/ | 403 |  |
| 09:56:01 | https://www.oracle.com/news/ | 200 |  |
| 09:56:11 | https://www.oracle.com/news/announcement/oracle-celebrates-groundbreaking-on-future-global-headquarters-in-nashville-2026-11-10/ | 200 |  |
| 09:56:32 | https://www.tesla.com/giga-texas | 403 |  |
| 09:57:24 | https://www.rockwellautomation.com/en-us/company/about-us/contact-us.html | 403 |  |

HTTP 000 = no response within 25 s; the third MongoDB attempt used HTTP/1.1 and succeeded.

Refusal types seen: Akamai "Access Denied" (ir.tesla.com, tesla.com/giga-texas, adobe.com, rockwellautomation.com, ir.crowdstrike.com, investors.broadcom.com); Cloudflare "Just a moment" (abc.xyz, cadence.com, investor.nvidia.com, investor.qualcomm.com, investors.zebra.com, investor.oracle.com, cloudflare.com/plans/enterprise/contact/); Cloudflare "Attention Required … blocked" (ir.hubspot.com); Meta "Sorry, something went wrong" with HTTP 400; Arista 406 with an empty body.

Also one Wikidata SPARQL query (query.wikidata.org, HTTP 200) for P159 leads.

## Built-in browser reads

| Time (UTC) | Requested | Landed on | Result |
|---|---|---|---|
| 09:56:23 | https://ir.tesla.com/ | https://ir.tesla.com/#quarterly-disclosure | no HQ wording; reCAPTCHA site key in a script only, no challenge shown |
| 09:56:48 | https://www.tesla.com/giga-texas | same | "Austin, Texas" / "Join Us at Our Global Headquarters" (proposed) |
| 09:57:04 | https://www.rockwellautomation.com/en-us/company/about-us.html | same | HQ only in an image alt text, no state (held) |
| 09:57:39 | https://www.rockwellautomation.com/en-us/company/about-us/contact-us.html | same | no HQ wording (held) |
| 09:57:50 | https://www.adobe.com/about-adobe/contact.html | same | "Corporate headquarters:" … San Jose, CA (proposed) |
| 09:57:59 | https://www.arista.com/en/company/contact-us | same | "Corporate Headquarters" … Santa Clara, CA (proposed); HubSpot form reCAPTCHA CSS only |
| 09:58:19 | https://about.meta.com/company-info/ | https://www.meta.com/about/company-info/?utm_source=about.meta.com&utm_medium=redirect | no HQ wording (held) |
| 09:58:34 | https://ir.crowdstrike.com/ | same | no HQ wording (held) |
| 09:58:44 | https://investors.broadcom.com/ | same | no HQ wording (held) |

No page showed a CAPTCHA, "verify you are human" or other challenge in its visible text.

## Judgment calls for the reviewer

1. **Cloudflare (sec-1477333) is held only because of the bot-check rule.** `/about-overview/` (200, read first) shows "San Francisco (HQ)" with a San Francisco, CA address. The next request hit a challenge on another page. If a challenge on a different page does not taint evidence already read, this can be proposed.
2. **HubSpot (sec-1404655) is held as a site conflict.** The contact page says Global Headquarters Cambridge, MA. The our-story page says Global Headquarters Boston, MA.
3. **Palantir (sec-1321655): Aventura, Florida.** The wording is in the contact page's embedded content data, drawn by script, not in the static text. Search the raw HTML for "Aventura (Headquarters)". Wikidata says Miami.
4. **AMD (sec-2488) rests on schema.org Corporation address data only** (ir.amd.com, Santa Clara, CA). No page I read uses the word headquarters.
5. **Tesla (sec-1318605): the evidence is the Gigafactory Texas page's heading** "Join Us at Our Global Headquarters" under "Austin, Texas". I did not check whether the site is inside Austin city limits.
6. **"New York" city.** MongoDB, Teladoc, Datadog and UiPath use city "New York", region "New York", as batch 58 did.
7. **Subdomain pages:** ir.uipath.com and ir.amd.com are investor-relations subdomains of the records' website hosts, like news.microsoft.com in batch 55.
8. **IBM is held on the postal-place convention** (Armonk) and because the page only says "Corporate address".
9. **Oracle is held** because its headquarters is moving: the newsroom says "future global headquarters" in Nashville.

## Sources

16 new `org-page-<record_id>-<slug>` entries in new-sources.json. None of the 16 URLs, after normalising trailing slashes, is in dataset/sources.json or in any other batch folder under review/, so reused-sources.json is `{}`. Each URL is cited by one record only.

`base_commit` is 05df0580c3f3cd308daec416edbd0f322c4fd5eb, HEAD when the files were written. HEAD moved twice during the batch (5a18526 → 853e1ce → 05df058). At 05df058 all 16 proposed targets had headquarters_area all-null with empty evidence. `python3 scripts/check_proposals.py` passed: 16 lines.
