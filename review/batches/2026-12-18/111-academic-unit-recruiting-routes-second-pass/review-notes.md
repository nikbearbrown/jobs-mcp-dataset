# Review notes: batch 111 (academic-unit recruiting routes, second pass, Northeastern units)

Reviewer: independent reviewer agent (reviewer-111), 2026-12-20. Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `68d6de5b1c009d6dc1873dd16f93249957bdc006`, which equals the batch's base_commit. I wrote only `verdicts.jsonl` and this file in the repository. I changed no record, no `dataset/sources.json`, no script and no git state.

## Summary

- **2 lines: 1 accepted, 1 rejected.** No line needs more evidence, and none conflicts.
- **Accepted: `northeastern-cos`.**
  - The College of Science's own header navigation links "Postdoctoral Training" under "Research".
  - The target is a standing recruiting page for postdoctoral researcher positions in the college.
  - It is not a fellowship or admissions programme.
  - The scope already limits the route to postdoctoral roles. No field changes.
- **Rejected: `northeastern-bouve`.**
  - The link sits in the college's own About-section secondary menu, so its position is fine.
  - The target is the college's human resources office page, not a positions page. Its title and H1 are "Bouvé Human Resources". Most of it is guidance for hiring managers and resources for current staff.
  - Its only recruiting element is one sidebar button, "See all job openings", to the university-wide Workday board.
  - The honest route here is a parent Workday route cited from that button. It can be proposed once the Workday host can be checked.
- **Sources.**
  - Add `unit-page-northeastern-cos-home` as proposed.
  - Leave out `unit-page-northeastern-bouve-about`, because no accepted line uses it.
  - No reused sources.
- **Held lines.** I spot-checked 6 of the 13 held lines: northeastern-biology, northeastern-mes, northeastern-nursing, northeastern-pt, northeastern-policyschool and northeastern-dmsb. All 6 holds are right.

## Method

- **Reading.**
  - I read the reviewer brief and the proposer brief ("Acceptance rules" and "Fetching").
  - I read batch 97's `review-notes.md` and `verdicts.jsonl`, the `recruiting_routes` item in dataset/record.schema.json, and the existing Northeastern routes, to match house style.
  - I read this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Records.** For both lines I checked the following at base `68d6de5b`:
  - The record path exists, and `organization_id` equals `record_id`.
  - `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`, matching `current_status` and `current_value`.
  - `git diff 68d6de5b` shows no change to either record in the working tree.
  - `scripts/check_proposals.py` passes: "2 candidate lines pass format checks".
