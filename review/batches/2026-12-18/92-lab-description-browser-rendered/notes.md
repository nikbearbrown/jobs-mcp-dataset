# Batch 92: lab descriptions from pages that need scripts (rendered in a browser)

The proposer ran this batch on 2026-12-18 from 17:41 to 18:16 UTC. Every page was loaded once in the desktop app's built-in browser (tab `seed`), with at most one scroll. No login, form, cookie banner or challenge was touched. No contact detail was sent in any request, and sec.gov was not fetched.

## Summary

- **Targets.** 80 record ids from 92-targets.json. At the base commit all 80 are `not_researched` with a null description.
- **Proposed: 74 lines.** 51 cite new `org-page-<id>-<page>` sources (new-sources.json); 23 reuse a source already registered at the exact cited URL (reused-sources.json). Every reused source needs its reuse line widened; the exact text is below.
- **Held: 6.** Chitnis, Image Guided Neurosurgery, Scott Rodig, Sengupta, Civic Data Design and Movement Neuroscience (Tunik). Reasons are in held.json.
- **Checks.** `python3 scripts/check_proposals.py` passes (74 lines). No git, record or dataset/sources.json change was made. No cited URL is cited by two records, and no new-source URL is already registered (checked against sources.json at the base commit, normalising scheme, `www.` and trailing slash).
- **Base commit.** `ebacda78d9a25ba9770524c324c6b37a0561bcd3`, the repo HEAD when the files were written. The batch started at `906f9034693ae8377dc6220cb2db7cd95e99f0f0`; `git diff` shows none of the 80 target records changed between the two, and the source-conflict check used the newer sources.json.

## Method

- For each target, the record's `website_url` was loaded, and a small in-page script listed the h1–h4 headings, non-empty `<p>` elements (numbered in document order) and text blocks over 80 characters. Where the homepage showed no lab-level paragraph, one same-site page it links to (About, Research, Overview) was loaded.
- Paragraph positions in locators count non-empty `<p>` elements in document order on the rendered page. Where the text sits in a Weebly/Wix/Squarespace text block, a heading element or a list, the locator says so.
- Values: one sentence starting "A" or "An", at most 25 words, facts only, no names, years, head counts or promotion; aims kept as aims. A host is named only where the cited text names it and it matches `subtype_details.host_organization_id` (Plasticity in Neurodevelopment and Reality Design: Northeastern University; Political Economy Lab, CoLab and MRL: MIT). The Chen Lab paragraph names a host but the record has none, so the value names none.
- Copy check: before leaving each page, a script compared the draft value with the rendered page text (body, meta description and title, lower-cased, punctuation dropped) and reported the longest shared run. No page text was saved to any file.

## Re-check these values (edited after the in-page copy check)

The values below were changed after the page had been left: either to break a shared run of 5+ words the check found, or to bring the sentence to 25 words or fewer. Edits only removed or reworded words; each was hand-checked against the run rule but not re-run against the page, because each page is loaded only once. A reviewer re-running the copy check on these is the main open check.

