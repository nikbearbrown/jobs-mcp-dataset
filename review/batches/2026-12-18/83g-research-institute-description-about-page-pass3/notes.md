# Batch 83g: research-institute `description` from the institute's own About page or homepage (pass 3)

**Summary.** 16 proposals and 19 holds, covering the 35 ids in 83g-targets.json. The base is `d4e9d3d` (current HEAD), and all 35 records are `not_researched` there. Each value is one plain sentence starting "A" or "An". No value shares a run of more than 4 words with its page, apart from two proper names noted below. check_proposals.py passes. No git, record or sources.json changes were made.

**Needs action before applying: widen 8 reuse lines.** Eight proposals reuse registered exact-URL `org-page-<id>-location` sources. As registered, each reuse line covers only the city and state, or the city, state and host statement, so it does not cover a paraphrased self-description. The eight are:
- mit-sloan-gcfp (About Us page)
- mit-sloan-climate-policy (homepage)
- northeastern-barnett (homepage)
- umass-boston-csr, -cpct, -cpm, -gaston and -cwppp (homepages)

They need widening, as the 87j reviewer did for three lab lines. The other 8 proposals have new `org-page-<id>-about` sources, whose reuse lines name the paragraph used. Each URL is cited once.

## Method (89c/89e method, with the 83d rules)
- **Fetching:**
  - I fetched the 35 homepages with curl and a generic User-Agent at 11:35:32–33 UTC, all HTTP 200.
  - From them I took each institute's own About, Mission, Overview or "Who we are" link, and fetched those 19 pages at 11:35:52–53 UTC.
  - 18 returned HTTP 200. umass-boston-cpdd returned 403, so it is held and was not retried.
  - No page carried a challenge marker, and no browser was used.
  - Where an institute had no About link of its own, I used the homepage's opening paragraph if it describes the institute.
- **Reading:** paragraphs came from my parser, or from a regex over `<p>` elements on pages the parser misses (several Tufts WordPress sites, two UMass pages). The locator names the page, the paragraph's position and its heading. Two page notes:
  - tufts-leir: its "Mission" link has a URL ending /about/.
  - mit-sloan-climate-policy and umass-boston-csr: their main headings are slogans or claims, so the locators describe them rather than quoting them.
- **Rules:**
  - Years belong in founded_on, so no value has one. tufts-css's founding year and Gastón's are dropped.
  - Missions and "works to" or "works toward" statements stay aims.
  - Promotion is dropped, for example "catalyst", "innovative", "trusted" and "cutting-edge".
  - People's names are left out (the Taubman, Golub, Feinstein, Leir, Collins and Gastón names appear only inside proper names).
- **Hosts** are named only where the page names one and it fits `host_organization_id`:
  - MIT for the two Sloan centers (host `mit`).
  - Tufts for Hitachi (`tufts-university`).
  - UMass Boston for CWPPP (`umass-boston`).
- **Copied runs:** each value was checked against the full page text, under both hyphen normalizations, plus a regex text pass. All runs are 4 words or fewer, except two proper names: "Fletcher School of Law and Diplomacy" (hitachi) and "McCormack School of Policy and Global Studies" (cwppp).

## Holds (19)
| Reason | Records |
|---|---|
| Slogan or vision opening | hks-cid, mit-kuo-sharper, tufts-cierp, northeastern-dukakis |
| Promotional opening | hks-wiener, mgh-research-institute, umass-boston-csp, umass-boston-gerontology, umass-boston-cgs (aspirational) |
| About the field, one paradigm, or general | tufts-conservation-medicine, mgh-cgm, tufts-ibgc |
| Later pass (question opening, belief statement plus divisions, sponsors plus a list, slogan then mixed sentence) | mit-iwer, massinc, northeastern-ssehri, mit-sloan-leadership |
| No usable page | pioneer-institute (no paragraph text in its HTML), tufts-cilg (opens with news items), umass-boston-cpdd (HTTP 403) |

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/ri-about83g/
  - home/ and about/ hold the fetched pages.
  - *_meta.tsv hold the fetch metadata.
  - links.json and paras.json hold the extracted links and paragraphs.
  - tools/values.py and tools/gen83g.py are the scripts.
- No page text is stored in this batch folder.
