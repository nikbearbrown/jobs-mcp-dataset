# Review notes: batch 62, research institute `subtype_details.host_organization_id`

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working folders (`rihost/`, `work/`) or any other reviewer's folder. I read every page myself with curl, using a generic browser User-Agent. I filled no forms and touched no cookie banners or CAPTCHAs. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order. This review changed no records, sources, receipts, scripts or git state.

## Result

| Verdict | Count |
|---|---|
| accepted | 8 |
| needs_more_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

All 8 hosts are right. Three things need attention:

- **One hold is wrong.** IEMI has an official statement that it is housed at Harvard Law School.
- **Batch 57 registers four of the same umb.edu URLs** under different source ids. Whichever batch is applied second will fail in the applier unless the duplicates are merged. See "For the applier".
- **CPDD's umb.edu page now says the center has moved.** The new site is still UMass Boston, so the host is unchanged, but the record's `website_url` may need a separate update.

## What I fetched

All on 2026-12-18 (UTC). Copies are in `<scratch>/reviewer-62/dl/`, with the log in `dl/log.tsv`.

| URL | Status | Time | sha256 (first 16) |
|---|---|---|---|
| https://harvardcgbc.org/about/ | 200 | 07:04:23 | c4f3d6621f3b8f3c |
| https://aiinstitute.hbs.edu/about-us/ | 200 | 07:04:24 | 3cc939d2157fcc03 |
| https://www.belfercenter.org/about-us | 200 | 07:04:25 | 6476ab845cc55d31 |
| https://www.umb.edu/cgs/ | 200 | 07:04:26 | cebecff565e31581 |
| https://www.umb.edu/cpdd/ | 200 | 07:04:27 | 8e547d444a674877 |
| https://www.umb.edu/cpm/ | 200 | 07:04:28 | 8bc7df6f2891bdab |
| https://www.umb.edu/csp/ | 200 | 07:04:30 | 3fa0e1126324fb01 |
| https://www.umb.edu/cwppp/ | 200 | 07:04:31 | 16eb21fa3eeb13a3 |
| https://sites.google.com/umb.edu/cpdd/home (CPDD's new site, linked from /cpdd/) | 200 | 07:05:10 | ad028fe53db84c35 |
| https://www.umb.edu/mccormack/ | 200 | 07:05:22 | 6f266c9c795bc716 |
| https://www.umb.edu/mccormack/research/ | 200 | 07:05:27 | 9828434d4af443fb |
| https://www.umb.edu/research/centers-institutes/ | 200 | 07:05:28 | 1ac758bc4bd836b0 |
| https://endmassincarceration.org/ | 200 | 07:05:57 | caced684ec64c603 |
| https://endmassincarceration.org/about/ | 404 | 07:05:58 | (not found page; same as the proposer saw) |
| https://endmassincarceration.org/our-relationship-with-harvard/ | 200 | 07:06:06 | 0493f97a3a2bf462 |
| https://endmassincarceration.org/our-mission/ | 200 | 07:06:07 | 8d1daaf12eb97745 |
| https://ragoninstitute.org/ | 200 | 07:06:24 | 76989867f186beb4 |

## Checks

### 1. The quoted text is on each page

I checked every quoted string in the 8 locators programmatically against my own copies, after collapsing whitespace and non-breaking spaces.

- The 3 Harvard sentences and banners are in the page text.
- The 5 UMass titles and the HBS title equal the page `<title>` exactly.
- The Belfer quote stops at "diplomacy". The sentence continues on the page, so the quote is an accurate prefix.

### 2. Each page belongs to the institute

Each cited page is on the record's own `website_url` host or path:

| Record | Cited page sits on |
|---|---|
| harvard-gsd-cgbc | harvardcgbc.org |
| harvard-hbs-ai-institute | aiinstitute.hbs.edu |
| hks-belfer | belfercenter.org |
| the five UMass centers | their own umb.edu/&lt;center&gt;/ path |

### 3. The statement supports the host

**Harvard lines.**

- **CGBC.** The page says it is "part of the Harvard Graduate School of Design", with a link to gsd.harvard.edu. GSD is a Harvard school: its `harvard-gsd` record has host `harvard-university`. The footer names the Center itself as copyright holder, but it links Harvard's umbrella privacy statement and trademark notice.
- **Belfer.** The page calls itself the "hub of Harvard Kennedy School's research". Its footer reads "Copyright © 2026 The President and Fellows of Harvard College".
- **HBS AI Institute.** The proposal's title and banner are weak as a *host* statement on their own. The same page has better lines:
  - the footer, "Copyright © 2026 President and Fellows of Harvard College", which names Harvard's legal entity;
  - "The HBS AI Institute consists of numerous Harvard and Harvard Business School faculty".

  The site is also an hbs.edu subdomain.