- `beth-israel-deaconess-medical-center-heng-lab`: run of 5+ broken, shortened to 25 words or fewer
- `beth-israel-deaconess-medical-center-kahn-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-david-barbie-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-jennifer-brown-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-margaret-a-shipp-lab`: run of 5+ broken, shortened to 25 words or fewer
- `dana-farber-cancer-institute-myles-brown-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-r-coleman-lindsley-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-rizwan-romee-lab`: shortened to 25 words or fewer
- `dana-farber-cancer-institute-sarah-hill-lab`: run of 5+ broken, shortened to 25 words or fewer
- `mass-general-brigham-bar-peled-lab`: shortened to 25 words or fewer
- `mass-general-brigham-genital-tract-biology-research-lab`: shortened to 25 words or fewer
- `mass-general-brigham-haobo-li-lab`: shortened to 25 words or fewer
- `mass-general-brigham-kahle-lab`: shortened to 25 words or fewer
- `mass-general-brigham-laboratory-for-bio-micro-devices`: run of 5+ broken, shortened to 25 words or fewer
- `mass-general-brigham-mansour-lab`: run of 5+ broken, shortened to 25 words or fewer
- `mass-general-brigham-ott-lab`: shortened to 25 words or fewer
- `mass-general-brigham-rahimi-lab`: shortened to 25 words or fewer
- `mass-general-brigham-stern-lab`: shortened to 25 words or fewer
- `mass-general-brigham-tesfaigzi-lab`: shortened to 25 words or fewer
- `mass-general-brigham-the-dwyer-lab`: shortened to 25 words or fewer
- `mass-general-brigham-the-hollenhorst-laboratory`: run of 5+ broken, shortened to 25 words or fewer
- `mass-general-brigham-van-galen-lab`: shortened to 25 words or fewer
- `mass-general-brigham-vazquez-garcia-laboratory`: shortened to 25 words or fewer
- `mass-general-brigham-vesela-kovacheva-lab`: run of 5+ broken
- `mit-gabrieli-lab`: run of 5+ broken
- `northeastern-university-collaborative-social-systems-lab`: run of 5+ broken
- `northeastern-university-day-laboratory`: run of 5+ broken
- `northeastern-university-hughes-lab`: shortened to 25 words or fewer
- `northeastern-university-mhealth-research-group`: run of 5+ broken
- `northeastern-university-reality-design-lab`: shortened to 25 words or fewer
- `northeastern-university-reid-lab`: run of 5+ broken, shortened to 25 words or fewer
- `northeastern-university-social-development-and-wellbeing-lab`: run of 5+ broken
- `northeastern-university-sustainability-science-lab`: run of 5+ broken, shortened to 25 words or fewer
- `northeastern-university-tian-research-laboratory`: run of 5+ broken
- `northeastern-university-vahabikashi-lab`: shortened to 25 words or fewer
- `northeastern-university-weng-laboratory`: shortened to 25 words or fewer
- `ragon-institute-of-mass-general-brigham-mit-and-harvard-ringel-lab`: shortened to 25 words or fewer
- `whitehead-institute-for-biomedical-research-li-lab`: shortened to 25 words or fewer

## Shared runs of five or more words that stay

- `harvard-university-liu-research-group`: "DNA-templated synthesis, protein evolution" (5 normalised words) joins two of the page's research-area names; they are subject terms.
- `dana-farber-cancer-institute-ravindra-uppaluri-lab`: "head and neck squamous cell (carcinoma)" (5) is a disease name.
- `mit-dusp-colab`: "Department of Urban Studies and Planning" (6) is a proper name.

## Pages loaded, section used

