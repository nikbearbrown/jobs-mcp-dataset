# Batch 81: company `legal_name` from the company's own site (SEC registrants)

Proposer notes, 2026-12-18. All times UTC. Scratch folder: `<scratch>/legalname81/` (downloads in `dl/`, parsed text in `txt/`, scripts in `bin/`, raw log `fetchlog.tsv`, cross-check table `crosscheck.json`).

## Result

- Targets: 34 company records with `organization_id` `sec-<CIK>`, a populated `website_url`, and `value_status.legal_name` = `not_researched` (listed from `dataset/records/organizations/companies/*/record.json`; each has `legal_name.value` null).
- Proposed: 30 (`proposals.jsonl`; `scripts/check_proposals.py` passes: "30 candidate lines pass format checks").
- Held: 4 (`held.json`): Cadence (sec-813672) and Alphabet (sec-1652044), Cloudflare "Just a moment..." challenge in the curl response (stop rule; see judgment call 0); Meta (sec-1326801), no own-host formal statement that clearly names the registrant; CrowdStrike (sec-1535527), the formal statements name the subsidiary CrowdStrike, Inc.
- New sources: 30 (`new-sources.json`), one per proposal, one URL per record. Reused sources: none (`reused-sources.json` is `{}`): no cited URL is in `dataset/sources.json` after normalising trailing slashes (the only registered URLs on these hosts are the homepages `org-site-sec-*`, Microsoft's investor and office-locations pages and Microsoft Learn pages). I also checked the uncommitted batch 79 `new-sources.json`: no overlap.
- `base_commit`: `aee2e8873d7e480f6311a08734a78075de75b688`, HEAD when the file was written. HEAD moved twice while I worked (05df058 → 7106b3d → aee2e88; other agents' commits). The generator re-checked at write time that every target record still has `legal_name.value` null and `not_researched`.

## How I fetched

- curl with a generic desktop Chrome User-Agent, `Accept`/`Accept-Language: en-US` headers, `--compressed`, following redirects; no contact details in any header. MongoDB and ServiceNow were retried over HTTP/1.1 after HTTP/2 errors or timeouts.
- HTML was parsed to text with a stdlib parser (`bin/text.py`, script/style dropped). Every curl locator quote was checked as an exact substring of that text after collapsing whitespace (`bin/verify.py`); all 21 curl-based proposals pass (22 quotes) (UiPath's second quote checked up to "[street omitted]"). Palantir's quote was checked against the raw HTML (see judgment call 5).
- sec.gov was not fetched. **Two curl responses were Cloudflare "Just a moment..." challenge pages: https://abc.xyz/ and https://www.cadence.com/ (both HTTP 403).** I found this only afterwards, when scanning every saved body for challenge text; see judgment call 0. No other saved body is a challenge page: Broadcom, Qualcomm and Synopsys pages contain Cloudflare's passive `/cdn-cgi/challenge-platform/scripts/jsd/main.js` tag inside normal content (no challenge shown), Meta's HTTP 400 body is an "Error | Meta" page, Oracle's 403 body is "Technical Difficulties", and Rockwell, Tesla, Intel and Adobe 403 bodies are Akamai-style "Access Denied". No browser read showed a challenge (each read tested the page text for those phrases).
- The value always follows the company's own formal statement (terms, privacy notice/statement, legal notice). No copyright line was used as the value source; copyright lines are mentioned only as context.

## Browser reads

Built-in browser, one tab of my own (`tab-6`), opened with `preview_start` and closed at the end. I never touched the tab named `seed`. Read only: no clicks, logins, forms or cookie-banner answers. I read page text with `javascript_tool` (`document.body.innerText` plus a list of legal/terms/privacy link hrefs) and, on the Adobe, Cadence and ServiceNow homepages, called `window.scrollTo` once so a lazy-loaded footer rendered. Each page was loaded once; on the Meta homepage, the Meta privacy page, the Oracle copyright page and the Tesla homepage I ran a second text query on the same load (link list or intro paragraph).

| Time (UTC) | Page read | Landed URL | Why the browser | Used for |
|---|---|---|---|---|
| 10:06:35 | https://www.arista.com/en/terms-of-use | same | curl HTTP 406, empty body (twice) | sec-1596532 proposal |
| 10:06:41 | https://www.rockwellautomation.com/ | https://www.rockwellautomation.com/en-us.html | curl HTTP 403 | link discovery |
| 10:06:46 | …/legal-notices/privacy-and-cookies-policy.html | same | site gave curl 403 | sec-1024478 proposal |
| 10:06:52 | https://www.tesla.com/ | same | curl HTTP 403 | link discovery |
| 10:06:59 | https://www.tesla.com/legal | same | site gave curl 403 | link discovery |
| 10:07:04 | https://www.tesla.com/legal/terms | same | site gave curl 403 | sec-1318605 proposal |
| 10:07:11–10:07:14 | https://www.meta.com/ | same | curl HTTP 400 | link discovery (re-read after a 3 s wait for the footer) |
| 10:07:23 | https://www.meta.com/legal/privacy-policy/ | same | site gave curl 400 | sec-1326801 hold |
| 10:07:36 | https://www.oracle.com/ | same | curl HTTP 403 | link discovery |
| 10:07:41 | https://www.oracle.com/legal/copyright.html | https://www.oracle.com/legal/copyright/ | site gave curl 403 | only a copyright-agent postal block; link to terms |
| 10:07:48 | https://www.oracle.com/legal/terms/ | same | site gave curl 403 | sec-1341439 proposal |
| 10:07:55 | https://abc.xyz/ | same | curl HTTP 403 (a Cloudflare challenge body, not noticed until later) | sec-1652044 hold (held for the challenge) |
| 10:08:02 | https://www.intel.com/ | https://www.intel.com/content/www/us/en/homepage.html | curl HTTP 403 | link discovery |
| 10:08:07 | https://www.intel.com/content/www/us/en/legal/terms-of-use.html | same | site gave curl 403 | sec-50863 proposal |
| 10:08:14 | https://www.adobe.com/ | same | curl HTTP 403 | link discovery |
| 10:08:25 | https://www.adobe.com/legal/terms.html | same | site gave curl 403 | sec-796343 proposal |
| 10:08:32 | https://www.cadence.com/ | https://www.cadence.com/en_US/home.html | curl HTTP 403 (a Cloudflare challenge body, not noticed until later) | link discovery; not used |
| 10:08:38 | https://www.cadence.com/en_US/home/terms-of-use-agreement.html | same | as above | sec-813672 hold; value not proposed |
| 10:08:45 | https://www.servicenow.com/ | same | curl: no response (HTTP/2 error, then HTTP/1.1 timeout) | link discovery |
| 10:08:51 | https://www.servicenow.com/terms-of-use.html | same | as above | sec-1373715 proposal |
| 10:08:59 | https://www.broadcom.com/company/legal | same | curl HTTP 200 but script-only shell (9 characters of text) | link discovery |
| 10:09:06 | https://www.broadcom.com/company/legal/terms-of-use | same | as above | sec-1730168 proposal |
| 10:09:14 | https://www.qualcomm.com/site/terms-of-use | same | curl HTTP 200 but script-only shell (27 characters of text) | sec-804328 proposal |

## Fetch log (curl)

Status is the final HTTP status after redirects. "Landed" is shown only where it differs from the requested URL. sha256 is the first 16 hex digits of the saved body.

| Time (UTC) | URL | Status | Landed / note | sha256 |
|---|---|---|---|---|
| 10:01:32 | https://www.rockwellautomation.com/ | 403 |  | 431a7b7fc30fa431 |
| 10:01:32 | https://www.nvidia.com/ | 200 | https://www.nvidia.com/en-us/ | 1488e4e5d2a0b194 |
| 10:01:33 | https://www.manh.com/ | 200 |  | dbd3d3b003669155 |
| 10:01:32 | https://www.biomarin.com/ | 200 |  | 8d63934caf1d62b3 |
| 10:01:33 | https://www.salesforce.com/ | 200 | https://www.salesforce.com/?bc=OTH | 98efcb34718fde0a |
| 10:01:33 | https://www.tesla.com/ | 403 |  | 3f7680cbe045c9c9 |
| 10:01:33 | https://www.palantir.com/ | 200 |  | 101d9703d8a39bbc |
| 10:01:34 | https://www.paloaltonetworks.com/ | 200 |  | fc386e3fd36dbeae |
| 10:01:34 | https://www.meta.com/ | 400 |  | 8279bc58423f5e39 |
| 10:01:34 | https://www.oracle.com/ | 403 |  | 5b7b99c3442eb39f |
| 10:01:35 | https://www.servicenow.com/ | no response (curl (92) HTTP/2 stream 1 was not closed cleanly: INTERNAL_ERROR (err 2)) |  |  |
| 10:01:35 | https://www.veeva.com/ | 200 |  | 477c38faeac85c95 |
| 10:01:36 | https://www.cloudflare.com/ | 200 |  | e75fe2421aea0b08 |
| 10:01:36 | https://www.teladochealth.com/ | 200 |  | 085a5c372fa4313d |
| 10:01:37 | https://www.fastly.com/ | 200 |  | ece0b57af9b660b0 |
| 10:01:37 | https://www.crowdstrike.com/ | 200 | https://www.crowdstrike.com/en-us/ | b638174e0d0416a2 |
| 10:01:37 | https://www.datadoghq.com/ | 200 |  | 4d343433106fc402 |
| 10:01:38 | https://www.arista.com/ | 200 | https://www.arista.com/en/ | 1b0a34a2471af66e |
| 10:01:38 | https://abc.xyz/ | 403 |  | 54deb4ac174320ff |
| 10:01:38 | https://www.zscaler.com/ | 200 |  | ea51cbf95719827e |
| 10:01:35 | https://www.hubspot.com/ | 200 |  | 217253ee94aa8a95 |
| 10:01:39 | https://www.broadcom.com/ | 200 |  | 5d73edbb844e94d9 |
| 10:01:39 | https://www.uipath.com/ | 200 |  | 0bf1f1a3fd3a5a8b |
| 10:01:39 | https://www.amd.com/ | 200 | https://www.amd.com/en.html | b61f0591fc666b46 |
| 10:01:39 | https://www.intel.com/ | 403 |  | 6b85a8dc7ffa4cd8 |
| 10:01:40 | https://www.ibm.com/ | 200 | https://www.ibm.com/us-en | 2a8864c0c4772d99 |
| 10:01:40 | https://www.microsoft.com/ | 200 |  | 5965b2c5472aaca1 |
| 10:01:40 | https://www.adobe.com/ | 403 |  | 3d8569e57df707c5 |
| 10:01:41 | https://www.qualcomm.com/ | 200 |  | f51208caf6469943 |
| 10:01:41 | https://www.cadence.com/ | 403 |  | 7975629924efbf7c |
| 10:01:41 | https://www.zebra.com/ | 200 | https://www.zebra.com/us/en.html | 88c84c2353760459 |
| 10:01:42 | https://www.synopsys.com/ | 200 |  | 5bb68c957f247f36 |
| 10:01:42 | https://www.teradyne.com/ | 200 |  | ab3180f1548f0316 |
| 10:01:36 | https://www.mongodb.com/ | no response (curl (28) Operation timed out after 30004 milliseconds with 0 bytes received) |  |  |
| 10:02:26 | https://www.nvidia.com/en-us/about-nvidia/terms-of-service/ | 200 |  | 2f551abc37c94ff9 |
| 10:02:26 | https://www.nvidia.com/en-us/about-nvidia/privacy-policy/ | 200 |  | a5124ce53985a040 |
| 10:02:27 | https://www.manh.com/terms-of-use | 200 |  | 139fb1fe0ae8c6bd |
| 10:02:27 | https://www.biomarin.com/terms-of-use/en-us/ | 200 |  | ff622e2600eb0ef6 |
| 10:02:27 | https://www.manh.com/privacy-policy | 200 |  | 5c3f285a3ca13e47 |
| 10:02:27 | https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/ | 200 | https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/?bc=OTH | 884775dfcdd2c62b |
| 10:02:28 | https://www.paloaltonetworks.com/legal-notices/terms-of-use | 200 |  | 8f4da0cc8897373b |
| 10:02:28 | https://www.paloaltonetworks.com/legal-notices/privacy | 200 |  | 4c131c728f3acdbd |
| 10:02:28 | https://www.veeva.com/terms/ | 200 |  | e6883b98fc905d99 |
| 10:02:28 | https://www.veeva.com/privacy/ | 200 |  | 32297493a3176825 |
| 10:02:29 | https://legal.hubspot.com/privacy-policy | 200 |  | aab423ed84550f15 |
| 10:02:29 | https://legal.hubspot.com/legal-center | 200 |  | dab09288002bc831 |
| 10:02:29 | https://www.cloudflare.com/policies/terms/ | 200 |  | d942adf75688eff5 |
| 10:02:29 | https://www.cloudflare.com/policies/privacy/ | 200 | https://www.cloudflare.com/privacypolicy/ | e79f88fd0862d88a |
| 10:02:30 | https://www.teladochealth.com/legal | 200 |  | d35149dd09142277 |
| 10:02:30 | https://www.fastly.com/terms/ | 200 |  | 5c42177fca02f370 |
| 10:02:30 | https://www.fastly.com/privacy/ | 200 |  | 913900f3950f3d21 |
| 10:02:31 | https://www.crowdstrike.com/en-us/legal/website-terms-of-use/ | 200 |  | ca296db7b8c6bec5 |
| 10:02:31 | https://www.crowdstrike.com/en-us/legal/privacy-notice/ | 200 |  | 17f33d04646de699 |
| 10:02:31 | https://www.arista.com/en/terms-of-use | 406 |  | e3b0c44298fc1c14 |
| 10:02:31 | https://www.arista.com/en/privacy-policy | 406 |  | e3b0c44298fc1c14 |
| 10:02:32 | https://www.zscaler.com/legal/overview | 200 |  | a3709a39a94c840e |
| 10:02:32 | https://www.uipath.com/legal/terms-of-use | 200 | https://www.uipath.com/legal/trust-and-security/legal-terms | 0a9ba330d57fef45 |
| 10:02:32 | https://www.amd.com/en/legal/copyright.html | 200 |  | 20ce1e78f010d30a |
| 10:02:32 | https://www.uipath.com/legal/privacy-policy | 200 | https://www.uipath.com/legal/trust-and-security/privacy-policy | 7d8e9fbfdd399c29 |
| 10:02:33 | https://www.amd.com/en/legal/privacy.html | 200 |  | f20b84bc89f02cde |
| 10:02:33 | https://www.zebra.com/us/en/about-zebra/company-information/legal/terms-of-use.html | 200 |  | 841a4c238ced4bbb |
| 10:02:34 | https://www.zebra.com/us/en/about-zebra/company-information/legal/privacy-statement.html | 200 |  | 5bf20215d687e371 |
| 10:02:34 | https://www.synopsys.com/company/legal/privacy-policy.html | 200 |  | 34b31dc6dc150937 |
| 10:02:34 | https://www.synopsys.com/company/legal/copyright.html | 200 |  | 316d98474dd56c28 |
| 10:02:35 | https://www.teradyne.com/privacy-policy/ | 200 |  | 76a2fbba1bf72c7c |
| 10:02:33 | https://go.microsoft.com/fwlink/?LinkID=206977 | 200 | https://www.microsoft.com/en-us/legal/terms-of-use | 090a958f7540ac6c |
| 10:02:33 | https://go.microsoft.com/fwlink/?LinkId=521839 | 200 | https://www.microsoft.com/en-us/privacy/privacystatement | 3f08794c6704dd93 |
| 10:03:46 | https://www.palantir.com/terms-and-conditions/ | 200 |  | 9ed8e35bacdc1c13 |
| 10:03:46 | https://www.palantir.com/privacy-and-security/ | 200 |  | 74177e2a361ae3e6 |
| 10:03:46 | https://www.datadoghq.com/legal/terms/ | 200 |  | 370a669ed15ce769 |
| 10:03:46 | https://www.datadoghq.com/legal/privacy/ | 200 |  | b1253019c4ea6a0e |
| 10:03:47 | https://www.ibm.com/legal | 200 |  | ade947cbdc9b2427 |
| 10:03:47 | https://www.ibm.com/us-en/privacy | 200 |  | baeb59ebc711f4cd |
| 10:03:47 | https://www.teladochealth.com/legal/terms-of-service | 200 |  | 2b14dca658676a17 |
| 10:03:47 | https://legal.hubspot.com/website-terms-of-use | 200 |  | 5b92ced42ca297a4 |
| 10:03:48 | https://www.teladochealth.com/legal/terms-and-conditions | 200 |  | 1eb41149b9bf82b5 |
| 10:03:48 | https://www.teladochealth.com/legal/privacy-policy | 200 |  | 29203586651cf2e8 |
| 10:03:48 | https://www.zscaler.com/legal/end-user-subscription-agreement | 200 |  | 62f1f8770ceca673 |
| 10:03:48 | https://www.zscaler.com/privacy-compliance/overview | 200 |  | 75064dfe08cdab11 |
| 10:03:49 | https://www.zscaler.com/legal/trademarks | 200 |  | ddf78bb9f26048b8 |
| 10:03:49 | https://www.broadcom.com/robots.txt | 200 |  | 9a5909af96840ea2 |
| 10:03:49 | https://www.qualcomm.com/robots.txt | 200 |  | f1867556a1802a43 |
| 10:03:56 | https://www.servicenow.com/ | no response (curl (56) Recv failure: Operation timed out) (http1.1) |  |  |
| 10:04:14 | https://www.mongodb.com/ | 200 |  (http1.1) | 469a23179a51fbd7 |
| 10:04:48 | https://www.broadcom.com/sitemap.xml | 200 |  | 08470f2df093ac3c |
| 10:04:48 | https://www.qualcomm.com/sitemap.xml | 200 |  | 5f64085bd2e47dd8 |
| 10:04:48 | https://www.zscaler.com/privacy-compliance/company-privacy-policy | 200 |  | 2f8e36928065f213 |
| 10:04:55 | https://www.qualcomm.com/site/terms-of-use | 200 |  | 4d2e1e110f865f8c |
| 10:04:55 | https://www.qualcomm.com/site/privacy | 200 |  | 1a5937ecda1ac38b |
| 10:04:55 | https://www.broadcom.com/company/sitemap.xml | 200 |  | 5dc52fa179bfddbd |
| 10:05:14 | https://www.qualcomm.com/content/qcomm-martech/us/en/site/terms-of-use.model.json | 404 |  | 608b0821ad1f22ad |
| 10:05:14 | https://www.broadcom.com/company/legal | 200 |  | 4cd4672ee8d10119 |
| 10:05:15 | https://www.broadcom.com/company/legal/privacy | 200 |  | d458b416a1d7d6d0 |
| 10:05:26 | https://www.arista.com/en/terms-of-use | 406 |  (Accept */*) | e3b0c44298fc1c14 |
| 10:05:32 | https://www.mongodb.com/legal/privacy/privacy-policy | no response (curl (28) Operation timed out after 40011 milliseconds with 0 bytes received) (http1.1) |  |  |
| 10:06:12 | https://www.mongodb.com/legal | 200 |  (http1.1) | ddc87f2639d46762 |
| 10:06:18 | https://www.mongodb.com/legal/privacy/privacy-policy | 200 |  (http1.1, 90s) | 764b6f04a9674eb2 |
| 10:06:24 | https://www.mongodb.com/legal/terms-of-use | 200 |  (http1.1, 90s) | 7b355cc09cfd9551 |

## Judgment calls (reviewer: please check these)

0. **Bot-check pages I missed at first (Cadence, Alphabet).** The curl bodies for https://www.cadence.com/ and https://abc.xyz/ (HTTP 403) are Cloudflare "Just a moment..." challenge pages. I logged them as plain 403s and went on to read both sites in the browser, where no challenge appeared. I noticed the challenge text only in a final scan of the saved bodies. The rule says to stop reading a site that shows a bot check and hold the record, so I held both: sec-813672 (Cadence) moved from the proposals to `held.json`, (the coordinator later removed what the browser read showed from the hold reason; it is not used), and sec-1652044 (Alphabet) was a hold already. The reviewer may decide whether a browser read after a curl-only challenge is acceptable.
1. **Abbreviated corporate form in the SEC name (7 records).** The task's cross-check ignores case, punctuation and a state suffix. For these seven the display_name writes the corporate form as an abbreviation and the company's own page spells it out, so the names match only if CORP is read as Corporation and INC as Incorporated: `sec-1045810` "NVIDIA CORP" → "NVIDIA Corporation"; `sec-51143` "INTERNATIONAL BUSINESS MACHINES CORP" → "International Business Machines Corporation"; `sec-789019` "MICROSOFT CORP" → "Microsoft Corporation"; `sec-877212` "ZEBRA TECHNOLOGIES CORP" → "Zebra Technologies Corporation"; `sec-1341439` "ORACLE CORP" → "Oracle Corporation"; `sec-50863` "INTEL CORP" → "Intel Corporation"; `sec-804328` "QUALCOMM INC/DE" → "Qualcomm Incorporated". The other words match exactly and the page names the registrant, not a subsidiary, so I proposed them and said so in each line's `ambiguity`. If the reviewer reads the rule strictly, these seven are the ones to send back as holds. The other 23 proposals pass the stated rule with no expansion.
2. **Comma differences on the company's own pages.** The value follows the defining clause I cite, which is not always the company's most common rendering:
   - HubSpot: website terms "HubSpot Inc."; copyright line and privacy postal block "HubSpot, Inc.".
   - UiPath: privacy policy and legal terms "UiPath Inc."; site trademark notice "UiPath, Inc." (display_name "UiPath, Inc.").
   - Rockwell Automation: privacy policy "Rockwell Automation Inc." (the only statement found); display_name "ROCKWELL AUTOMATION, INC".
   - Teladoc: Terms of Service "Teladoc Health, Inc." (cited); Terms and Conditions party clause "Teladoc Health Inc." but its next paragraph "Teladoc Health, Inc.".
   - Teradyne: defining clause "Teradyne, Inc." (cited); the same page's contact block and the footer "Teradyne Inc.".
   - MongoDB: terms "MongoDB, Inc." (cited); privacy controller clause "MongoDB Inc.".
3. **Clauses that name more than one entity.** Microsoft (privacy statement: Microsoft Corporation, plus Microsoft Ireland Operations Limited for the EEA, UK and Switzerland), ServiceNow (terms: ServiceNow, Inc. for USA/Canada/Mexico, ServiceNow Nederland B.V. elsewhere) and Adobe (terms define "Adobe" as one of four entities; the quoted clause gives Adobe Inc. for North America). In each, the registrant is named as the US party; I proposed the registrant's name.
4. **Weaker statements.** IBM: the full name appears only in the privacy statement's controller clause ("unless International Business Machines Corporation (IBM Corp.) or another IBM subsidiary identifies itself as the Controller"); `ibm.com/legal` returned little text to curl. Teladoc: the cited clause is an ownership statement in the Terms of Service ("The Teladoc Services are owned by Teladoc Health, Inc."), not a party clause. Datadog: privacy-policy controller sentence. Manhattan Associates: privacy policy only; its Terms & Conditions name no entity.
5. **Palantir (curl, script-rendered page).** The terms page returns HTTP 200 with the text inside the page's embedded content data (a rich-text node under "1. Acceptance of Terms"), not in static markup; the parsed visible text is about 50 characters. I checked the quote against the raw HTML. A browser read would confirm what a visitor sees. Same page data: footer "© 2025 Palantir Technologies Inc. All rights reserved."
6. **Browser use beyond 403/400/406.** I read three sites in the browser that did not give a 403/400/406: ServiceNow (no response at all to curl, which I treated as an empty body) and Broadcom and Qualcomm (HTTP 200 with a script-only shell and no page text, also treated as an empty body). If the reviewer reads "plain refusal" more narrowly, these three proposals (sec-1373715, sec-1730168, sec-804328) are the ones affected. The Broadcom and Qualcomm legal URLs were found from their own `robots.txt` → `sitemap.xml` (curl), not from memory.
7. **HubSpot host.** The cited terms are on `legal.hubspot.com`, a subdomain of the record's `www.hubspot.com`, linked from its homepage footer ("Legal Center").
8. **Subsidiaries named elsewhere on cited pages (not the value).** Qualcomm footer: "© Qualcomm Technologies, Inc. and/or its affiliated companies."; Broadcom terms: "Broadcom, U.S. Inc." for DMCA notices; Oracle terms name Oracle Corporation (not Oracle America, Inc.).
9. **`effective_date`.** Set where the cited page states a full date: BioMarin 2018-10-01, Manhattan Associates 2021-05-27, Salesforce 2025-04-08, HubSpot 2026-04-14, Teladoc 2026-02-01, Fastly 2025-04-04 ("Published on"), Datadog 2026-03-12, Zscaler 2026-08-01, AMD 2026-11-16, IBM 2026-12-01, Intel 2024-06-21, Qualcomm 2026-11-03. Microsoft says only "November 2026", so null. The applier's default `as_of` follows `effective_date`; the names were also live on 2026-12-18.
10. **Redirects.** Cited URLs are the landed URLs without tracking queries: Salesforce (fetched URL gained `?bc=OTH`), Fastly (`/privacy/` → `/privacy`), UiPath (`/legal/privacy-policy` → `/legal/trust-and-security/privacy-policy`), Microsoft (`go.microsoft.com/fwlink/?LinkId=521839` → `/en-us/privacy/privacystatement`), Oracle copyright page (`.html` → `/legal/copyright/`, not cited).
11. **Holds.** Cadence and Alphabet: Cloudflare challenge in the curl response (judgment call 0). Meta: meta.com's own privacy page is the Meta Platforms Technologies supplement and names "Meta Platforms, Inc." only as a mail-to address; terms links go to facebook.com. Alphabet: abc.xyz links only to policies.google.com. CrowdStrike: the terms and privacy notice name CrowdStrike, Inc. / CrowdStrike Inc., not CrowdStrike Holdings, Inc. I did not look for a different own-host page for Meta or Alphabet beyond what the homepages link to.
12. **No personal data or addresses copied.** Quotes stop before street addresses ("[street omitted]" in UiPath's second quote; AMD's sentence is cut before its headquarters address). Teradyne's contact block includes an EIN; it is not copied into any proposal.

## Coordinator note (2026-12-18, before review)

- Cadence and Alphabet: a site that showed a bot check is treated as blocked for the night, so the Cadence browser read is not used and its value was removed from held.json and from this file.
- Cloudflare (sec-1477333) was moved from the proposals to held.json, and its source entry was dropped from new-sources.json. The batch 79 proposer got a Cloudflare challenge on cloudflare.com at 09:50 UTC, so that host is treated as blocked tonight. The other cited hosts are not the investor-relations subdomains (investor.nvidia.com, investor.qualcomm.com, investors.zebra.com, investor.oracle.com, ir.hubspot.com) where batch 79 met challenges.
- Abbreviation in the cross-check: expanding the SEC conformed name's "CORP" to "Corporation" and "INC" to "Incorporated" is within the cross-check rule.