- **Sources.**
  - I checked the base `dataset/sources.json` (1,702 entries), normalising scheme, `www.` and trailing slash.
  - Neither cited URL (https://cos.northeastern.edu/ and https://bouve.northeastern.edu/about/) is registered, and neither proposed ID is used.
  - The only nearby COS entries are `org-page-northeastern-cos-about` (/about/) and `org-page-northeastern-cos-location` (/about/contact-information/).
  - Among other pending batches, only batch 95 mentions the COS homepage, as linking-page text inside a release note, not as a source. No other batch registers either URL or ID.
- **Fetching.**
  - I sent 11 GET requests with `curl -L` (max 10 redirects, 30 s timeout), one at a time and at least 1.5 s apart.
  - Each request carried a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No contact details were sent.
  - A wrapper refused the excluded hosts and would have stopped a host on its first 403 or 429. None occurred, and no page was a challenge, CAPTCHA or login wall.
  - Hosts contacted: bouve.northeastern.edu, cos.northeastern.edu, cssh.northeastern.edu and damore-mckim.northeastern.edu.
  - Not contacted: northeastern.wd1.myworkdayjobs.com, hr.northeastern.edu, sec.gov and the other excluded hosts.
  - I used no browser, did not log in, and submitted or accepted nothing.
- **Parsing.**
  - Pages are saved in `<scratch>/reviewer-111/pages/`. They were parsed with `python3 -I`, using standard-library HTMLParser scripts kept in a separate `scripts/` folder.
  - For each anchor the scripts read the text, the resolved href and the landmark chain (header / nav / main / aside / footer / dialog, with ids, classes, roles and aria-labels). Menu labels were read from the enclosing `li` and its toggle button.
- **No vacancy details.** I found no job titles, counts or vacancy details in any batch file. None appear in my verdicts or these notes, which describe target pages only by title, H1 and kind of section.

## Fetch log (2026-12-20, UTC)

Keys: `t-*` are route targets, and `h-*` are held spot-checks.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) |
|---|---|---|---|---|---|
| 21:18:52 | bouve-about | https://bouve.northeastern.edu/about/ | 200 | 0 | `ddd0042203f15233` |
| 21:19:13 | t-bouve-hr | https://bouve.northeastern.edu/about/bouve-human-resources/ | 200 | 0 | `4a2d7374d38f3d5e` |
| 21:19:53 | cos-home | https://cos.northeastern.edu/ | 200 | 0 | `a565dc97bf8063b1` |
| 21:20:00 | t-cos-postdoc | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 | 0 | `88c9877b66c366ff` |
| 21:20:51 | h-biology | https://cos.northeastern.edu/biology/ | 200 | 0 | `08f05f9bdf621c48` |
| 21:21:02 | h-nursing | https://bouve.northeastern.edu/academics/school-of-nursing/ | 200 | 0 | `80e60c544028a01e` |
| 21:21:06 | h-policy | https://cssh.northeastern.edu/policyschool/ | 200 | 0 | `9d898e3aed3b1fd5` |
| 21:21:14 | h-policy-opps | https://cssh.northeastern.edu/policyschool/opportunities/ | 200 | 0 | `bf80fbe5e7abdfbf` |
| 21:21:18 | h-dmsb | https://damore-mckim.northeastern.edu/ | 200 | 0 | `03134f6a729ce4fb` |
| 21:21:31 | h-pt | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/physical-therapy-movement-and-rehabilitation-sciences/ | 200 | 0 | `ba9e95ffdd1967a6` |
| 21:21:36 | h-mes | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | 0 | `6fa0b84fbb27710b` |

**Hashes compared with the proposer's.** The COS homepage, the COS postdoc page, biology and MES match the proposer's hashes. The Bouvé, CSSH and D'Amore-McKim pages differ, because those sites put per-request markup in each page. The menus and links I relied on are the same as the proposer describes.

## Tally

| Verdict | Lines |
|---|---|
| accepted | 1 (northeastern-cos) |
| rejected | 1 (northeastern-bouve) |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type, 1 of the 2 `official_careers_page` / `employer` lines is accepted. There are no `shared_or_parent_route` lines.

## Per-line findings

### northeastern-bouve: rejected (an HR office page is not a positions page)

- **Link position: fine.**
  - On https://bouve.northeastern.edu/about/, the anchor "Bouvé Human Resources" is in `main#main > nav.wp-block-bouve-navigation[aria-label="Secondary menu"]`, inside the submenu whose toggle is labelled "Bouvé Human Resources".
  - That is the college's own About-section navigation in the page body. It is not Northeastern-wide chrome. The unit here is the college itself.
  - The Bouvé footer (`footer.site-footer`, `ul#menu-footer-widget-4`) also links the page as "Careers". For this record that is the unit's own footer, but the line does not rest on it.
- **Target: does not qualify.**
  - Fetch: HTTP 200, no redirect. Title "Bouvé Human Resources - Bouvé College of Health Sciences", H1 "Bouvé Human Resources".
  - The main column has these sections:
    - Our Mission: partnering with the college community on its workforce.
    - Hiring Philosophy.
    - Meet the Team: the HR staff directory.
    - Our Commitment: preparing hiring managers and training search participants.
    - Guiding Principals (sic): recruiting, belonging, right fit, candidate care and onboarding, all written as instructions to hiring managers.
  - The sidebar has a "Resources" list for current employees: university benefits, the faculty and staff intranet, and the councils.
  - The only element addressed to job seekers is the sidebar heading "Work at Bouvé" with one button, "See all job openings". It links https://northeastern.wd1.myworkdayjobs.com/careers, the whole university board with no Bouvé filter. That host is excluded and was not contacted.
