# 🧩 Skills over MCP: an internship-office assistant that ships its procedures with its tools

**An MCP server that serves its tools *and* its organisation's procedures (agent skills) together,
versioned and tamper-evident, using the new MCP Skills extension (SEP-2640).**

*Course project for CS586 (AI for Emerging Applications), Master's in Data Science & AI, MUST University.
All data, names and rules are fictional.*

![Demo](docs/demo.gif)

---

## The problem

General AI assistants get **organisation-specific procedures** wrong: rules that belong to one office,
change every semester, and appear neither in the model's training data nor in the data tools.

Observed in the evaluation: given a student's real record but not the office's procedure, the model said
the submission deadline was *"not specified in the available records"*, never applied the 16-week
maximum duration, and **invented** a data-protection requirement the office doesn't have.

## The idea: tools + skills from one server

| | What it is | Example |
|---|---|---|
| **Tool** | Fetches data or does an exact computation | `compute_submission_deadline(start_date, working_days)` |
| **Skill** | Tells the agent *what to do* with the tools: the office's current procedure | `internship-agreement`: eligibility → company → duration → deadline → documents |

With the Skills extension, the agent **discovers** skills (`skills/list`), **loads** one only when the task
matches it (`resources/read`), then **acts** by calling the same server's tools.
The office owns the skills. When a rule changes, it edits one `SKILL.md`, bumps `metadata.version`, and every
connected host gets the new procedure, with no reinstall by students or developers.

| Alternative | Weakness for this need |
|---|---|
| Plain MCP (tools only) | The procedure stays in the prompt or in the model's guesses (**36%** correct in the evaluation) |
| Local skills (`SKILL.md` installed by each user) | Installed and updated separately from the server, so copies drift out of date |
| RAG over office documents | No fixed workflow, retrieval can miss a rule, and nothing ties the text to the tools or a version |
| **Skills over MCP** | Tools and procedures installed, versioned and updated **together**. Skills load only when relevant |

## What the server provides

**4 tools** over mock JSON data:

| Tool | Returns |
|---|---|
| `get_student_record` | Program, year, credits, academic supervisor |
| `get_company_status` | Framework-agreement status, personal-data processing |
| `get_agreement_status` | Approval stage and signatures already collected |
| `compute_submission_deadline` | Start date minus N working days (exact calculation) |

**2 skills** (v1.0.0):

| Skill | What it does | Bundled file |
|---|---|---|
| `internship-agreement` | Workflow: eligibility, company check, duration, deadline (calls the tools), documents, signature order | `agreement-checklist.md` |
| `internship-report-review` | Checks a final report against the office template and deadline rules | `report-template.md` |

## Results

### 1. `skills/list`: both skills, with versions and SHA-256 fingerprints
```
skill://internship-agreement/SKILL.md
  name: internship-agreement   version: 1.0.0
  file: SKILL.md                   sha256:838f2ddbc348fff0...  1672 bytes
  file: agreement-checklist.md     sha256:4273fd4e2cdfae86...  751 bytes
skill://internship-report-review/SKILL.md
  name: internship-report-review   version: 1.0.0
  file: SKILL.md                   sha256:4abe4bc4fe088594...  784 bytes
  file: report-template.md         sha256:758387f85e02c876...  414 bytes
```
Full output: [`outputs/skills_list_output.txt`](outputs/skills_list_output.txt)

### 2. Live version update, no restart
`bump_demo.py` edits the skill **on a running server** (v1.0.0 → v1.1.0, deadline rule 15 → 20 working days,
new checklist item). The next `skills/list` returns the new version, a new fingerprint and the new rule:

| | Version | SHA-256 of `SKILL.md` | Deadline rule |
|---|---|---|---|
| Before | 1.0.0 | `838f2ddb...` | 15 working days |
| After | 1.1.0 | `22c6b5fb...` | 20 working days |

### 3. Evaluation: tools only vs tools + skills
Three scenarios, each run twice in a fresh chat with the same model. The only difference between the two runs
is the skill. Answers were scored against an answer key written beforehand.

| Scenario | Tools only | Tools + skills |
|---|---|---|
| A: eligible student, active company | 2.5 / 5 | 5 / 5 |
| B: expired company agreement, internship about 17.3 weeks | 1 / 4 | 4 / 4 |
| C: ineligible student (year 2, 58 credits) | 0.5 / 2 | 1.5 / 2 |
| **Total** | **4 / 11 (36%)** | **10.5 / 11 (95%)** |

**Findings**
- Skills supplied the procedure that the data couldn't: exact deadlines (2027-01-11, 2027-02-08) and the
  17-week internship caught. Without the skill, the model improvised rules.
- **A skill is not a guarantee.** In C the skilled answer correctly said "Not eligible", then kept going
  (computed a deadline, listed documents) although step 1 says to stop.
- **The evaluation found a gap in the skill itself:** it says the 10-day vetting delay "is added to the
  timeline" but not how it combines with the deadline.

Prompts (generated from the server's real tool outputs): [`outputs/evaluation_prompts.md`](outputs/evaluation_prompts.md) ·
raw answers: [`docs/appendix_raw_answers.pdf`](docs/appendix_raw_answers.pdf) · full write-up: [`docs/report.pdf`](docs/report.pdf)

## Security: skill text is untrusted input

A skill is a set of instructions the agent will follow, so a tampered skill is riskier than a single tool call
(for example, one that tells the agent to send applicant data elsewhere). Safeguards in the design:
- Every file in `skills/list` carries a **SHA-256 digest**, so any change is detectable (shown in the version-bump demo).
- The host should check the digest and the frontmatter before use, ask for approval per skill, and revoke the
  approval when a file changes.
- Frontmatter cannot widen permissions.

## Run it

Requires [uv](https://docs.astral.sh/uv/) (or `pip install -r requirements.txt`).

```bash
uv sync
uv run python test_client.py        # skills/list -> read a skill -> call a tool
uv run python bump_demo.py          # live version bump 1.0.0 -> 1.1.0 (restores the files afterwards)
uv run python make_eval_prompts.py  # rebuilds outputs/evaluation_prompts.md from real tool outputs
uv run python server.py             # run the MCP server (stdio) for any MCP host
```

Or open [`notebook/Skills_over_MCP_Colab.ipynb`](notebook/Skills_over_MCP_Colab.ipynb) in Google Colab to
reproduce everything in one run.

## Project structure

```
server.py              FastMCP server: 4 tools + skills directory (Skills extension, live reload)
data/                  mock students, companies and agreements (fictional)
skills/
  internship-agreement/       SKILL.md + agreement-checklist.md
  internship-report-review/   SKILL.md + report-template.md
test_client.py         spec-style client: skills/list -> resources/read -> tools/call
bump_demo.py           live version-bump demo
make_eval_prompts.py   builds the 6 evaluation prompts from real tool outputs
outputs/               saved outputs of the scripts
docs/                  report, raw answers, demo video
notebook/              Colab notebook (one-click reproduction)
```

## Limitations

- One run per prompt, one model (ChatGPT, exact version not recorded) and three scenarios: the results
  show a pattern, not a statistical conclusion.
- The host was simulated: tool results and skill text were given to a chat model, rather than an agent
  calling the server live.
- The answer key and the scoring were written by the author.

## Next steps

- Run the evaluation with a live MCP host and several models, with repeated runs.
- Add an explicit "stop" check in the workflow, and make the skill say how the vetting delay combines with the deadline.
- Implement host-side digest pinning and per-skill approval in the test client.

Built with Python and [FastMCP](https://gofastmcp.com) 4.2.6.