**UMass lines: is "page title plus a section of umb.edu" enough?** It is enough for these values, but it is the weakest form, and better lines exist.

- **Why it is enough.** Each page sits in UMass Boston's own website under the footer "Copyright © University of Massachusetts Boston". The university's own directory, https://www.umb.edu/research/centers-institutes/, opens with "With over 40 interdisciplinary research centers and institutes, UMass Boston ...". It lists all five centers by name and links to /cgs/, /cpdd/, /cpm/, /csp/ and /cwppp/. That directory is the strongest single statement from the host's side.
- **Better on-page lines:**
  - **CPM:** "The Collins Center is one of a dozen core centers and institutes in the John W. McCormack Graduate School of Policy and Global Studies at the University of Massachusetts Boston." The page also calls itself a "UMass Boston-based center".
  - **CWPPP:** "The Center for Women in Politics & Public Policy (CWPPP) at UMass Boston ...", followed by "Based in the McCormack School of Policy and Global Studies".
  - **CGS and CSP:** no "part of" sentence. Their contact blocks place the center at "University of Massachusetts Boston"; quote only that phrase, with no room numbers, phones or emails.
  - **CPDD:** the page says "We have moved!" and links to https://sites.google.com/umb.edu/cpdd/home, which is on UMass Boston's Google domain. That site heads itself with the McCormack School of Policy & Global Studies and places the center in a UMass Boston department. The umb.edu page also calls CPDD "an action-oriented academic center situated within a policy-based public research institution". The host is unchanged. The record's `website_url` (https://www.umb.edu/cpdd/) is now a forwarding page; that field is outside this batch, so it is a follow-up.

### 4. Host convention

Following the convention is right here, so I did not hold any line. In this dataset, `host_organization_id` is always the university-level organization, never a school:

- 26 research institutes point to `harvard-university` and 6 to `umass-boston`; none points to an academic-unit record.
- 24 labs point to `harvard-university`, none to a school.
- Even the academic units themselves point to the university: `harvard-gsd`, `harvard-hbs`, the ten `harvard-hbs-*` faculty units and `umass-boston-mccormack` all have host `harvard-university` or `umass-boston`, not their school.

Pointing CGBC at `harvard-gsd`, the HBS AI Institute at `harvard-hbs`, or the five centers at `umass-boston-mccormack` would break that pattern. All five UMass centers do sit in the McCormack School, so a school-level link would be accurate. But it needs its own field (for example a parent-unit relation) and a dataset-wide pass, not a one-batch change of meaning. There is no HKS academic-unit record, so Belfer could not point to a school record anyway.

I would flag this to the maintainers only as a schema question, not as a reason to hold.

### 5. Target state and host records

- **Target fields.** HEAD was `977fee5` at my check; the proposals' base is `72c819c`. I rechecked at `5c1927f` (IPEDS institution type for universities): no research-institute record changed, and none of this batch's URLs had been registered in `sources.json`. For all 8 records, `subtype_details.host_organization_id` has value null with empty evidence, and status `not_researched`. The field is identical at the base commit and at HEAD.
- **Uncommitted edits.** None of the 8 files had any. Some university records had uncommitted edits from another task, but not these files.
- **Host records.** `harvard-university` and `umass-boston` both exist.
- **Schema.** A simulated `set` on all 8 validates against `dataset/record.schema.json`, and `scripts/check_proposals.py` passes. Nothing was written.

### 6. New sources

- None of the 8 URLs or source ids in `new-sources.json` is in `dataset/sources.json` at HEAD. Ignoring the scheme, `www.` and the trailing slash finds no near-duplicates either.
- Each proposal URL matches exactly one entry once `new-sources.json` is included.
- **Overlap with batch 57.** `review/batches/2026-12-18/57-research-institute-headquarters-area/new-sources.json` registers four of the same URLs under different ids and a different reuse line:

  | URL | Batch 57 id | Batch 62 id |
  |---|---|---|
  | https://www.umb.edu/cgs/ | org-page-umass-boston-cgs-location | org-page-umass-boston-cgs-home |
  | https://www.umb.edu/cpm/ | org-page-umass-boston-cpm-location | org-page-umass-boston-cpm-home |
  | https://www.umb.edu/csp/ | org-page-umass-boston-csp-location | org-page-umass-boston-csp-home |
  | https://www.umb.edu/cwppp/ | org-page-umass-boston-cwppp-location | org-page-umass-boston-cwppp-home |

  Batch 57's reuse line is "Main location city and state only; no street address, phone or other page text." `/cpdd/` is not in batch 57.

