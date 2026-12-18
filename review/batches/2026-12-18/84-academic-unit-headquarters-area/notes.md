# Batch 84: academic-unit headquarters_area (proposer notes)

**74 proposals and 128 holds, covering all 202 academic-unit records.** All 202 were `not_researched`, and are still so at base `bb43c90`. HEAD moved from `aee2e88` during the run. The only new commit (the Massachusetts PE board description) touches neither the academic-unit records nor `dataset/sources.json`.

## Fetch log

- **Tool:** `curl -L` GET, one page at a time, with a 0.5 s pause between pages. Headers were a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language`, with no contact details. No browser was used, and sec.gov was not fetched.
- **Run:** each record's own `website_url`, 2026-12-18 05:13:28 to 05:16:25 EST. Results:
  - 198 pages returned HTTP 200.
  - 4 returned 403: harvard-math, mit-be and mit-physics (a Cloudflare "Just a moment..." challenge) and mit-linguistics (nginx 403). All four are held and were not retried.
  - Some 200 pages contain a reCAPTCHA script for a form (BU, some MIT and HMS sites). They served full content, so they are not bot checks.
- **Same-site redirects (13):**
  - bu-sed → /wheelock/
  - the 10 HBS units (old `/faculty/units/...` paths → `/faculty/academic-units/...`)
  - northeastern-pharm-sci (held)
  - tufts-dental-bcts (held)

  Proposals cite the redirect target and name the original URL in `release_or_version`.
- **Page reading:** stdlib HTMLParser, with scripts, styles and SVG skipped. I tracked whether text sat in a `<footer>` element, then regex-searched for "City, ST" and for campus words.

## Selection rule

A line was proposed only when **all** of the following hold:
1. The block giving the city names the unit itself (department, section, school or college name), or is the unit's own "Contact" or "Section Administration" block. This is batch 58's footer test.
2. Every address the page gives for the unit is in one municipality.
3. The city is a municipality, not a postal village.

Pages whose only address is a parent school's or the university's shared footer are held as "not attempted" so the batch stays near its 50-line target. So are unit pages whose contact block does not name the unit; those are the best candidates for a follow-up batch.

## Conventions applied

- `region` uses the full state name; `country_code` is "US". The value shape follows the record (`city`, `region`, `country_code`).
- `current_value` is null, as the task asked. The record itself holds `{city: null, region: null, country_code: null}`.
- Chestnut Hill (all 14 BC records) and North Grafton (3 Tufts vet records) are postal places, so those records are held.
- Two-city pages are held. That covers SEAS (Allston/Boston plus Cambridge), HSCRB, HST, Northeastern MES (Nahant), Nursing, CSD and Bouvé (Charlotte, NC), Khoury (Seattle), BU SSW (Worcester), Tufts Medicine (Seattle DPT) and Tufts Engineering (Atlanta campus).
- Locators quote only "City, ST" as written on the page, such as "Boston, MA" or "Boston, Massachusetts". The block is described in my own words, with no street, room, ZIP, phone, email or person's name.
- Source registration:
  - Exactly one existing source URL matched a unit: mit-hst (`org-id-check-mit-hst`), whose record is held. `reused-sources.json` is therefore `{}`.
  - Every proposal cites its own new `org-page-<id>-<slug>` entry, so there are 74 unique URLs and no URL is cited for two records.

## For the reviewer

- **HBS (11 lines, Boston):** HBS is in Allston, a neighbourhood of the City of Boston. The page writes "Boston, MA" in the unit's own "Contact Information" block, and the school footer says the same.
- **Tufts:** Boston lines (GSBS, Friedman, Dental) are the health sciences campus, and Medford lines are A&S, Tisch and departments. Tufts Biology lists two locations, both in Medford.
- **Event and news mentions left aside:**
  - bu-gms: event venues, including one in Cambridge
  - mit-literature: a Santa Barbara, CA talk
  - tufts-tisch: a Providence, RI fellowship site
  - brandeis-mathematics: Weston, MA in a student profile
- **Judgement calls on the unit's name:**
  - brandeis-computer-science: the footer names the Michtom School of Computer Science.
  - mit-philosophy: the footer names the Department of Linguistics and Philosophy.
- **Northeastern applied-psych, pt and public-health:** the Bouvé menu on each page links a Charlotte, NC speech clinic. I read that as a college clinic, not the department.

Scratch files: <scratch>/au-hq84/ (pages/, meta.tsv, extract.txt, allcities.txt, tools/).
