"""Northgate University Internship Office (FICTIONAL) - MCP server.

Tools = data and actions. Skills = the office's current procedures,
served from ./skills through the Skills extension (SEP-2640).
"""

import json
from datetime import date, timedelta
from pathlib import Path

from fastmcp import FastMCP
from fastmcp.skills.provider import SkillsDirectoryProvider

ROOT = Path(__file__).parent
DATA = ROOT / "data"

mcp = FastMCP("Northgate Internship Office")


def _load(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


@mcp.tool
def get_student_record(student_id: str) -> dict:
    """Return a student's program, year, credits earned and academic supervisor."""
    record = _load("students.json").get(student_id)
    return record or {"error": f"Unknown student_id {student_id}"}


@mcp.tool
def get_company_status(company_name: str) -> dict:
    """Return the company's framework-agreement status and whether it processes personal data."""
    record = _load("companies.json").get(company_name)
    return record or {
        "framework_agreement": "none",
        "note": "Company not in the office database",
    }


@mcp.tool
def get_agreement_status(student_id: str) -> dict:
    """Return where a student's internship agreement is in the approval chain."""
    record = _load("agreements.json").get(student_id)
    return record or {"stage": "not_started"}


@mcp.tool
def compute_submission_deadline(start_date: str, working_days: int) -> dict:
    """Latest date to submit the agreement: start_date (YYYY-MM-DD) minus N working days (Mon-Fri)."""
    d = date.fromisoformat(start_date)
    remaining = working_days
    while remaining > 0:
        d -= timedelta(days=1)
        if d.weekday() < 5:
            remaining -= 1
    return {
        "start_date": start_date,
        "working_days": working_days,
        "submit_by": d.isoformat(),
    }


# reload=True: editing a SKILL.md (e.g. bumping metadata.version) is picked up without restarting.
mcp.add_provider(SkillsDirectoryProvider([str(ROOT / "skills")], reload=True))

if __name__ == "__main__":
    mcp.run(show_banner=False)