### 7. Holds

- **harvard-hls-iemi: the hold is wrong.** The homepage navigation has a "Relationship with Harvard" link to https://endmassincarceration.org/our-relationship-with-harvard/. That page says: "The Institute to End Mass Incarceration is housed at Harvard Law School."
  - It also says the Institute is "a distinct and independent project within the Law School and University", which raises its own funds and does not speak for the school.
  - That is still a host statement: the Institute is housed at, and within, Harvard Law School and the University.
  - Under the convention in check 4, the value would be `harvard-university`, citing that page and that sentence.
  - The proposer's reading of the homepage and the 404 on /about/ was accurate, but the statement was one link away. I recommend a follow-up proposal; I cannot propose it myself as reviewer.
- **broad / ragon / whitehead: the hold is reasonable.**
  - Broad and Whitehead are independent institutes.
  - The Ragon homepage presents itself as "the Ragon Institute of Mass General Brigham, MIT, and Harvard", and its footer copyright names the institute itself. Its ROR record has three parents.
  - A single-valued host field cannot say that without choosing one, so leaving them `not_researched` is right.
  - Whitehead is itself the host of 4 lab records.
- **The 12 independent or non-university organizations: fine as stated.** They were "not looked at", and the hold says so. Nothing is claimed.
  - For boston-fed-neppc, the natural host would be the Federal Reserve Bank of Boston. I found no record for it in `dataset/records/organizations/`, so there is nothing to point to yet.
- **held.json format.** Two entries pack several ids into one `record_id` string: "broad / ragon / whitehead" and the 12-id list. The applier only links held.json from the receipt, so nothing breaks, but one entry per id would be easier to audit.

## For the applier

1. **Merge the duplicate umb.edu sources before applying.** The applier fails a line when its source URL matches more than one registry entry, and it fails the run when a `new-sources` id is already registered with different content. Whichever of batches 57 and 62 is applied second must use the existing entry for `/cgs/`, `/cpm/`, `/csp/` and `/cwppp/` and drop its own. Widen that entry's reuse line to cover both uses, for example: "Main location city and state, and host-organization statement only; no street address, phone or other page text." `/cpdd/` is only in batch 62.

2. **Override the locators.** The values are fine as proposed, but these locators say more. Suggested text for each record:

   | Record | Suggested locator |
   |---|---|
   | harvard-hbs-ai-institute | `page title "About Us \| Harvard Business School AI Institute"; footer "Copyright © 2026 President and Fellows of Harvard College"` |
   | umass-boston-cpm | `page text: "The Collins Center is one of a dozen core centers and institutes in the John W. McCormack Graduate School of Policy and Global Studies at the University of Massachusetts Boston."` |
   | umass-boston-cwppp | `page text: "The Center for Women in Politics & Public Policy (CWPPP) at UMass Boston" ... "Based in the McCormack School of Policy and Global Studies"` |
   | umass-boston-cgs | `page title "Center for Governance & Sustainability - UMass Boston"; contact block "University of Massachusetts Boston"; footer "Copyright © University of Massachusetts Boston"` |
   | umass-boston-csp | `page title "Center for Social Policy - UMass Boston"; contact block "Center for Social Policy University of Massachusetts Boston"; footer "Copyright © University of Massachusetts Boston"` |
   | umass-boston-cpdd | `page title "Center for Peace, Democracy & Development - UMass Boston"; footer "Copyright © University of Massachusetts Boston"; page notes the center moved to https://sites.google.com/umb.edu/cpdd/home (UMass Boston domain)` |

   The other two Harvard lines (CGBC and Belfer) are fine as proposed.

3. **Optional stronger source.** Register https://www.umb.edu/research/centers-institutes/ once (reuse: "list of the university's centers and institutes only") as a second evidence item for the five UMass centers. The current applier attaches one source per line, so this would be a manual step.

4. **Follow-ups outside this batch:**
   - a host proposal for harvard-hls-iemi (see check 7);
   - a `website_url` check for umass-boston-cpdd (see check 3);
   - optionally, a schema decision on whether to model the school-level home separately from the university host (see check 4).
