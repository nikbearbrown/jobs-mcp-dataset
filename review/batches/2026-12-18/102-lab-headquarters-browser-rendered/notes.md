# Batch 102: lab headquarters_area from pages read in a browser

The three lab pages that batch 99's proposer held as "needs browser rendering", read by the orchestrator in the desktop app's built-in browser on 2026-12-19 (US Eastern; 2026-12-20 03:20 to 03:23 UTC), under the owner decision of 2026-12-18: official public pages that render only with scripts may be read in a normal browser, recording the URL, the date and the exact page section so a separate reviewer can reopen them. No login wall, CAPTCHA, rate limit or access denial was met. Base `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c`; each record has `headquarters_area` all null and `not_researched` there.

**2 proposals, 1 held.**

| record | page read | result |
|---|---|---|
| mit-dusp-civic-data-design | https://civicdatadesignlab.mit.edu/contact (reached from the home page's Menu link, https://civicdatadesignlab.mit.edu/Menu) | Cambridge: "Contact" block naming the lab |
| mit-dusp-data-feminism | https://dataplusfeminism.mit.edu/ | Cambridge: footer block naming the lab, with the lab's own email |
| mit-media-lab-responsive-environments | https://resenv.media.mit.edu/ (https; the group page links it over http) | held: no location on the rendered page |

Sources: one new (the Civic Data Design Lab Contact page). `org-home-mit-dusp-data-feminism` is reused; its reuse line now reads "Name, link and a short paraphrased self-description (page meta description) only; no other page text." and needs widening to cover the footer's city and state, for example: "Name, link, a short paraphrased self-description (page meta description), and the lab's city and state from the footer address block (street address kept only as location evidence); no other page text."

How to reopen: load the URL in a browser with scripts on and read the block the locator names. The rendered text of each block was saved in the orchestrator's scratch folder (`<scratch>/prop-102/`).
