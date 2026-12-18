# Batch 91: lab `description` from a later paragraph or another same-site page

Proposer run on 2026-12-18. Base commit `906f9034693ae8377dc6220cb2db7cd95e99f0f0` (HEAD at write time, = origin/main). No git, record or dataset/sources.json changes were made.

## Summary

- **Targets:** 63 (91-targets.json). **Proposed: 39.** **Held: 24** (1 of them script-rendered; 3 kept held without fetching for identity/host conflicts; 1 HTTP 000 after one retry).
- New sources: 26. Reused registered sources: 13 (each needs its reuse line widened; exact text below). No URL is cited twice.
- `python3 scripts/check_proposals.py` passes (39 candidate lines).
- All proposed records are `not_researched` with a null description at the base commit.

## Method

- Fetched with curl, generic desktop Chrome User-Agent, no contact details in any header, no browser, no sec.gov. ~0.4 s between requests.
- Bot-check scan: no page had 'Just a moment', cf-chl, sgcaptcha or 'verify you are human'. 'captcha'/'recaptcha' hits on Squarespace, Wix and WordPress pages are form widgets or site settings, not gates.
- Paragraph positions count `p` elements with text outside nav, header and footer ("paragraph of body text"). Headings are the nearest h1–h4 above. Parsed with `python3 -I` in the scratch folder.
- Mostly the record's own homepage was used: the earlier holds were about a linked About/Research page or the homepage's opening, while a later homepage paragraph (or the homepage itself) describes the lab. Where a different same-site page was used it is said below.
- Copy check: each value against the whole visible page text (tags, scripts and styles removed; hyphens and slashes split; '&' read as 'and'). Only one value shares a run of 5+ words (see below).
- The three mol.bio faculty pages (Diaz Cuadros, Orefice, Ruvkun), earlier HTTP 521, returned HTTP 200 on the one allowed retry. The Wei lab (HTTP 000 earlier) again gave HTTP 000 and is held.

## Fetch log (UTC, 2026-12-18)

