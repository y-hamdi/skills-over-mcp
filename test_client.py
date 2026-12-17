"""Spec-style client: skills/list -> skills/get -> resources/read, plus a tool call."""

import asyncio
from pathlib import Path

from fastmcp import Client
from fastmcp.skills.client import SkillsClientExtension


async def main():
    server = Path(__file__).parent / "server.py"
    async with Client(server, extensions=[SkillsClientExtension()]) as c:
        print("TOOLS:", [t.name for t in await c.list_tools()])

        skills = await c.list_skills()
        print("\nskills/list ->")
        for s in skills:
            fm = s.frontmatter.root
            print(f"  {s.uri}")
            print(f"    name: {fm['name']}   version: {fm['metadata']['version']}")
            print(f"    description: {fm['description'][:95]}...")
            for r in s.resources:
                print(
                    f"    file: {str(r.uri).split('/')[-1]:26s} {r.digest[:23]}...  {r.size} bytes"
                )

        uri = str(skills[0].uri)
        skill = await c.read_skill(uri)
        print("\nresources/read", uri, "->", list(skill.files))

        r = await c.call_tool(
            "compute_submission_deadline",
            {"start_date": "2027-02-01", "working_days": 15},
        )
        print("\ntool call ->", r.data)


asyncio.run(main())
