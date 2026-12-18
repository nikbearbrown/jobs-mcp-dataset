# New certification record: Azure Administrator Associate (batch 78), 2026-12-18

## Summary

I accepted the line, with a locator override. It creates `microsoft-certified-azure-administrator-associate`.

- **exam_code "AZ-104" can stand on the page's static HTML.** The "Required exams" line is built by script, but the static page ties AZ-104 to this credential in three other ways (see below).
- **Locator override.** In `new_record` mode one locator becomes the evidence for every field. The override names the parts that carry `exam_code` and `issuer_name`.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note.

## Fetches (curl, generic User-Agent)

| URL | Status | Time (UTC) | sha256 |
|---|---|---|---|
| https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/ | 200, no redirect | 09:51:57 | `f95e41b61a34c96d…` (same as the proposal) |
| https://learn.microsoft.com/en-us/credentials/certifications/exams/az-104/ | 301 to the page above | 09:52:47 | — |
| https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-104 | 200 | 09:52:00 | `994eacd1…` |

## Checks

- **display_name** matches the page title and the h1. The page's meta gives uid `certification.azure-administrator`, schema `Certification`, and updated_at 2026-11-03.
- **official_url** is the page itself, as for the AZ-305 record.
- **issuer_name "Microsoft"** fits the credential name, the Microsoft Learn site and the static footer "© Microsoft 2026".
- **exam_code "AZ-104": enough from static evidence.** AZ-104 is the only exam code on the page, and three static facts tie it to this credential:
  1. The page's own exam block ("This exam is offered in the following languages: …") has a "Schedule exam" button through Pearson VUE. Its link carries `examUid=exam.AZ-104`.
  2. The resource links read "Exam AZ-104 study guide" and "Exam AZ-104 prep videos".
  3. Microsoft's exam URL `/exams/az-104/` permanently redirects (301) to this credential page.

  The study guide is titled "Study guide for Exam AZ-104: Microsoft Azure Administrator". It has no clean static sentence linking the exam to the credential, so it would add little as a second source.
- **No overclaim.** description, renewal, eligibility, cost and scope stay `not_researched`.
- **ID.** It is unused, and "AZ-104" and "azure-administrator" appear nowhere under `dataset/`. It follows the AZ-305 record's ID pattern. The template `dataset/templates/certification.json` (0.2.0-public, visibility public) has these facts.
- **Source.** `ms-cert-azure-administrator-associate` is unused and its URL is unregistered. Its type, `official_organization_page`, and its reuse line ("Credential name, issuer and exam code only") fit.

## Locator override (required)

`page title "Microsoft Certified: Azure Administrator Associate - Certifications | Microsoft Learn"; heading "Microsoft Certified: Azure Administrator Associate"; the page's "Schedule exam" link (Pearson VUE) for exam AZ-104 (examUid exam.AZ-104); resource links "Exam AZ-104 study guide" and "Exam AZ-104 prep videos"; Microsoft's exam URL https://learn.microsoft.com/en-us/credentials/certifications/exams/az-104/ redirects (301) to this page; footer "© Microsoft 2026"`

Apply 78 before 78b and 78c.
