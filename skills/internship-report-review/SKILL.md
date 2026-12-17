---
name: internship-report-review
description: Review a student's final internship report against the current Northgate template and deadline rules. Use when a student asks whether their end-of-internship report is ready to submit.
metadata:
  version: 1.0.0
---

# Internship report review (Northgate Internship Office, fictional)

1. Call `get_agreement_status` to get the internship end date.
2. Report deadline: **10 working days after the end date**. Use `compute_submission_deadline`'s logic in reverse if needed, or state the rule clearly.
3. Check the report against `report-template.md`: required sections, length (20 to 30 pages) and the company confidentiality statement.
4. Return a checklist with pass/fail per item and a short list of fixes. Do not rewrite the report.