| Key | HTTP | Final URL | Redirects | Time | sha256 prefix |
|---|---|---|---|---|---|
| dana-farber-cancer-institute-rameen-beroukhim-lab | 200 | https://beroukhimlab.org/ | 0 | 17:40:52 | c6dec3053e215777 |
| harvard-university-woo-research-group | 200 | https://www.woolab.org/ | 0 | 17:40:54 | b38a941d6604117c |
| harvard-university-xu-research-lab-topoxu-lab | 200 | https://topo.chemistry.harvard.edu/ | 0 | 17:40:54 | c63421e598ca92d1 |
| mass-general-brigham-diaz-cuadros-lab | 200 | https://mol.bio/faculty/3217 | 0 | 17:40:56 | 9e3b0eb1882ded5d |
| mass-general-brigham-drug-use-lab | 200 | https://druguselab.bwh.harvard.edu/ | 0 | 17:40:57 | 2343b0d3b5f4b045 |
| mass-general-brigham-feany-lab | 200 | https://feany-lab.bwh.harvard.edu/ | 0 | 17:41:00 | 1c29077bec515de0 |
| mass-general-brigham-gazzaniga-lab | 200 | https://www.gazzanigalab.org/ | 0 | 17:41:00 | 32fb06a9da675f1f |
| mass-general-brigham-hamed-khalili-lab | 200 | https://www.hkhalili.com/ | 0 | 17:41:01 | e8375be9b185a798 |
| mass-general-brigham-kean-lab | 200 | https://www.ctsilab.com/ | 0 | 17:41:02 | 4d750245fba5bf55 |
| mass-general-brigham-morris-lab | 200 | https://morrislab.io/ | 0 | 17:41:02 | 4d2f845ab3e38003 |
| mass-general-brigham-neural-prosthetic-lab | 200 | https://friedlab.mgh.harvard.edu/ | 0 | 17:41:04 | 466db1050a0da13c |
| mass-general-brigham-neurorehabilitation-lab | 200 | https://neurorehablab.org/ | 1 | 17:41:07 | 2f3dd98cfc919858 |
| mass-general-brigham-orefice-lab | 200 | https://mol.bio/faculty/2680 | 0 | 17:41:14 | f4b4ab96cd73c481 |
| mass-general-brigham-ruvkun-lab | 200 | https://mol.bio/faculty/268 | 0 | 17:41:14 | 485cfae8c70e7b35 |
| mass-general-brigham-serrano-pozo-lab | 200 | https://www.serranopozolab.org/ | 0 | 17:41:15 | 29407b2dbe9594b3 |
| mass-general-brigham-soumya-raychauduhuri-lab | 200 | https://raychaudhurilab.broadinstitute.org/ | 0 | 17:41:16 | a21d54df114e4fe1 |
| mass-general-brigham-surgical-imaging-and-mechatronics-sim-lab | 200 | https://simlab.bwh.harvard.edu/ | 0 | 17:41:17 | 9cf2e6eb162094d5 |
| mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | 200 | https://www.drcrlab.com/ | 0 | 17:41:17 | a8da8a8a0478a08b |
| mass-general-brigham-the-petti-lab | 200 | https://pettilab.mgh.harvard.edu/ | 0 | 17:41:18 | f0c2fbeb43379c62 |
| mass-general-brigham-the-wei-lab | 000 | https://kevinweilab.com/ | 0 | 17:41:26 | none |
| mass-general-brigham-walt-lab | 200 | https://waltlab.bwh.harvard.edu/ | 0 | 17:41:26 | 0b0529e0aa14f74f |
| mit-chakraborty-lab | 200 | https://chakrabortygroup.mit.edu/ | 0 | 17:41:29 | fd0742f0ccb7bc33 |
| mit-d-lab | 200 | https://d-lab.mit.edu/ | 0 | 17:41:30 | b523ba0fa364c7d8 |
| mit-lincoln-lab | 200 | https://www.ll.mit.edu/ | 0 | 17:41:31 | 6447c7bc647c92ea |
| mit-media-lab-biomechatronics | 200 | https://www.media.mit.edu/groups/biomechatronics/overview/ | 0 | 17:41:31 | 2090b43ffbb8d43e |
| mit-media-lab-city-science | 200 | https://www.media.mit.edu/groups/city-science/overview/ | 0 | 17:41:32 | af1030d61041566c |
| mit-media-lab-critical-matter | 200 | https://www.media.mit.edu/groups/critical-matter/overview/ | 0 | 17:41:33 | bca2bc48c5e9f0fc |
| mit-media-lab-lifelong-kindergarten | 200 | https://www.media.mit.edu/groups/lifelong-kindergarten/overview/ | 0 | 17:41:33 | bb1097c8a2b55888 |
| mit-media-lab-sculpting-evolution | 200 | https://www.media.mit.edu/groups/sculpting-evolution/overview/ | 0 | 17:41:34 | 48303693a3982f36 |
| mit-sloan-behavioral-lab | 200 | https://mitsloan.mit.edu/centers-initiatives/behavioral-research-lab/about | 0 | 17:41:34 | 3442de33ce7d8ff9 |
| northeastern-university-altin-yavuzarslan-engineered-living-systems-lab | 200 | https://altinyavuzarslanlab.sites.northeastern.edu/ | 0 | 17:41:35 | 98a3eb05d0022113 |
| northeastern-university-aramaki-lab | 200 | https://aramakilab.sites.northeastern.edu/ | 0 | 17:41:36 | 590b4d9466ee365b |
| northeastern-university-autonomy-and-intelligence-laboratory | 200 | https://neu-autonomy.github.io/lab_website/ | 0 | 17:41:37 | 7be0f92c0f7a08d2 |
| northeastern-university-biointeractive-design-laboratory | 200 | https://biointeractive.lab.northeastern.edu/ | 0 | 17:41:39 | 1ca8c9c2c4391ba5 |
| northeastern-university-booth-lab | 200 | https://boothlab.sites.northeastern.edu/ | 0 | 17:41:40 | 420137295f545b0a |
| northeastern-university-bowen-laboratory | 200 | https://jb2032.wixsite.com/bowenlab | 0 | 17:41:41 | 4e69f4efbb3e83ef |
| northeastern-university-copos-laboratory | 200 | https://calinacopos.github.io/ | 0 | 17:41:42 | d18a568fb7466293 |
| northeastern-university-dai-lab | 200 | https://dai-lab.sites.northeastern.edu/ | 0 | 17:41:43 | 644a8c3e64688b7d |
| northeastern-university-developmental-neuropsychobiology-laboratory | 200 | https://brenhouse.lab.northeastern.edu/about/ | 0 | 17:41:44 | c927181bd350329d |
| northeastern-university-earth-surface-systems-lab | 200 | https://munoz.sites.northeastern.edu/ | 1 | 17:41:45 | 3e45a18114fa1cf7 |
| northeastern-university-geisinger-laboratory | 200 | https://geisingerlab.sites.northeastern.edu/ | 0 | 17:41:46 | c02b0f30eaa26ffa |
| northeastern-university-generative-ai-research-group | 200 | https://genairesearch.sites.northeastern.edu/ | 0 | 17:41:47 | 3e55ab1b30492bf4 |
| northeastern-university-ionescu-laboratory | 200 | https://ionesculab.sites.northeastern.edu/ | 0 | 17:41:48 | 4373b889b4607aec |
| northeastern-university-language-acquisition-and-brain-laboratory | 200 | https://qlab.sites.northeastern.edu/ | 0 | 17:41:49 | 3b3ee2b1f8205f9c |
| northeastern-university-language-and-mind-lab | 200 | https://berentlab.sites.northeastern.edu/ | 1 | 17:41:50 | bf241bf6bde543af |
| northeastern-university-lopez-research-group-computational-photochemistry | 200 | https://lopez.sites.northeastern.edu/ | 0 | 17:41:51 | f15febcd825c706f |
| northeastern-university-marine-evolutionary-genomics-lab | 200 | https://www.remygatins.com/ | 0 | 17:41:52 | 8c9f48216f9737eb |
| northeastern-university-mig-lab | 200 | https://miglab.sites.northeastern.edu/ | 0 | 17:41:52 | 3597502d180a10a8 |
| northeastern-university-mind-lab-music-imaging-and-neural-dynamics | 200 | https://mindlab.sites.northeastern.edu/ | 0 | 17:41:53 | b89e588dc4570008 |
| northeastern-university-neurai-lab | 200 | https://neurai.sites.northeastern.edu/ | 0 | 17:41:54 | 05fa37ca3ea9c716 |
| northeastern-university-ondrechen-research-group | 200 | https://theorg.sites.northeastern.edu/ | 0 | 17:41:55 | b79e87342d61944e |
| northeastern-university-peltier-research-group | 200 | https://peltierlab.sites.northeastern.edu/ | 0 | 17:41:55 | 0316c0e1bb776dd2 |
| northeastern-university-quantum-matter-and-correlated-electron-theory-lab | 200 | https://fiete.sites.northeastern.edu/ | 0 | 17:41:56 | 92b99b0a6778d068 |
| northeastern-university-ries-lab | 200 | https://rieslab.sites.northeastern.edu/ | 0 | 17:41:57 | f1c2fbbd4bab18d1 |
| northeastern-university-sherbo-laboratory | 200 | https://rebeccasherbo.wixsite.com/sherbo-lab | 0 | 17:41:58 | f46761e0644e95a0 |
| northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab | 200 | https://www.gabrielamgarcia.com/join-the-lab | 0 | 17:41:58 | 9030e7c4b000219d |
| northeastern-university-synergetic-media-learning-lab | 200 | https://fulab.sites.northeastern.edu/ | 0 | 17:41:59 | 24d4089641bbc46e |
| northeastern-university-the-northeastern-university-systems-security-lab | 200 | https://seclab.nu/ | 0 | 17:42:00 | 4139a35c5e037efb |
| northeastern-university-venkatachalam-lab | 200 | https://www.venkatachalamlab.org/ | 0 | 17:42:01 | 680307dd92865fec |
| umass-boston-ssl | 200 | https://www.umb.edu/ssl/ | 0 | 17:42:02 | 5359421f7c91c158 |
| harvard-university-xu-research-lab-topoxu-lab__research | 200 | https://topo.chemistry.harvard.edu/research/ | 0 | 17:44:31 | 96b60a62948c89b2 |
| mass-general-brigham-gazzaniga-lab__research | 200 | https://www.gazzanigalab.org/research | 0 | 17:44:34 | 6bdfcad696248fdc |
| mit-d-lab__about | 200 | https://d-lab.mit.edu/about | 0 | 17:44:35 | 11513a64ca4a7315 |
| northeastern-university-developmental-neuropsychobiology-laboratory__home | 200 | https://brenhouse.lab.northeastern.edu/ | 0 | 17:44:35 | d0a4e6d06e7c9c2c |
| northeastern-university-marine-evolutionary-genomics-lab__research | 200 | https://www.remygatins.com/research | 0 | 17:44:37 | a5f8f63e9ac5f009 |
| northeastern-university-quantum-matter-and-correlated-electron-theory-lab__research | 200 | https://fiete.sites.northeastern.edu/research/ | 0 | 17:44:37 | 7e7c911b44bb376b |
| northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab__welcome | 200 | https://www.gabrielamgarcia.com/welcome | 0 | 17:44:38 | 7868e1b26208455d |
| northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab__research | 200 | https://www.gabrielamgarcia.com/research | 0 | 17:44:39 | 8bc382b6599b161c |
| northeastern-university-neurai-lab__research | 200 | https://neurai.sites.northeastern.edu/research/ | 0 | 17:44:39 | 0c80adb0c99869d6 |
| mass-general-brigham-kean-lab__research | 200 | https://www.ctsilab.com/research | 0 | 17:44:40 | af39dd10ac6f3cb8 |

