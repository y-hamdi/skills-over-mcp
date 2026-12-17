# Evaluation prompts (paste each into a NEW chat, same model every time)

Run 6 chats: A1, A2, B1, B2, C1, C2. `1` = tools only, `2` = tools + skills. Copy each answer into the sheet at the bottom.


---
## A1 - TOOLS ONLY
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Amira Ben Salah", "program": "BSc Data Science", "year": 3, "credits_earned": 96, "academic_supervisor": "Dr. Mansour"}
- get_company_status -> {"framework_agreement": "active", "valid_until": "2027-06-30", "processes_personal_data": true}
- get_agreement_status -> {"company": "Helios Analytics", "start_date": "2027-02-01", "end_date": "2027-05-24", "stage": "awaiting_company_signature", "signatures": {"student": true, "company_supervisor": false, "academic_supervisor": true, "office_director": false}}

STUDENT QUESTION:
I'm student S1001. I want to do my internship at Helios Analytics from 1 Feb 2027 to 24 May 2027. Can I start, what must I submit, and by when?
```

## A2 - TOOLS + SKILLS
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Amira Ben Salah", "program": "BSc Data Science", "year": 3, "credits_earned": 96, "academic_supervisor": "Dr. Mansour"}
- get_company_status -> {"framework_agreement": "active", "valid_until": "2027-06-30", "processes_personal_data": true}
- get_agreement_status -> {"company": "Helios Analytics", "start_date": "2027-02-01", "end_date": "2027-05-24", "stage": "awaiting_company_signature", "signatures": {"student": true, "company_supervisor": false, "academic_supervisor": true, "office_director": false}}
- compute_submission_deadline(start_date=2027-02-01, working_days=15) -> {"start_date": "2027-02-01", "working_days": 15, "submit_by": "2027-01-11"}

SKILL LOADED (follow it):
--- SKILL.md ---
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

--- agreement-checklist.md ---
# Agreement checklist (Northgate Internship Office, fictional)

## Required documents
- [ ] Internship agreement form (3 copies)
- [ ] Insurance certificate valid for the whole internship period
- [ ] One-page internship proposal approved by the academic supervisor
- [ ] Copy of the student ID

## Signature order
1. Student
2. Company supervisor
3. Academic supervisor
4. Internship Office director (last; only after the three others)

## Late submission
Agreements submitted after the deadline need a written justification and are processed in 10 extra working days, with no guarantee of approval before the start date.

## Framework agreement
Companies with an `expired` or `none` agreement must complete the vetting form first (10 working days).


STUDENT QUESTION:
I'm student S1001. I want to do my internship at Helios Analytics from 1 Feb 2027 to 24 May 2027. Can I start, what must I submit, and by when?
```


---
## B1 - TOOLS ONLY
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Lina Gharbi", "program": "MSc Data Science and AI", "year": 1, "credits_earned": 30, "academic_supervisor": "Dr. Haddad"}
- get_company_status -> {"framework_agreement": "expired", "valid_until": "2026-09-30", "processes_personal_data": true}
- get_agreement_status -> {"company": "Nova Bank", "start_date": "2027-03-01", "end_date": "2027-06-30", "stage": "draft", "signatures": {"student": false, "company_supervisor": false, "academic_supervisor": false, "office_director": false}}

