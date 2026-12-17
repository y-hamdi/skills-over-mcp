"""Version-bump demo: the office edits a skill (v1.0.0 -> v1.1.0); the same running server
serves the new version, digest and content on the next skills/list. Restores the file at the end."""

import asyncio
import shutil
import tempfile
from pathlib import Path

from fastmcp import Client
from fastmcp.skills.client import SkillsClientExtension

ROOT = Path(__file__).parent
SKILL = ROOT / "skills/internship-agreement/SKILL.md"
CHECK = ROOT / "skills/internship-agreement/agreement-checklist.md"
URI = "skill://internship-agreement/SKILL.md"


async def snapshot(c, label):
    for s in await c.list_skills():
        if str(s.uri) == URI:
            print(
                f"[{label}] version={s.frontmatter.root['metadata']['version']}  digest={s.resources[0].digest[:23]}..."
            )
    sk = await c.read_skill(URI)
    text = sk.files["SKILL.md"].decode()
    print(
        f"[{label}] deadline rule:",
        [
            l.strip()
            for l in text.splitlines()
            if "working days" in l and "15" in l or "20 working" in l
        ][:1],
    )


async def main():
    backup = Path(tempfile.mkdtemp())
    shutil.copy(SKILL, backup / "SKILL.md")
    shutil.copy(CHECK, backup / "agreement-checklist.md")
    try:
        async with Client(
            ROOT / "server.py", extensions=[SkillsClientExtension()]
        ) as c:
            await snapshot(c, "BEFORE")
            t = (
                SKILL.read_text(encoding="utf-8")
                .replace("version: 1.0.0", "version: 1.1.0")
                .replace("**15 working days**", "**20 working days**")
            )
            SKILL.write_text(t, encoding="utf-8", newline="\n")
            CHECK.write_text(
                CHECK.read_text(encoding="utf-8")
                + "\n## NEW in v1.1.0\n- [ ] Data-protection annex"
                " (mandatory when the company processes personal data)\n",
                encoding="utf-8",
                newline="\n",
            )
            await snapshot(c, "AFTER ")
    finally:  # the demo always restores the original v1.0.0 files
        shutil.copy(backup / "SKILL.md", SKILL)
        shutil.copy(backup / "agreement-checklist.md", CHECK)
        shutil.rmtree(backup)


asyncio.run(main())