## Per-line page choice

| Record | Words | Page and paragraph used | Why this one | Source |
|---|---|---|---|---|
| harvard-university-woo-research-group | 18 | Homepage, fourth paragraph of body text, beginning "We are an" (under the heading "About Us") | First paragraph on this page that describes the lab as a whole. | REUSE lab-site-harvard-university-woo-research-group |
| mass-general-brigham-diaz-cuadros-lab | 26 | Faculty page, first paragraph of body text, beginning "Even though early" (under the heading "Margarete Diaz Cuadros, Ph.D."), the later sentences from "The Diaz Cuadros lab has established" to the sentence on the segmentation clock | The page's one describing paragraph opens with field background; the value uses only its later sentences on the lab's question and its in vitro system, not the lead investigator's findings or the translational aims. | NEW org-page-mass-general-brigham-diaz-cuadros-lab-home |
| mass-general-brigham-drug-use-lab | 23 | Homepage, fourth paragraph of body text, beginning "By combining real-world" (under the heading "Transforming the Future of Severe Asthma Treatment") | First paragraph on this page that describes the lab as a whole. | REUSE lab-site-mass-general-brigham-drug-use-lab |
| mass-general-brigham-feany-lab | 25 | Homepage, second paragraph of body text, beginning "In our laboratory" (no heading above it) | First paragraph on this page that describes the lab as a whole. | NEW org-page-mass-general-brigham-feany-lab-home |
| mass-general-brigham-gazzaniga-lab | 26 | Research page, second paragraph of body text, beginning "The Gazzaniga Lab" (under the heading "Research") | First paragraph on this page that describes the lab as a whole. | NEW org-page-mass-general-brigham-gazzaniga-lab-research |
| mass-general-brigham-morris-lab | 24 | Homepage, first paragraph of body text, beginning "The Morris Lab" (under the heading "Engineering Cell Identity, Illuminating Biology.") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-mass-general-brigham-morris-lab |
| mass-general-brigham-neurorehabilitation-lab | 26 | Homepage, first paragraph of body text, beginning "The mission of" (under the heading "Mission") | The paragraph is the lab's mission paragraph; recovery is kept as an aim. The 'international leader' claim is left out. | NEW org-page-mass-general-brigham-neurorehabilitation-lab-home |
| mass-general-brigham-orefice-lab | 27 | Faculty page, first paragraph of body text, beginning "Our lab studies" (under the heading "Lauren Orefice, Ph.D.") | First paragraph on this page that describes the lab as a whole. | REUSE lab-site-mass-general-brigham-orefice-lab |
| mass-general-brigham-ruvkun-lab | 25 | Faculty page, first paragraph of body text, beginning "The Ruvkun lab" (under the heading "Gary Ruvkun, Ph.D.") | First paragraph on this page that describes the lab as a whole. | NEW org-page-mass-general-brigham-ruvkun-lab-home |
| mass-general-brigham-serrano-pozo-lab | 18 | Homepage, second paragraph of body text, beginning "We are interested" (under the heading "Research") | First paragraph on this page that describes the lab as a whole. | REUSE lab-site-mass-general-brigham-serrano-pozo-lab |
| mass-general-brigham-soumya-raychauduhuri-lab | 16 | Homepage, first paragraph of body text, beginning "At the Raychaudhuri" (under the heading "The Raychaudhuri Lab") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-mass-general-brigham-soumya-raychauduhuri-lab |
| mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab | 25 | Homepage, first paragraph of body text, beginning "The DRCR Laboratory" (under the heading "Our Mission") | First paragraph on this page that describes the lab as a whole. | NEW org-page-mass-general-brigham-the-developmental-risk-and-cultural-resilience-lab-home |
| mass-general-brigham-the-petti-lab | 24 | Homepage, second paragraph of body text, beginning "We study the" (under the heading "Overview") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-mass-general-brigham-the-petti-lab |
| mass-general-brigham-walt-lab | 22 | Homepage, second paragraph of body text, beginning "The Walt lab" (under the heading "About us") | The paragraph opens with promotional wording ('pioneered', 'push the boundaries'); the value keeps only what the lab develops and where it applies it. | NEW org-page-mass-general-brigham-walt-lab-home |
| mit-chakraborty-lab | 27 | Homepage, first paragraph of body text, beginning "The adaptive immune" (under the heading "Understanding the Adaptive Immune Response to Pathogens"), its last two sentences, from "Our group is" | The paragraph opens with field background; the value uses only its last two sentences, which describe the group. | NEW org-page-mit-chakraborty-lab-home |
| mit-d-lab | 18 | About page, the mission statement set as the h2 heading beginning "Mission: MIT D-Lab" (under the h1 page title) | The source is a mission statement set as the page's h2 heading, not a body paragraph; the following body paragraphs list programs and the design approach. A reviewer may prefer to hold this. | NEW org-page-mit-d-lab-about |
| mit-lincoln-lab | 23 | Homepage, first paragraph of body text, beginning "MIT Lincoln Laboratory" (no heading above it) | The comparison with other national laboratories is left out. | REUSE lab-loc-mit-lincoln-lab |
| mit-media-lab-critical-matter | 21 | Overview page, eighth paragraph of body text, beginning "The Critical Matter" (under the heading "In this Group:") | First paragraph on this page that describes the lab as a whole. | NEW org-page-mit-media-lab-critical-matter-overview |
| mit-media-lab-sculpting-evolution | 26 | Overview page, fifth paragraph of body text, beginning "Our laboratory seeks" (under the heading "In this Group:") | First paragraph on this page that describes the lab as a whole. | NEW org-page-mit-media-lab-sculpting-evolution-overview |
| mit-sloan-behavioral-lab | 26 | About page, second paragraph of body text, beginning "The mission of" (under the heading "History and Mission") | The paragraph is the lab's mission paragraph; promotional adjectives are left out. | NEW org-page-mit-sloan-behavioral-lab-about |
| northeastern-university-altin-yavuzarslan-engineered-living-systems-lab | 24 | Homepage, first paragraph of body text, beginning "We fabricate 3D-engineered" (under the heading "ALTIN-YAVUZARSLAN ENGINEERED LIVING SYSTEMS LAB") | The applications are stated on the page as aims ('We aim to design'). | NEW org-page-northeastern-university-altin-yavuzarslan-engineered-living-systems-lab-home |
| northeastern-university-autonomy-and-intelligence-laboratory | 26 | Homepage, second paragraph of body text, beginning "Our research lies" (under the heading "Autonomy & Intelligence Laboratory") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-autonomy-and-intelligence-laboratory-home |
| northeastern-university-biointeractive-design-laboratory | 25 | Homepage, first paragraph of body text, beginning "We design biology-mediated" (under the heading "At Northeastern’s BioInteractive Design (BInD) Lab we invent bio-mediated materials and systems for human and environmental health.") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-biointeractive-design-laboratory-home |
| northeastern-university-booth-lab | 20 | Homepage, second paragraph of body text, beginning "Our group focuses" (under the heading "About us") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-northeastern-university-booth-lab |
| northeastern-university-copos-laboratory | 20 | Homepage, first paragraph of body text, beginning "Our group is" (under the heading "Calina Copos") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-northeastern-university-copos-laboratory |
| northeastern-university-developmental-neuropsychobiology-laboratory | 26 | Homepage, first paragraph of body text, beginning "We study the" (under the heading "Welcome to the Brenhouse Lab!") | The record's website_url is the site's About page (about the lab head); the value uses the same site's homepage, which that page links to. | NEW org-page-northeastern-university-developmental-neuropsychobiology-laboratory-home |
| northeastern-university-earth-surface-systems-lab | 25 | Homepage, first and second paragraphs of body text, beginning "The Earth Surface" and "We are interested" (no heading above them) | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-earth-surface-systems-lab-home |
| northeastern-university-geisinger-laboratory | 26 | Homepage, second paragraph of body text, beginning "Our lab addresses" (under the heading "Lab Mission") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-geisinger-laboratory-home |
| northeastern-university-ionescu-laboratory | 26 | Homepage, first paragraph of body text, beginning "Our research centers" (under the heading "About Us") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-ionescu-laboratory-home |
| northeastern-university-language-acquisition-and-brain-laboratory | 27 | Homepage, first paragraph of body text, beginning "The Language Acquisition" (under the heading "Welcome to the QLAB!") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-language-acquisition-and-brain-laboratory-home |
| northeastern-university-language-and-mind-lab | 25 | Homepage, first paragraph of body text, beginning "The Language &" (under the heading "Welcome to the Language & Mind Lab") and the two text blocks that follow it, beginning "First, we explore" and "A second line" | The opening paragraph only introduces 'two complementary lines of inquiry'; the two lines are in the text blocks (not p elements) that follow it, which the locator names. | NEW org-page-northeastern-university-language-and-mind-lab-home |
| northeastern-university-mind-lab-music-imaging-and-neural-dynamics | 25 | Homepage, first and second paragraphs of body text, beginning "Research at the" and "Tools for this" (under the heading "Welcome to the MIND Lab") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-northeastern-university-mind-lab-music-imaging-and-n |
| northeastern-university-neurai-lab | 21 | Research page, first paragraph of body text, beginning "At NEURAI, we" (under the heading "Research @ NEURAI") | The paragraph opens with promotional wording, which is left out. | NEW org-page-northeastern-university-neurai-lab-research |
| northeastern-university-ondrechen-research-group | 18 | Homepage, second paragraph of body text, beginning "Our work spans" (under the heading "Welcome to our group website!") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-northeastern-university-ondrechen-research-group |
| northeastern-university-peltier-research-group | 26 | Homepage, first paragraph of body text, beginning "The Peltier group" (under the heading "Our Research") | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-peltier-research-group-home |
| northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab | 24 | Welcome page, the first h3 statement, beginning "We conduct cutting-edge" (the page's opening text, above the second h3 statement beginning "Through cross-disciplinary, participatory") | The text is set as an h3 heading on the Welcome page rather than a p element; 'cutting-edge' is left out. | NEW org-page-northeastern-university-socio-ecological-dynamics-plant-ecology-and-the-science-policy-lab-welcome |
| northeastern-university-synergetic-media-learning-lab | 26 | Homepage, third paragraph of body text, beginning "SMILE lab focuses" (no heading above it) | First paragraph on this page that describes the lab as a whole. | NEW org-page-northeastern-university-synergetic-media-learning-lab-home |
| northeastern-university-the-northeastern-university-systems-security-lab | 24 | Homepage, eighth paragraph of body text, beginning "Our lab has" (under the heading "Research") | First paragraph on this page that describes the lab as a whole. | REUSE lab-loc-northeastern-university-the-northeastern-university |
| umass-boston-ssl | 22 | Homepage, first paragraph of body text, beginning "The Sustainable Solutions" (under the heading "Pursuing Climate Justice") | The paragraph's 'transforms the climate research and action space' framing is left out; the value keeps what the lab does. | NEW org-page-umass-boston-ssl-home |

## Shared runs of five or more words

- **northeastern-university-booth-lab:** "monoaminergic G protein-coupled receptors" (5 words with the hyphen split). It is a subject term, the receptor class the lab targets; there is no plainer equivalent.
- No other value shares a run of 5+ words with its page.

## Reused sources: current and proposed reuse lines

Each line keeps every existing allowance and exclusion and adds the paraphrased self-description.

| Source | Current reuse | Proposed reuse |
|---|---|---|
| `lab-site-harvard-university-woo-research-group` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media. | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage fourth paragraph of body text named in the locator); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-drug-use-lab` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media. | Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage fourth paragraph of body text named in the locator); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-loc-mass-general-brigham-morris-lab` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-orefice-lab` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media. | Host affiliation restated as an organization ID, and a short paraphrased self-description (faculty page first paragraph of body text named in the locator); a short identifying phrase quoted in the locator; no other page text or media. |
| `lab-site-mass-general-brigham-serrano-pozo-lab` | Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. | Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage second paragraph of body text named in the locator); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media. |
| `lab-loc-mass-general-brigham-soumya-raychauduhuri-lab` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-mass-general-brigham-the-petti-lab` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage second paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-mit-lincoln-lab` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-booth-lab` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage second paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-copos-laboratory` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-mind-lab-music-imaging-and-n` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage first and second paragraphs of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-ondrechen-research-group` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage second paragraph of body text named in the locator) only; no street address, room, phone or other page text. |
| `lab-loc-northeastern-university-the-northeastern-university` | Lab location city and state only; no street address, room, phone or other page text. | Lab location city and state, and a short paraphrased self-description (homepage eighth paragraph of body text named in the locator) only; no street address, room, phone or other page text. |

## Points for the reviewer

- **mit-d-lab** uses a mission statement set as the About page's h2 heading, not a body paragraph (the body paragraphs list programs and the design approach). Hold it if headings are not acceptable.
- **garcia (socio-ecological dynamics) lab** uses the Welcome page's first h3 statement; the page sets its self-description as h3 text, and there are no body paragraphs besides a land acknowledgement.
- **Diaz Cuadros** and **Chakraborty** use later sentences of an opening paragraph whose first sentences are field background; the locator names the sentences used.
- **Language & Mind lab** uses the first paragraph plus the two text blocks (not `p` elements) that it introduces.
- **Brenhouse (developmental neuropsychobiology)**: the record's website_url is the site's About page (about the lab head); the same site's homepage is cited instead.
- **mit-sloan-behavioral-lab** names MIT, which the cited paragraph names and which matches `host_organization_id` `mit`. No other value names a host.
- Several values reuse a paragraph that is the lab's mission paragraph (Neurorehabilitation, Sloan BRL): aims are kept as aims and leadership claims dropped.

## Files

- Scratch folder: `<scratch>/prop-91/` (dl/ fetched pages, home_meta.tsv and sub_meta.tsv fetch metadata, bin/ parse, spec and generator scripts, gen_report.json runs and positions).
- No page text is stored in this batch folder beyond three-word anchors and headings in locators.
