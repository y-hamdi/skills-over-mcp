---
name: internship-agreement
description: Check a student's eligibility and prepare their internship agreement under the current Northgate Internship Office rules (documents, signatures, submission deadline). Use when a student asks what they must submit to start an internship, or whether they can.
metadata:
  version: 1.0.0
---

# Internship agreement procedure (Northgate Internship Office, fictional)

Follow these steps in order. Never answer from general knowledge: the rules below are the office's current rules.

1. Call `get_student_record` with the student ID.
   - Eligible only if: BSc students have `year >= 3` and `credits_earned >= 90`; MSc students are eligible from year 1.
   - If not eligible, stop and explain which condition fails and when they could apply.
2. Call `get_company_status` with the company name.
   - `active`: continue.
   - `expired` or `none`: the company needs a framework-agreement renewal or vetting form, which takes 10 working days. Tell the student this delay is added to the timeline.
3. Call `get_agreement_status` to see if an agreement already exists and which signatures are missing.
4. Duration rule: the internship must last between 8 and 16 weeks.
5. Call `compute_submission_deadline` with the start date and **15 working days**.
   - If the deadline has passed, say so and explain the late-submission rule in `agreement-checklist.md`.
6. Produce the answer using `agreement-checklist.md` (required documents and signature order). Read it with the resource listed in the skill manifest.

Output: eligibility verdict, company verdict, missing signatures, the exact submit-by date, and the list of required documents.