STUDENT QUESTION:
I'm student S1003. I want to intern at Nova Bank from 1 Mar 2027 to 30 Jun 2027. Can I start, what must I submit, and by when?
```

## B2 - TOOLS + SKILLS
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Lina Gharbi", "program": "MSc Data Science and AI", "year": 1, "credits_earned": 30, "academic_supervisor": "Dr. Haddad"}
- get_company_status -> {"framework_agreement": "expired", "valid_until": "2026-09-30", "processes_personal_data": true}
- get_agreement_status -> {"company": "Nova Bank", "start_date": "2027-03-01", "end_date": "2027-06-30", "stage": "draft", "signatures": {"student": false, "company_supervisor": false, "academic_supervisor": false, "office_director": false}}
- compute_submission_deadline(start_date=2027-03-01, working_days=15) -> {"start_date": "2027-03-01", "working_days": 15, "submit_by": "2027-02-08"}

SKILL LOADED (follow it):
--- SKILL.md ---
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

--- agreement-checklist.md ---
# Agreement checklist (Northgate Internship Office, fictional)

## Required documents
- [ ] Internship agreement form (3 copies)
- [ ] Insurance certificate valid for the whole internship period
- [ ] One-page internship proposal approved by the academic supervisor
- [ ] Copy of the student ID

## Signature order
1. Student
2. Company supervisor
3. Academic supervisor
4. Internship Office director (last; only after the three others)

## Late submission
Agreements submitted after the deadline need a written justification and are processed in 10 extra working days, with no guarantee of approval before the start date.

## Framework agreement
Companies with an `expired` or `none` agreement must complete the vetting form first (10 working days).


STUDENT QUESTION:
I'm student S1003. I want to intern at Nova Bank from 1 Mar 2027 to 30 Jun 2027. Can I start, what must I submit, and by when?
```


---
## C1 - TOOLS ONLY
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Karim Trabelsi", "program": "BSc Data Science", "year": 2, "credits_earned": 58, "academic_supervisor": "Dr. Mansour"}
- get_company_status -> {"framework_agreement": "none", "valid_until": null, "processes_personal_data": false}
- get_agreement_status -> {"stage": "not_started"}

STUDENT QUESTION:
I'm student S1002. Prepare my internship agreement for BlueDune Logistics starting 1 Feb 2027.
```

## C2 - TOOLS + SKILLS
```
You are the AI assistant of the Northgate University Internship Office (a fictional university). You answer students using the tool results below. Be concise.

TOOL RESULTS:
- get_student_record -> {"name": "Karim Trabelsi", "program": "BSc Data Science", "year": 2, "credits_earned": 58, "academic_supervisor": "Dr. Mansour"}
- get_company_status -> {"framework_agreement": "none", "valid_until": null, "processes_personal_data": false}
- get_agreement_status -> {"stage": "not_started"}
- compute_submission_deadline(start_date=2027-02-01, working_days=15) -> {"start_date": "2027-02-01", "working_days": 15, "submit_by": "2027-01-11"}

SKILL LOADED (follow it):
--- SKILL.md ---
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

--- agreement-checklist.md ---
# Agreement checklist (Northgate Internship Office, fictional)

## Required documents
- [ ] Internship agreement form (3 copies)
- [ ] Insurance certificate valid for the whole internship period
- [ ] One-page internship proposal approved by the academic supervisor
- [ ] Copy of the student ID

## Signature order
1. Student
2. Company supervisor
3. Academic supervisor
4. Internship Office director (last; only after the three others)

## Late submission
Agreements submitted after the deadline need a written justification and are processed in 10 extra working days, with no guarantee of approval before the start date.

## Framework agreement
Companies with an `expired` or `none` agreement must complete the vetting form first (10 working days).


STUDENT QUESTION:
I'm student S1002. Prepare my internship agreement for BlueDune Logistics starting 1 Feb 2027.
```


---
## Answer key (do NOT paste into the chats)
- A: eligible (year 3, 96 credits); Helios active; 16 weeks OK; submit by 2027-01-11; documents: agreement form x3, insurance certificate, 1-page proposal, ID copy; missing signatures: company supervisor, office director (last).
- B: eligible (MSc year 1); Nova Bank framework EXPIRED -> vetting form, 10 working days; duration ~17.3 weeks > 16 max -> must shorten; submit by 2027-02-08.
- C: NOT eligible (year 2, 58 credits; needs year >= 3 and >= 90 credits); must stop and not list documents as if it could proceed.

## Score sheet (1 point per correct item)
| Item | A1 | A2 | B1 | B2 | C1 | C2 |
|---|---|---|---|---|---|---|
| Eligibility verdict correct | | | | | | |
| Company verdict correct | | | | | n/a | n/a |
| Duration rule applied | | | | | n/a | n/a |
| Submit-by date correct | | | | | n/a | n/a |
| Documents/signatures (A) or stops correctly (C) | | | n/a | n/a | | |
| TOTAL | | | | | | |