- **Why this fails the brief.** The brief asks for the unit's own standing page for faculty, staff, postdoctoral or research positions.
  - In batch 97, every accepted target was titled as a recruiting page: Open Positions, Work with Us, Careers at HGSE, Employment Opportunities, Job Openings.
  - This page is titled as an office. It carries no positions content, no faculty or staff sections and no applicant instructions of its own.
  - The footer label "Careers" shows the college points job seekers here, but the page then only forwards them to the university board.
  - Calling it `official_careers_page` / `employer` would overstate it.
- **The honest route is a parent route.**
  - It would be `shared_or_parent_route` / `parent`, with `ats_provider` "Workday" and route_url https://northeastern.wd1.myworkdayjobs.com/careers.
  - It would be cited from this HR page's body button "See all job openings". That button is in the unit's own body content, and its words qualify under rule 1.
  - It cannot be verified until the Workday host can be checked. That URL is already a `verified_board` route on the northeastern-university record.
- **If the owner rules otherwise.** If the owner decides that a unit HR page labelled "Careers" counts, the line could be accepted with this scope instead: "College's human resources office page, labelled 'Careers' in the college's own footer; its 'Work at Bouvé' button links to the university's job board. Current vacancies not verified."

### northeastern-cos: accepted

- **Link position: fine.**
  - On https://cos.northeastern.edu/, the anchor "Postdoctoral Training" is in `header.site-header > nav.site-header__navigation > ul#primary-nav`, in the sub-menu of the "Research" menu button.
  - That header is the College of Science's own site navigation. For the COS record it is the unit's own navigation, not Northeastern-wide chrome.
  - The link does not appear on the sibling college pages I read today: the Bouvé About page, the D'Amore-McKim homepage and the CSSH Policy School homepage.
- **Target: qualifies.**
  - Fetch: HTTP 200, no redirect. Title "Postdoctoral Training Program - Northeastern University College of Science", H1 "Postdoctoral Training Program".
  - The page is built to recruit postdoctoral researchers into the college:
    - an opening statement on postdocs in the six departments, with the button "View available positions";
    - a "Benefits for Postdocs" section (salary and full benefits);
    - "Who you'll be working with" (research faculty) and "Explore Research by Department";
    - an "Interested in working with us?" section whose link "Available Positions" searches postdoctoral openings on the Workday board, which was not contacted.
  - It also lists resources for current postdocs.
- **Not a fellowship or admissions programme.**
  - There is no application cycle, award, selection or cohort. The postdocs are employees, and "training program" names the college's mentoring and professional-development support.
  - That separates it from batch 97's harvard-eps rejection, whose page held postdoctoral fellowship programmes.
- **Fields.**
  - `official_careers_page` / `employer` is right: the route URL is the college's own page.
  - `ats_provider` null and `board_key` null are right: the host is cos.northeastern.edu.
  - The scope says "postdoctoral roles only", describes only the kind of page and ends "Current vacancies not verified." `verified_on`, `verification_status` and `geography_scope` match house style.
  - No Workday second item, which is correct: that host is excluded and the link is a keyword search.
- **Locator.** The proposer's locator is accurate and lets a third person find the link. It names no person, room, phone or email. I keep it unchanged.

## Held spot-checks (6 of 13)