| Record | Page cited (final URL) | Loaded (UTC) | Section used | Longest shared run at check |
|---|---|---|---|---|
| `beth-israel-deaconess-medical-center-heng-lab` | https://research.bidmc.org/janheng | 17:41 | Home page, first paragraph under the heading "Bridging the gap between molecular biology and clinical utility" (the third non-empty <p> in document order), beginning "Our research programs" | see above if listed; otherwise 4 or fewer |
| `beth-israel-deaconess-medical-center-kahn-lab` | https://research.bidmc.org/barbara-kahn | 17:42 | Home page, the sentence set as an H2 heading under the H1 "Welcome to the Kahn Lab!", beginning "At The Kahn", together with the H4 list items under the heading "Our research interests include:" (headings, not <p> elements) | see above if listed; otherwise 4 or fewer |
| `beth-israel-deaconess-medical-center-snyder-lab` | https://research.bidmc.org/brian-snyder | 17:42 | Home page, first body paragraph under the H3 heading "Snyder Orthopaedic Biomechanics and Imaging Research Group" (below the H2 "Team"; the second non-empty <p>), beginning "Under the leadership" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-charlotta-lindvall-lab` | https://lindvalllab.dana-farber.org/ | 17:42 | Home page, first text block under the H2 heading "Welcome to The Lindvall Lab" (in a text block, not a <p> element), beginning "Our research focuses" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-david-barbie-lab` | https://labs.dana-farber.org/barbielab/ | 17:43 | Home page, second non-empty paragraph under the H1 heading "Barbie Lab" (the first is the welcome line), beginning "Our laboratory is" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-david-liu-lab` | https://liulab.dana-farber.org/ | 17:43 | Home page, text block under the H2 heading "Mission" (in a text block, not a <p> element), beginning "To improve patient" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-gabriel-griffin-lab` | homepage https://griffin-lab.dana-farber.org/ at 17:43 (tagline only); then https://griffin-lab.dana-farber.org/research.html | 17:43 | Research page (linked from the homepage, whose rendered body has only a tagline), first and second text blocks under the heading "Research in the Griffin Lab" (text blocks, not <p> elements), beginning "Our lab seeks" and "To achieve this" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-haribabu-arthanari-lab` | https://labs.dana-farber.org/artlab/ | 17:44 | Home page, first paragraph under the H1 heading "Welcome to the Arthanari Lab", beginning "Protein-Protein Interactions (PPIs)" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-jennifer-brown-lab` | https://labs.dana-farber.org/brownlab/ | 17:44 | Home page, first two list items under the H3 heading "Our Mission" (below the H1 "CLL Center Biorepository and Translational Laboratory"), beginning "To achieve cure" and "To better understand" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-kai-wucherpfennig-lab` | https://labs.dana-farber.org/t-cells-treating-cancer/ | 17:44 | Home page, first paragraph under the H3 heading "Innovative Research in Cancer Immunology", beginning "We study the" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-margaret-a-shipp-lab` | https://shipplab.dana-farber.org/ | 17:44 | Home page, first text block under the H2 heading "Welcome to the Shipp Lab" (in a text block, not a <p> element), beginning "The Shipp Laboratory" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-myles-brown-lab` | https://labs.dana-farber.org/mylesbrownlab/ | 17:45 | Home page, first paragraph under the H2 heading "Center for Functional Cancer Epigenetics", beginning "The focus of" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-r-coleman-lindsley-lab` | https://labs.dana-farber.org/lindsleylab/ | 17:45 | Home page, first body paragraph under the H1 heading "Welcome to the Lindsley Lab" (the fourth non-empty <p>; the first three are link lines), beginning "The Lindsley Lab" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-ravindra-uppaluri-lab` | https://uppalurilab.dana-farber.org/ | 17:45 | Home page, first and second text blocks under the H2 heading "Uppaluri Lab for Head and Neck Cancer Research" (text blocks, not <p> elements), beginning "The goal of" and "We study the" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-rizwan-romee-lab` | https://romeelab.dana-farber.org/ | 17:46 | Home page, first text block under the H2 heading "Welcome to the Romee Lab for Immune Cell Gene Manipulation and Therapy" (in a text block, not a <p> element), beginning "Research focus of" | see above if listed; otherwise 4 or fewer |
| `dana-farber-cancer-institute-sarah-hill-lab` | https://hilllab.dana-farber.org/ | 17:46 | Home page, third and fourth text blocks under the H2 heading "Welcome to the Hill Lab" (text blocks, not <p> elements), beginning "In pursuit of" and "We utilize molecular/cellular" | see above if listed; otherwise 4 or fewer |
| `harvard-chen-lab` | https://www.insitubiology.org/ | 17:46 | Home page, tenth non-empty paragraph (the first after the nine dated news items), under the H4 heading "We are interested in decoding the spatial organization and temporal dynamics of complex tissues." (below the H1 "Featured Publications"), beginning "Our laboratory, at" | see above if listed; otherwise 4 or fewer |
| `harvard-university-liu-research-group` | https://www.liugroup.us/ | 17:47 | Home page, the H2 heading under the H1 "THE LIU LAB", beginning "Creatively integrating chemistry", together with the first paragraph, beginning "We conduct research", and the three H4 research-area headings that follow it | see above if listed; otherwise 4 or fewer |
| `harvard-whited-lab` | homepage https://www.whitedlab.com/ at 17:47 (tagline only); then https://www.whitedlab.com/about.html | 17:47 | About page (linked from the homepage, whose rendered body has only a tagline), first text block under the H2 heading "EXPLORING THE BASIC BIOLOGY OF SALAMANDER LIMB REGENERATION" (in a text block, not a <p> element), beginning "Humans and other" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-bar-peled-lab` | homepage https://www.barpeledlab.org/ at 17:47 (tagline only); then https://www.barpeledlab.org/research | 17:48 | Research page (linked from the homepage, whose rendered body has only a tagline), the block quotation under the H1 heading "research", beginning "Research in our" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-borges-lab` | https://borgeslab.mgh.harvard.edu/ | 17:48 | Home page, the H3 heading "Our lab investigates how innate immunity impacts transplant outcomes" together with the third non-empty paragraph, beginning "We develop innovative" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-cynthia-morton-lab` | https://mortonlab.bwh.harvard.edu/ | 17:48 | Home page, third non-empty paragraph under the H1 heading "Welcome to Morton Laboratory!", beginning "At the Morton" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-genital-tract-biology-research-lab` | https://fichorovalab.bwh.harvard.edu/ | 17:49 | Home page, second and third non-empty paragraphs under the H1 heading "OUR MISSION", beginning "To advance medical" and "To improve reproductive" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-haobo-li-lab` | homepage https://lilab.mgh.harvard.edu/ at 17:49 (keywords only); then https://lilab.mgh.harvard.edu/research/ | 17:49 | Research page (linked from the homepage, whose rendered body has only keywords), the "Research topics:" list (first to fourth non-empty paragraphs) under the H1 heading "Research" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-hwang-lab` | https://whwanglab.mgh.harvard.edu/ | 17:49 | Home page, fifth non-empty paragraph (the first body paragraph after the four items under the H3 heading "RECENT HIGHLIGHTS"; site heading "Laboratory for Spatial and Systems Oncology"), beginning "The Hwang Laboratory" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-jan-lab` | https://www.janlabmgh.org/ | 17:50 | Home page, the text block set in an H4 element under the H1 heading "Welcome to the Jan Lab", beginning "We use targeted" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-kahle-lab` | https://www.kahlelab.com/ | 17:50 | Home page, second and third non-empty paragraphs under the H1 heading "About Our Research", beginning "The Kahle Lab" and "We are interested" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-laboratory-for-bio-micro-devices` | homepage https://jonaslab.bwh.harvard.edu/ at 17:51 (no paragraph text); then https://jonaslab.bwh.harvard.edu/research/ | 17:51 | Research page (linked from the homepage, whose rendered body has no paragraph text), first paragraph under the H1 heading "Research", beginning "Our lab is" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-lai-lab` | homepage https://www.lai-lab.com/ at 17:51 (tagline and contact block only); then https://www.lai-lab.com/research | 17:51 | Research page (linked from the homepage, whose rendered body has only a tagline and contact block), the H4 heading beginning "Cutting-edge pulmonary research", together with the project headings under the H1 "Our Projects" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-mansour-lab` | homepage https://mansourlab.com/ at 17:51 (headings only); then https://mansourlab.com/research/ | 17:51 | Research page (linked from the homepage, whose rendered body has only headings), the H1 heading beginning "The Mansour Lab Explores", together with the first paragraph, beginning "Our goals are" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-neuroscience-statistics-research-lab` | https://www.neurostat.mit.edu/ | 17:52 | Home page, third non-empty paragraph under the H1 heading "Welcome to NSRL @ MIT" (after the "RESEARCH" and "Neural Signal Processing Algorithms" label lines), beginning "Recent technological and" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-ogino-lab` | https://oginolab.bwh.harvard.edu/ | 17:52 | Home page, fourth non-empty paragraph, beginning "After contributing to" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-ott-lab` | homepage https://ottlab.org/ at 17:52 (title only); then https://ottlab.org/our-science | 17:52 | Our Science page (linked from the homepage, whose rendered body has only the title), first paragraph under the H1 heading "OTT LAB", beginning "Mutations in cancer" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-rahimi-lab` | https://www.rahimi-lab.com/ | 17:53 | Home page, first paragraph under the H2 heading "Welcome to the Rahimi Lab", beginning "Type 2 immunity" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-rezende-lab` | https://rezendelab.bwh.harvard.edu/ | 17:53 | Home page, third and fourth non-empty paragraphs, beginning "THE GUT-BRAIN CONNECTION" and "A shift in" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-sen-lab` | https://senlab.mgh.harvard.edu/ | 17:53 | Home page, first paragraph under the H3 heading "Epigenetic Regulation of Immune Dysfunction", beginning "Dysfunction of the" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-shin-lab` | homepage https://www.suryonshin.com/ at 17:54 (news items only); then https://www.suryonshin.com/research-1 | 17:54 | Research page (linked from the homepage, whose rendered body has only news), third non-empty paragraph under the H2 heading "Shin Laboratory", beginning "The Shin Lab" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-solt-laboratory` | https://www.soltlab.com/ | 17:54 | Home page, sixth non-empty paragraph, under the H3 heading "How does general anesthesia work?", beginning "Our research focuses" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-stern-lab` | homepage https://sternlab.bwh.harvard.edu/ at 17:55 (tagline only); then https://sternlab.bwh.harvard.edu/research/ | 17:55 | Research page (linked from the homepage, whose rendered body has only a tagline), second non-empty paragraph under the H1 heading "RESEARCH", beginning "We focus on" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-stott-lab` | https://stottlab.massgeneral.org/ | 17:55 | Home page, second non-empty paragraph under the H2 heading "THE STOTT LABORATORY", beginning "The Stott laboratory" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-tesfaigzi-lab` | homepage https://tesfaigzi.bwh.harvard.edu/ at 17:55 (address block only); then https://tesfaigzi.bwh.harvard.edu/overview/ | 17:56 | Overview page (linked from the homepage, whose rendered body has only an address block), first and second paragraphs under the H1 heading "WHAT WE DO", beginning "We try to" and "The mission of" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-the-dwyer-lab` | https://dwyerlab.bwh.harvard.edu/ | 17:56 | Home page, fourth non-empty paragraph, beginning "Mast cells are" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-the-hollenhorst-laboratory` | https://hollenhorst.bwh.harvard.edu/ | 17:56 | Home page, second non-empty paragraph, beginning "We are driven" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-the-laboratory-for-emotion-and-social-neuroscience` | https://holtlab.wixsite.com/esnlab | 17:56 | Home page, rich-text block under the H1 heading "Emotion & Social Neuroscience Lab", after the director line (in a text block, not a <p> element), beginning "Welcome to the" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-translational-neuro-oncology-lab` | https://cahill.mgh.harvard.edu/ | 17:57 | Home page, the text block set in an H1 element below the H2 "CAHILL LAB" and the line "Translational Neuro-Oncology", beginning "We aim to" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-van-galen-lab` | https://vangalenlab.org/ | 17:57 | Home page, fourth non-empty paragraph, beginning "Hematopoietic stem cells" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-vazquez-garcia-laboratory` | https://ivazquez.github.io/ | 17:57 | Home page, second non-empty paragraph under the H1 heading "Vazquez-Garcia Lab", beginning "Our lab is" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-vesela-kovacheva-lab` | https://kovachevalab.bwh.harvard.edu/ | 17:58 | Home page, second non-empty paragraph, beginning "Our lab uses" | see above if listed; otherwise 4 or fewer |
| `mass-general-brigham-wein-lab` | homepage https://weinlab.mgh.harvard.edu/ at 17:58 (template text only); then https://weinlab.mgh.harvard.edu/research-projects/ | 17:58 | Research Projects page (linked from the homepage, whose rendered body has only template text), first paragraph under the H2 heading "Research Projects", beginning "In our aging" | see above if listed; otherwise 4 or fewer |
| `mit-dusp-colab` | homepage https://www.colab.mit.edu/ at 17:58 (no lab-level paragraph); then https://www.colab.mit.edu/about | 17:59 | About page (linked from the homepage), first paragraph under the H1 heading "About Us", beginning "The Community Innovators" | see above if listed; otherwise 4 or fewer |
| `mit-dusp-political-economy-lab` | https://www.politicaleconomylab.mit.edu/ | 17:59 | Home page, first paragraph under the H1 heading "ABOUT", beginning "A research group" | see above if listed; otherwise 4 or fewer |
| `mit-gabrieli-lab` | https://gablab.mit.edu/ | 17:59 | Home page, second non-empty paragraph (which repeats the H2 heading above it), beginning "Our goal is" | see above if listed; otherwise 4 or fewer |
| `mit-jones-lab-at-mit` | https://www.thejoneslaboratory.com/ | 17:59 | Home page, first paragraph under the H4 heading "Computational Cancer Systems Biology", beginning "We are an" | see above if listed; otherwise 4 or fewer |
| `mit-laboratory-for-multiscale-regenerative-technologies` | homepage https://lmrt.mit.edu/ (redirected to https://www.lmrt.mit.edu/) at 18:00 (no lab-level paragraph); then https://www.lmrt.mit.edu/research | 18:00 | Research page (linked from the homepage), first and second paragraphs under the H1 heading "OUR FOCUS: TINY TECHNOLOGIES AND HUMAN HEALTH", beginning "The worlds of" and "In our laboratory" | see above if listed; otherwise 4 or fewer |
| `mit-mrl` | https://mrl.mit.edu/ | 18:00 | Home page, the site-footer paragraph after the address block, beginning "The mission of" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-collaborative-social-systems-lab` | https://www.christophriedl.net/ | 18:00 | Home page, first text block of the main content (in a font element, not a <p> element), beginning "Digital business transformation" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-day-laboratory` | https://daylab.northeastern.edu/ | 18:01 | Home page, second and third non-empty paragraphs under the H2 heading "Investigating the molecular role of G quadruplex DNA in genome stability and human disease", beginning "Our lab studies" and "We use a" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-ebong-laboratory` | https://ebonglab.org/ | 18:01 | Home page, second non-empty paragraph under the H3 heading "Welcome", beginning "In vascular regions" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-hughes-lab` | https://hugheslab.squarespace.com/ | 18:01 | Home page, first paragraph under the H1 heading "WELCOME TO THE HUGHES LAB", beginning "We explore the" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-mattos-laboratory` | https://mattoslab.sites.northeastern.edu/ | 18:02 | Home page, first paragraph under the H2 heading "Our Mission", beginning "Understanding structural and" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-mhealth-research-group` | https://www.mhealthgroup.org/ | 18:02 | Home page, first non-empty paragraph, beginning "The mHealth Research" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-plasticity-in-neurodevelopment-lab` | https://www.plasticityinneurodevelopmentlab.com/ | 18:02 | Home page, the text block set in an H3 element under the H1 heading "Welcome!", beginning "We’re a developmental" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-reality-design-lab` | https://realitydesign.sites.northeastern.edu/ | 18:03 | Home page, first non-empty paragraph, beginning "The Reality Design", together with the two items under the H3 heading "Research Focus:" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-reid-lab` | https://reid-lab.com/ | 18:03 | Home page, second non-empty paragraph under the H2 heading "Research on Early & Integrated Development", beginning "Led by Dr.", together with the third, under the H2 heading "Toward Brighter Futures", beginning "Our mission is" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-saavedra-laboratory-of-host-microbe-interactions` | https://www.saavedralab.com/ | 18:03 | Home page, first paragraph under the H1 heading "Laboratory of Cell Death & Immune Responses", beginning "Our research is" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-social-development-and-wellbeing-lab` | https://www.socialdevlab.com/ | 18:03 | Home page, first paragraph under the H2 heading "The Social World of Teens" (below the H1 "Adolescent Development in a Social World"), beginning "Our work centers" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-sustainability-science-lab` | homepage https://www.sustainabilitysciencelab.org/ at 18:04 (contact block and navigation only); then https://www.sustainabilitysciencelab.org/research.html | 18:04 | Research page (linked from the homepage, whose rendered body has only a contact block), first text block under the H2 heading "Research" (in a text block, not a <p> element), beginning "The Sustainability Science" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-technology-equity-and-accessibility-lab` | https://tealab.sites.northeastern.edu/ | 18:04 | Home page, first non-empty paragraph (above the H2 heading "Featured Projects"), beginning "At the Technology," | see above if listed; otherwise 4 or fewer |
| `northeastern-university-tian-research-laboratory` | https://tianlab.sites.northeastern.edu/ | 18:04 | Home page, first paragraph under the H2 heading "Research Interests" (below the H1 "Welcome to the Tian Research Lab"), beginning "Our research is" | see above if listed; otherwise 4 or fewer |
| `northeastern-university-vahabikashi-lab` | https://www.vahabikashilab.com/ | 18:04 | Home page, third non-empty paragraph under the H3 heading "Who We Are" (after the "Our Research Focus" label line), beginning "Our lab operates", together with the three goal lines that follow it | see above if listed; otherwise 4 or fewer |
| `northeastern-university-weng-laboratory` | https://wenglab.net/ | 18:05 | Home page, first paragraph under the H3 heading "Overview", beginning "Early plants began" | see above if listed; otherwise 4 or fewer |
| `ragon-institute-of-mass-general-brigham-mit-and-harvard-ringel-lab` | https://www.ringel-lab.org/ | 18:05 | Home page, second non-empty paragraph (the first body paragraph, after the affiliation line), beginning "We investigate crosstalk"; the nearest heading, which follows it, is the H3 "Molecular adaptations in immune cells enabling function under stress" | see above if listed; otherwise 4 or fewer |
| `whitehead-institute-for-biomedical-research-jain-lab` | https://www.ajainlab.org/ | 18:05 | Home page, third non-empty paragraph, under the H1 heading "How do cells stay organized?", beginning "We study how" | see above if listed; otherwise 4 or fewer |
| `whitehead-institute-for-biomedical-research-li-lab` | https://lilab.wi.mit.edu/ | 18:05 | Home page, second non-empty paragraph, under the H1 heading "Multicellular Information Processing", beginning "Living tissues are" | see above if listed; otherwise 4 or fewer |

