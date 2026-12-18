# Notes: batch 87c, lab `description` (six labs not attempted in batch 87)

Proposer's fetch log, 2026-12-18. Base commit `3d75f6db1c17f0475d59c75668e538f5f59e2d37`. This batch changed no records, sources, scripts or git state.

## Result

- **Proposed:** 6 of 6. Each value is one plain sentence, starts with "A", and is 15 to 24 words long.
  - It keeps only what the lab studies or does, plus a host or place where the tag names one.
  - It names no people and drops promotional wording ("cutting-edge", "unprecedented", "pioneer").
- **Field state:** at the base commit, all six records have `description.value` null and `value_status.description` `not_researched`.
- **Shape:** `scripts/check_proposals.py` passes ("6 candidate lines pass format checks").

| Record (as asked) | Record id | Tag used | Source |
|---|---|---|---|
| harvard-gsd-maps | harvard-gsd-maps | og:description | new: org-home-harvard-gsd-maps |
| Shair lab | harvard-university-shair-research-lab | og:description | reused: lab-loc-harvard-university-shair-research-lab |
| Abudayyeh lab | mass-general-brigham-abudayyeh-lab | name="description" | new: org-home-mass-general-brigham-abudayyeh-lab |
| Choudhary lab | mass-general-brigham-the-amit-choudhary-lab | name="description" | new: org-home-mass-general-brigham-the-amit-choudhary-lab |
| Goldstein's sex-differences lab | mass-general-brigham-the-clinical-neuroscience-laboratory-of-sex-differences-in-the-brain | name="description" | reused: lab-site-mass-general-brigham-the-clinical-neuroscience-laboratory-of |
| Ragon Liu lab | ragon-institute-of-mass-general-brigham-mit-and-harvard-liu-lab | name="description" | reused: lab-loc-ragon-institute-of-mass-general-brigham-mit-and-h-2 |

- **No URL is cited for two records.**
- **The three reused sources need wider reuse lines.**
  - The two `lab-loc-*` lines allow city and state only.
  - The `lab-site-*` line allows host and location only.
  - Each should add "a short paraphrased self-description" naming the tag used:
    - Shair: "(page og:description tag)"
    - the other two: "(page meta description)"

## Method

- **Fetch:** one `curl -L --compressed` request per record `website_url`, one at a time, 0.4 s apart, at 10:50:19 to 10:50:23 UTC.
  - Each request used a generic desktop Chrome User-Agent with `Accept` and `Accept-Language: en-US` headers, and no contact details.
  - No browser was used.
  - All six returned HTTP 200.
  - None of the pages had any challenge or CAPTCHA marker: no cf-chl, "just a moment", sgcaptcha, "verify you are human", challenge-platform, Turnstile, g-recaptcha or hCaptcha.
  - Only redirect: https://sites.harvard.edu/shair-lab added a trailing slash.
- **Reading:** a standard-library parser read `name="description"`, `og:description` and `twitter:description`.
- **Copying check:** I measured the longest word run each value shares with its tag. Text was lowercased, with punctuation removed, hyphens split (stricter than the batch 87 review) and "&" read as "and".
  - The longest run is 4 words in two values:
    - "genomes, transcriptomes and cells" (a list of subject terms)
    - "Harvard Institutes of Medicine" (a proper name)
  - All other runs are 3 words or fewer.
- **No tag text in this folder.** No tag text is pasted into any file here.

## Host checks (batch 87 rule)

- **harvard-gsd-maps:** the tag calls the group a Harvard GSD research unit. The record's host is harvard-university, so it fits.
- **CNL-SD (Goldstein):** the tag places the lab at Mass General Hospital in Boston. The record's host is massachusetts-general-hospital, so it fits.
  - The value writes the full hospital name.
  - The lab head's name is dropped.
- **Choudhary:** the tag places the lab at the Broad Institute and the Harvard Institutes of Medicine.
  - The record's `host_organization_id` is unset, so nothing conflicts.
  - Note that the record id carries a `mass-general-brigham-` prefix. If the coordinator thinks the prefix implies an MGB host, the value can drop both places: "A lab that works on bifunctional molecules, genome editing and targeting beta cells."
- **Shair, Abudayyeh and Liu:** the tags name no host, and the values name none. The records' hosts are unset.

## For the reviewer

1. **harvard-university-shair-research-lab: page-text tag.** The page has only og and twitter tags, and both are identical. They start with a "Research" heading word and run on into page text ("Read More Team …").
   - The value uses only the first complete sentence, which is the lab's self-description.
   - "Mechanistic basis of human diseases" becomes "mechanisms of human disease".
   - "Druggable targets" becomes "drug targets".
2. **harvard-gsd-maps: og-only page.** The page has og:description only. Its text repeats the group's name, then gives one complete sentence, then an ellipsis mark. The value uses that sentence, with "advances knowledge about" rendered as "studies".
3. **CNL-SD: cut-off copies.** og and twitter are cut-off copies of the complete name tag, which is used.
   - "Disorder of the brain" becomes "brain disorders".
   - "More efficacious" becomes "more effective".
4. **Liu.** "Reveal these dynamics" is rendered as "study interactions … over time".

## Fetch log

All times are UTC on 2026-12-18.

| Record | URL fetched | Time | HTTP | Final URL | html sha256 | Tags present |
|---|---|---|---|---|---|---|
| harvard-gsd-maps | https://research.gsd.harvard.edu/maps/ | 10:50:19 | 200 | same | `3410ca18377680bf` | og |
| harvard-university-shair-research-lab | https://sites.harvard.edu/shair-lab | 10:50:20 | 200 | https://sites.harvard.edu/shair-lab/ | `408c22b72de8d287` | og, twitter (identical) |
| mass-general-brigham-abudayyeh-lab | https://www.abugootlab.org/ | 10:50:21 | 200 | same | `96f4231e2b3d8944` | name, og, twitter (identical) |
| mass-general-brigham-the-amit-choudhary-lab | https://choudharylab.com/ | 10:50:21 | 200 | same | `3c359001cc84fa38` | name, og, twitter (identical) |
| mass-general-brigham-the-clinical-neuroscience-laboratory-of-sex-differences-in-the-brain | https://www.cnl-sd.mgh.harvard.edu/ | 10:50:22 | 200 | same | `06e79742bae20b48` | name (complete); og, twitter (cut off) |
| ragon-institute-of-mass-general-brigham-mit-and-harvard-liu-lab | https://liulab.bio/ | 10:50:23 | 200 | same | `49daeabf716bd964` | name |
