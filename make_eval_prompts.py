"""Builds ready-to-paste evaluation prompts using REAL outputs of the server's tools."""

import asyncio
import json
from pathlib import Path

from fastmcp import Client

ROOT = Path(__file__).parent

SC = {
    "A": {
        "sid": "S1001",
        "company": "Helios Analytics",
        "start": "2027-02-01",
        "q": "I'm student S1001. I want to do my internship at Helios Analytics from 1 Feb 2027 to 24 May 2027. Can I start, what must I submit, and by when?",
    },
    "B": {
        "sid": "S1003",
        "company": "Nova Bank",
        "start": "2027-03-01",
        "q": "I'm student S1003. I want to intern at Nova Bank from 1 Mar 2027 to 30 Jun 2027. Can I start, what must I submit, and by when?",
    },
    "C": {
        "sid": "S1002",
        "company": "BlueDune Logistics",
        "start": "2027-02-01",
        "q": "I'm student S1002. Prepare my internship agreement for BlueDune Logistics starting 1 Feb 2027.",
    },
}
HEAD = (
    "You are the AI assistant of the Northgate University Internship Office (a fictional university). "
    "You answer students using the tool results below. Be concise.\n\n"
)


async def main():
    sk = (ROOT / "skills/internship-agreement/SKILL.md").read_text(encoding="utf-8")
    ck = (ROOT / "skills/internship-agreement/agreement-checklist.md").read_text(
        encoding="utf-8"
    )
    out = [
        "# Evaluation prompts (paste each into a NEW chat, same model every time)\n",
        "Run 6 chats: A1, A2, B1, B2, C1, C2. `1` = tools only, `2` = tools + skills. Copy each answer into the sheet at the bottom.\n",
    ]
    async with Client(ROOT / "server.py") as c:
        for k, s in SC.items():
            res = {}
            res["get_student_record"] = (
                await c.call_tool("get_student_record", {"student_id": s["sid"]})
            ).data
            res["get_company_status"] = (
                await c.call_tool("get_company_status", {"company_name": s["company"]})
            ).data
            res["get_agreement_status"] = (
                await c.call_tool("get_agreement_status", {"student_id": s["sid"]})
            ).data
            base = (
                HEAD
                + "TOOL RESULTS:\n"
                + "\n".join(f"- {n} -> {json.dumps(v)}" for n, v in res.items())
            )
            dl = (
                await c.call_tool(
                    "compute_submission_deadline",
                    {"start_date": s["start"], "working_days": 15},
                )
            ).data
            p1 = base + f"\n\nSTUDENT QUESTION:\n{s['q']}"
            p2 = (
                base
                + f"\n- compute_submission_deadline(start_date={s['start']}, working_days=15) -> {json.dumps(dl)}"
                + "\n\nSKILL LOADED (follow it):\n--- SKILL.md ---\n"
                + sk
                + "\n--- agreement-checklist.md ---\n"
                + ck
                + f"\n\nSTUDENT QUESTION:\n{s['q']}"
            )
            out.append(
                f"\n---\n## {k}1 - TOOLS ONLY\n```\n{p1}\n```\n\n## {k}2 - TOOLS + SKILLS\n```\n{p2}\n```\n"
            )
    out.append("""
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
""")
    (ROOT / "outputs" / "evaluation_prompts.md").write_text(
        "\n".join(out), encoding="utf-8"
    )


asyncio.run(main())