Held pages: Chitnis homepage https://www.tanujachitnis-tnrc.org/ and /lab at 17:48; Image Guided Neurosurgery homepage https://golbylab.bwh.harvard.edu/ and /projects/ at 17:50; Scott Rodig homepage https://ciopath.dfci.harvard.edu/ at 17:53; Sengupta homepage https://www.cetbwh.org/ at 17:54; Civic Data Design homepage https://civicdatadesignlab.mit.edu/ at 17:58; Tunik https://www.northeastern.edu/tuniklab/ at 18:02, final URL https://tuniklab.sites.northeastern.edu/ (a moved-site notice).

## Linked pages: curl check

For the 15 proposals that cite a linked same-site page rather than the `website_url`, the release note says scripts were needed on the homepage, not on the cited page. A curl check at 18:09 UTC (generic browser User-Agent, no contact details) found this on the cited pages without scripts:

- https://griffin-lab.dana-farber.org/research.html: text in 2 Weebly text blocks, 0 long <p>
- https://www.whitedlab.com/about.html: text in 2 Weebly text blocks, 0 long <p>
- https://www.barpeledlab.org/research: 3 long <p>
- https://lilab.mgh.harvard.edu/research/: 0 long <p>, 0 text blocks
- https://jonaslab.bwh.harvard.edu/research/: 1 long <p>
- https://www.lai-lab.com/research: 4 long <p>
- https://mansourlab.com/research/: 3 long <p>
- https://ottlab.org/our-science: 4 long <p>
- https://www.suryonshin.com/research-1: 9 long <p>
- https://sternlab.bwh.harvard.edu/research/: 4 long <p>
- https://tesfaigzi.bwh.harvard.edu/overview/: 2 long <p>
- https://weinlab.mgh.harvard.edu/research-projects/: 5 long <p>
- https://www.colab.mit.edu/about: 9 long <p>
- https://www.lmrt.mit.edu/research: 20 long <p>
- https://www.sustainabilitysciencelab.org/research.html: text in 8 Weebly text blocks, 0 long <p>