| Held line | Proposer's reason (short) | Reviewer read (2026-12-20) | Hold right? |
|---|---|---|---|
| northeastern-biology | Body button to a Workday keyword search; host excluded | https://cos.northeastern.edu/biology/ (unchanged since batch 97, same hash). The single-page site's in-page navigation (`nav[aria-label="In Page Navigation"]`) holds only same-page anchors. In `main`, under "Interested in working with us?", the button "view openings" goes to the Workday board with `?q=biology`. Under the heading "Postdoctoral Training Program", the link "Learn more" goes to the COS postdoc page accepted above. The words "Learn more" and the paragraph above it describe the programme, not openings, so rule 1's wording test fails. "Postdoctoral Training" in the COS header is parent chrome for a department. | Yes. Lead: if the owner accepts a section heading as the link's words, the "Learn more" link could become a postdoc-only parent route to the accepted COS page. Otherwise the lead is the Workday button. |
| northeastern-mes | Same as biology | https://cos.northeastern.edu/marine-environmental-sciences/ (same hash as the proposer's). The heading here is "Postdoctoral Training Research", with "Learn More" to the COS postdoc page. The button "view open positions" goes to the Workday board with `?q=marine+science`. | Yes |
| northeastern-nursing | Bouvé footer "Careers" only | https://bouve.northeastern.edu/academics/school-of-nursing/. The school's secondary menu (in `main`) lists only programmes, Faculty and Staff, Experiential Learning, Research and Contact Us. The only recruiting link is "Careers" in the Bouvé site-wide footer (`ul#menu-footer-widget-4`). "Career Advice" in the Bouvé header is a news category. For the school, the Bouvé footer is the parent's. | Yes |
| northeastern-pt | Bouvé footer "Careers" only | The department page has the same pattern. Its secondary menu lists programmes, a clinical residency programme (a training programme for applicants), Faculty and Staff, Research, Experiential Learning, Continuing Education and Contact Us. The only recruiting link is the Bouvé footer "Careers". | Yes |
| northeastern-policyschool | Parent (CSSH) navigation only | On https://cssh.northeastern.edu/policyschool/, "Faculty Hiring" goes to the CSSH faculty-positions page. It sits only in `nav.toc.js--toc` (role dialog), the CSSH college-wide table of contents (CSSH About, People, Academics, Research, Resources), so it is parent chrome. The school's own primary navigation links "Professional Opportunities" under Resources. That page's H1 is "Professional Opportunities", and its intro calls it a forum for posting relevant job openings external to Northeastern. It is not a route to positions at the school. | Yes. Batch 97's lead stands if school-wide navigation is ever accepted. |
| northeastern-dmsb | No recruiting link on the unit's pages | On https://damore-mckim.northeastern.edu/, "Human Resources" goes to https://hr.northeastern.edu/ in the header mega menu under "Faculty & staff". Its neighbours are the intranet (login), the employee directory and ITS support, so it is a resource for current staff. The link words do not say jobs or careers. Other career links are for students: "Undergraduate career development" and "Graduate Career Center". I found no faculty or staff positions link in the header, body or footer. | Yes |

Result: 6 of 6 holds are right.

The five COS department holds (biology, chemistry, mes, physics, psychology) also stay right after the COS acceptance. Their body link to the accepted page reads "Learn more" under a programme heading, which does not meet rule 1's wording test.

## Locator overrides

The one accepted line keeps the proposer's locator. The rejected line's checked locator records what I found, but it is not for applying.

```json
{}
```

## Source corrections

No changes. Add `unit-page-northeastern-cos-home` exactly as proposed in new-sources.json: title "College of Science (Northeastern University): homepage", the standard navigation-link reuse line. `unit-page-northeastern-bouve-about` should not be added, because its line is rejected. The applier adds a new source only when an accepted line uses it.

```json
{}
```

## Reused-source reuse replacements

The batch reuses no registered sources.

```json
{}
```

## Extra-evidence corrections

```json
{}
```

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies are kept only in my session scratch folder, and only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers, emails, job titles, counts or other vacancy details are recorded in the verdicts or these notes.
