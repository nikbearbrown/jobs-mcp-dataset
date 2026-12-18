# Review notes: batch 86d, company `description` from About pages and homepage paragraphs

Independent review, 2026-12-18.

- **Base:** `16d4fe5`. **HEAD:** `c98c84d`.
- The commits since the base touch none of the 17 target records.

## Summary

- **Accepted: 15. No locator overrides are needed.**
- **Rejected: 2.** Adden and AiRANACULUS, each with an exact replacement below. Each value states a claim more strongly than its page does.
- **Blocked: none.** No page was gated; see "Bot checks".
- **Flag:** GelSight's homepage carries a hidden casino spam link. The cited paragraph is not affected.
- **Before applying:** 5 of the 11 reused homepage URLs match two registered sources, so the applier will stop on those lines (details below).
- **Reuse lines:** exact widened text for all 11 reused `startup-site-*` sources is below.

Model agreement is not validation. Every verdict comes from my own fetch and reading of the page.

## Method and state

1. **Fetch.** I fetched each cited page once with curl at about 2 a second, with a generic browser User-Agent; there was no browser use and no sec.gov. All 17 returned HTTP 200 at the cited URL with no redirect.
2. **Locators.** I parsed each page with `python3 -I` in my own scratch folder. I checked each locator by position, its three-word anchor and the nearest h1–h3 heading, and read the following paragraphs for the range locators. All 17 match.
   - GelSight's paragraph begins with an invisible byte-order mark, so a plain text match misses its anchor. The paragraph is the right one.
3. **Copying check.** I took every shared word run of 5 or more words against the whole page. There are none. The longest runs are 4 words: product terms, or "law to investigational use".
4. **Field state at HEAD.** All 17 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
5. **Sources.**
   - None of the 6 new `org-page-*-about` IDs or URLs is registered.
   - All 11 reused `startup-site-*` sources are registered, each with the reuse line "Company operating name and public homepage URL only; no source prose."
6. **Shape.** `scripts/check_proposals.py` reports "17 candidate lines pass format checks".
7. **Rules.**
   - No value names a person, a year, funding, customer counts, "first", "leading" or "best".
   - Promotion is dropped: "world's first", "most insulating ... ever made", "forefront", "world's leading", "revolutionize", "cutting-edge", "superior", "breakthrough", "frontier", "proven ... accurate and reliable".

## Bot checks

No page was gated. Every marker match is site code, not a challenge:
- **Adden:** Cloudflare's passive `jsd/main.js` beacon. The full page content is present.
- **Algorized:** a Wix e-commerce setting.
- **Bloomer Tech, CellArray and Dynocardia:** Squarespace `captchaSettings` and `recaptchaEnterpriseContext`.
- **GelSight:** an Elementor form reCAPTCHA style.

## Rejections, with exact replacements

| Record | Problem | Exact replacement |
|---|---|---|
| adden-energy | States as fact that the separators "heal themselves". The page says an effect has "enabled self-healing" separators, a capability claim batch 86 would not accept as fact. | A battery company developing solid-state separators it describes as self-healing, based on an effect it calls dynamic stability. |
| airanaculus | "Used in settings from smart cities to space" turns the page's intended applications ("for applications ranging from Space to Smart Cities") into deployment | A company providing algorithms, reference designs and products for intelligent radio-frequency and networking systems, for applications from smart cities to space. |

The locators stay as proposed. Longest copied runs in the replacements: Adden 3 words, AiRANACULUS 2.

## Range locators

Each was read paragraph by paragraph and supports the value.

- **Cellino, p1 to p3.**
  - p1 is context and makes a clinical claim the value does not repeat.
  - p2 says the medicines are currently made by hand.
  - p3 says Cellino builds infrastructure to bring them to many people.
- **Bloomer Tech, p1 and p2.**
  - p1 is care and data services centered on female physiology.
  - p2 is the device caution: limited by Federal (US) law to investigational use. The regulatory status is stated exactly as on the page.
- **Algorized, p1 and p2.**
  - p1 is a foundation model for human sensing.
  - p2 is enabling machines to operate safely among people. The value keeps this as an intent ("intended to help").
- **Commonwealth Fusion, p2 and p3** on `/company/our-mission/` (same site, reached from "About us").
  - p1 is the one-line mission.
  - p2 is working to put fusion on the grid, and p3 is helping to build a fusion industry. Both are kept as aims.
  - p4's "world's strongest" and "game-changing" are not used.

## GelSight: hidden spam injection (flag)

- Immediately after the cited paragraph, the GelSight homepage contains an off-screen hidden `div` (`position:absolute; left:-2965px`) with a link to a casino site. This is a typical sign of SEO spam on a compromised CMS.
- The cited paragraph is ordinary product text (mobile tactile and robotic sensors with an AI/software framework) and is not part of the injection. I accept the value.
- The coordinator may still prefer to hold it until the page is clean, or confirm it on another GelSight page.
- None of the other 16 pages has a hidden injection. Other keyword matches were code identifiers such as "slot".

## Before applying: URL matches more than one source

As in batch 86, `apply_reviewed_batch.py` resolves sources by URL. Five reused homepage URLs match both a `startup-site-<id>` and a `startup-route-<id>-1` entry:

| Record | Sources matching the URL |
|---|---|
| adden-energy | `startup-site-adden-energy`, `startup-route-adden-energy-1` |
| addis-energy | `startup-site-addis-energy`, `startup-route-addis-energy-1` |
| boost-robotics | `startup-site-boost-robotics`, `startup-route-boost-robotics-1` |
| gelsight | `startup-site-gelsight`, `startup-route-gelsight-1` |
| algorized | `startup-site-algorized`, `startup-route-algorized-1` |

Use whatever per-record source mapping was used for batch 86. The other 6 reused URLs match one source each.

## Reuse lines for the 11 reused sources (direct edits to `dataset/sources.json`)

Each keeps the current permission and adds only a paraphrased self-description from the named paragraph or paragraphs.

| Source ID | New `reuse` |
|---|---|
| startup-site-adden-energy | Company operating name, public homepage URL, and a short paraphrased self-description (homepage third paragraph of body text) only; no other source prose. |
| startup-site-addis-energy | Company operating name, public homepage URL, and a short paraphrased self-description (homepage second paragraph of body text) only; no other source prose. |
| startup-site-aeroshield | Company operating name, public homepage URL, and a short paraphrased self-description (homepage second paragraph of body text) only; no other source prose. |
| startup-site-boost-robotics | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph of body text) only; no other source prose. |
| startup-site-cerulion | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph of body text) only; no other source prose. |
| startup-site-cobionix | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph of body text) only; no other source prose. |
| startup-site-gelsight | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph of body text) only; no other source prose. |
| startup-site-cellarray | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph of body text) only; no other source prose. |
| startup-site-cellino | Company operating name, public homepage URL, and a short paraphrased self-description (homepage first three paragraphs of body text) only; no other source prose. |
| startup-site-bloomer-tech | Company operating name, public homepage URL, and a short paraphrased self-description (homepage first two paragraphs of body text, including the investigational-device notice) only; no other source prose. |
| startup-site-algorized | Company operating name, public homepage URL, and a short paraphrased self-description (homepage first two paragraphs of body text) only; no other source prose. |

The 6 new `org-page-*-about` reuse lines name the page and paragraph used. I did not change them; the AiRANACULUS replacement uses the same paragraph.

## Not checked or changed

- **`held.json` (8 lines):** not reviewed.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch folder:** `<scratch>/reviewer-86d`.