So most of these linked pages are readable without scripts; only the homepages needed the browser. The browser reading is what the locator cites.

## Reused sources: current and widened reuse lines

- `lab-loc-beth-israel-deaconess-medical-center-heng-lab` (https://research.bidmc.org/janheng, cited by `beth-israel-deaconess-medical-center-heng-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-beth-israel-deaconess-medical-center-kahn-lab` (https://research.bidmc.org/barbara-kahn, cited by `beth-israel-deaconess-medical-center-kahn-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page heading sentence and research-interest list named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-harvard-university-liu-research-group` (https://www.liugroup.us/, cited by `harvard-university-liu-research-group`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page H2 heading, paragraph and research-area headings named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-site-mass-general-brigham-borges-lab` (https://borgeslab.mgh.harvard.edu/, cited by `mass-general-brigham-borges-lab`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page H3 heading and paragraph named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-genital-tract-biology-research-lab` (https://fichorovalab.bwh.harvard.edu/, cited by `mass-general-brigham-genital-tract-biology-research-lab`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraphs named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-kahle-lab` (https://www.kahlelab.com/, cited by `mass-general-brigham-kahle-lab`)
  - Current: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."
  - Widened: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraphs named in the locator, read in a browser); no street address, room, other page text, contact details or media."
- `lab-loc-mass-general-brigham-rahimi-lab` (https://www.rahimi-lab.com/, cited by `mass-general-brigham-rahimi-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-site-mass-general-brigham-rezende-lab` (https://rezendelab.bwh.harvard.edu/, cited by `mass-general-brigham-rezende-lab`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraphs named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-solt-laboratory` (https://www.soltlab.com/, cited by `mass-general-brigham-solt-laboratory`)
  - Current: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."
  - Widened: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraph named in the locator, read in a browser); no street address, room, other page text, contact details or media."
- `lab-site-mass-general-brigham-the-dwyer-lab` (https://dwyerlab.bwh.harvard.edu/, cited by `mass-general-brigham-the-dwyer-lab`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraph named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-the-hollenhorst-laboratory` (https://hollenhorst.bwh.harvard.edu/, cited by `mass-general-brigham-the-hollenhorst-laboratory`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraph named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-the-laboratory-for-emotion-and-social-n` (https://holtlab.wixsite.com/esnlab, cited by `mass-general-brigham-the-laboratory-for-emotion-and-social-neuroscience`)
  - Current: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - Widened: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraph named in the locator, read in a browser); no other page text or media."
- `lab-site-mass-general-brigham-vesela-kovacheva-lab` (https://kovachevalab.bwh.harvard.edu/, cited by `mass-general-brigham-vesela-kovacheva-lab`)
  - Current: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."
  - Widened: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; a short paraphrased self-description (Home page paragraph named in the locator, read in a browser); no street address, room, other page text, contact details or media."
- `lab-loc-mit-gabrieli-lab` (https://gablab.mit.edu/, cited by `mit-gabrieli-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-mit-mrl` (https://mrl.mit.edu/, cited by `mit-mrl`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page footer paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-ebong-laboratory` (https://ebonglab.org/, cited by `northeastern-university-ebong-laboratory`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-plasticity-in-neurodevelopme` (https://www.plasticityinneurodevelopmentlab.com/, cited by `northeastern-university-plasticity-in-neurodevelopment-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page H3 text block named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-reid-lab` (https://reid-lab.com/, cited by `northeastern-university-reid-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraphs named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-social-development-and-wellb` (https://www.socialdevlab.com/, cited by `northeastern-university-social-development-and-wellbeing-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-tian-research-laboratory` (https://tianlab.sites.northeastern.edu/, cited by `northeastern-university-tian-research-laboratory`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-northeastern-university-vahabikashi-lab` (https://www.vahabikashilab.com/, cited by `northeastern-university-vahabikashi-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph and goal lines named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-ragon-institute-of-mass-general-brigham-mit-and-h-3` (https://www.ringel-lab.org/, cited by `ragon-institute-of-mass-general-brigham-mit-and-harvard-ringel-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."
- `lab-loc-whitehead-institute-for-biomedical-research-li-lab` (https://lilab.wi.mit.edu/, cited by `whitehead-institute-for-biomedical-research-li-lab`)
  - Current: "Lab location city and state only; no street address, room, phone or other page text."
  - Widened: "Lab location city and state, and a short paraphrased self-description (Home page paragraph named in the locator, read in a browser), only; no street address, room, phone or other page text."

## Other points for the reviewer

- **Sengupta Lab: held, not proposed.** The site at the record's `website_url` presents itself as a Center for Engineered Therapeutics and never names Sengupta (checked on the rendered page). The record-to-site link needs confirming before any description.
- **Saavedra:** the page's H1 names the lab "Laboratory of Cell Death & Immune Responses", not the record's display name. The value describes what the page says; the name difference is in `ambiguity`.
- **Movement Neuroscience (Tunik):** the `website_url` now leads to a moved-site notice pointing at https://movementneurosciencelab.sites.northeastern.edu/. The record's URL needs review; the new site was not read.
- **Chitnis:** the only descriptive text is a first-person quotation from the lab head, which the rules exclude.
- **Heading, list or text-block locators** (no ordinary `<p>`): Kahn (H2 sentence and H4 list), Jennifer Brown (mission list), Lai (H4 heading and project headings), Haobo Li (research-topics list), Liu group (H2 and area headings), Jan (H4 text block), Cahill (H1 text block), Borges and Mansour (heading plus paragraph), Plasticity (H3 text block), Reality Design and Vahabikashi (paragraph plus list or goal lines), and the Weebly/Wix text blocks named in their locators. Their reuse lines name the heading or list text.
- **MRL:** the cited paragraph is in the site footer; it is the only lab-level description the homepage renders.
- **Jennifer Brown:** the page never spells out CLL; the value keeps the abbreviation.
- **Redirects and trailing slashes:** LMRT (`lmrt.mit.edu` → `www.lmrt.mit.edu`), Jones and Saavedra (the browser added a trailing slash); the release notes give the final URL.
- **Display names with stray whitespace** ("Sustainability    ​Science Lab", "Hughes  Lab") were collapsed in new-source titles.

## Corrections after review

Both reviewers found that the cited text is in the served HTML of every cited page, so "scripts required; curl showed no paragraph text" was wrong for these lines. Each line's `release_or_version` in proposals.jsonl now carries the reviewers' corrected text, and locators were replaced where a reviewer gave an override. The earlier holds that sent these labs to a browser pass came from an HTML parser that missed the text, not from pages that need scripts.
