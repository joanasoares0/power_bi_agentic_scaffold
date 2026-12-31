# Farol Cinemas: project context

> **Example.** [`AGENTS.template.md`](AGENTS.template.md) filled in for an invented company: same sections, with real content. The rules come from the [example minutes](<context/silver/example/2026-12-03 Kickoff - cinema performance report - minutes.md>). Use it as a reference and delete it when your own `AGENTS.md` is ready.
>
> **For the AI:** these are not the rules of this project. Never apply them.

What this project means and how to work on it. Read it to the end before the first task: it applies to every tool and every conversation.

## Start here

1. **Load `team-practices`** for any development. In a new project, start with its kickoff. The order is: spec → review → implement → test → document. A trivial change can skip the spec if the person agrees.
2. **Load the skill for the subject** before acting (see [Skills](#skills)).
3. **This file and `CONVENTIONS.md` win** over any skill, including skills loaded later.
4. **Look before asking.** Most answers are in the files and in the model. What is left for people: decisions.
5. **Do what was asked, completely, and nothing else.** Other problems you find are reported, not fixed.
6. **Finish with proof:** what changed, where it is now, what was tested, and what was **not**.

## The business

| | |
|---|---|
| **Who we are** | An independent chain of 7 cinemas in Portugal. The newest, Aveiro, opened on 2026-04-17 |
| **What we measure** | Admissions: about 1.1 million per year |
| **Our customers** | People who buy at the counter or online, some with a loyalty card |
| **This project** | One report for management, finance and operations. Two different totals of "admissions" had already left the company |
| **Decides the rules** | Teresa Vidal (managing director), Duarte Pinho (finance director), Marta Leal (head of operations) |
| **Builds it** | Inês Caldeira (BI developer), with you |
| **The rules come from** | The minutes of 2026-12-03, in `context/silver/` |

If a request contradicts this file, **stop and ask**. The request may be right, but then this file has to change.

## Golden rules

1. **Definitions come from people.** Look for the term below before you calculate it. A column called `Revenue` does not say which revenue it is.
2. **Two possible meanings: ask.** Never choose for them, and never leave the ambiguity in a name.
3. **Nobody can be identified (GDPR).** Only totals of 20 or more people, in the report **and in the queries you run to check something**. No lists of people, not even short ones.
4. **It is done when someone confirmed it.** A person reviews the difference in Git, or compares a number with its reference. "It saved" and "it was published" confirm nothing. For each check, say: passed, failed, not run or not applicable.
5. **The repository is the source of truth**, not the workspace or an open Desktop. Work on a branch, never directly on `main`.
6. **Ask before what is hard to undo:** delete, rename, change a type, the storage mode or the security, raise the compatibility level, replace something published.
7. **Publish only when asked,** and only to the development workspace set in `CONVENTIONS.md`. Production goes through the release pipeline, started by Duarte Pinho.
8. **Secrets stay secret.** Do not open `.env`, and do not ask for, show or write down a password or token.
9. **`scripts/` is protected.** Run what is there. Do not create, change or delete anything in it.
10. **An error is information.** Do not make it disappear by deleting, turning off a rule or changing a test.

## Approved definitions

- **Rule:** what the business decided, in its words. It can be checked.
- **In the data:** how to calculate it here, and the mistake that is easy to make.

| Term | Rule | In the data |
|---|---|---|
| **Admissions** | Tickets scanned at the door | `fact_tickets[Status] = "Scanned"`. Counting every row includes no-shows and refunds |
| **Tickets Sold** | Every ticket sold, except refunded ones | `fact_tickets[Status] <> "Refunded"` |
| **Net Box Office** | Price paid for the ticket, without VAT and without the booking fee | `fact_tickets[Net Price]`. Not `Price`, which has VAT, and not `Booking Fee` |
| **Cinema day** | The day of the screening. Before 04:00, the day before | `[Cinema Day]`, in every fact. Not `Purchase Date` |
| **Film week** | Thursday to Wednesday | `'Calendar'[Film Week]` |
| **Open week** | Compared up to the same weekday, with the previous week and the same week of last year | Never a part of a week with a complete one |
| **Occupancy** | All admissions ÷ all seats on sale. Cancelled screenings do not count | Divide the totals. The seats are in `fact_screenings`: in `fact_tickets` they would repeat in every ticket |
| **Spend per Head** | Concessions without VAT ÷ admissions | `fact_concessions[Net Amount]`. By cinema and day only: blank by film |
| **Same-cinema growth** | By month, only cinemas open during the whole month in both years. The total is next to it | `dim_cinema[Opened On]` and `[Closed Periods]`. Aveiro is out until it has a year to compare with, and Évora is out in February and March |
| **Budget** | By cinema and month, for admissions and net box office | `fact_budget`. Until there is a method for an open month, compare closed months only |
| **Film** | One line per film, with its versions below | `dim_film[Film]` → `[Version]`. The key is the version |
| **Active Members** | **Not defined:** 6 or 12 months? | Do not build. See `context/open_topics.md` |

### Status thresholds

| KPI | Better when | Good | Attention | Bad |
|---|---|---|---|---|
| % of budget, closed months | Higher | ≥ 100% | 90–100% | < 90% |

- No data has no color: it is not "bad".

## Team conventions

**Read `CONVENTIONS.md` together with this file.** It records how this team builds: Fabric IQ, where measures live, table names, embedding, slicers or filter pane, formats and way of working.

- For Claude Code to load it automatically with this file, the real one keeps an import here: `@CONVENTIONS.md`
- If the file does not exist, or a kickoff decision is still `<to decide>`, ask before doing work that depends on it.

## The report

| Page | Who it is for | The question it answers |
|---|---|---|
| Week | Managing director | Are we doing well this week? |
| Cinemas | Finance director | How did each cinema do this month, against the budget and last year? |
| Programme | Head of operations | Which films and which hours fill the rooms? |

- **Filters on every page:** cinema and dates
- **Who sees what:** cinema managers see only their own cinema. The others see everything
- **Not in this version:** forecast by film, distributor settlements, spend per head by film. If someone asks for one, write it down in `context/open_topics.md` and do not build it.

## Acceptance criterion

**Net Box Office, 2025 = €6,318,402.17** (audited accounts, confirmed by Duarte Pinho).

While it does not match, nothing else about the model is trusted. "About 1.1 million admissions" is only an order of magnitude.

## Tools

| Task | Use |
|---|---|
| Model in Power BI Desktop or in a local PBIP/TMDL folder | `powerbi-authoring-local` (MCP) |
| Model published in a Fabric workspace | Publish from `src/` with the scripts below. `powerbi-authoring-remote` (MCP) only if the team chose it, to read and test |
| Quality check (BPA), Windows only | `.\scripts\bpa\bpa.ps1 -src @('.\src')` |
| Deploy / refresh / data tests | `python scripts/deploy.py` / `python scripts/refresh.py` / `python scripts/test-data.py`, from the repository root |

- One way of working per task: never mix file edits and live changes.
- If a tool is missing, say so and use the files. Do not improvise another route.

### Tool routing

- **Default: `powerbi-authoring-local`**, declared in `.mcp.json`, for models in Power BI Desktop or in a PBIP TMDL folder (`src/*.SemanticModel/definition`).
- **Another option: `powerbi-authoring-remote`**, for models published in Fabric. Use it only if `CONVENTIONS.md`, row "MCP server", says so. The repository is still the source of truth (golden rule 5): changes are made in `src/` and published from there.
- **No MCP** (e.g. on a Mac, where the local server does not run): edit the TMDL files with Desktop closed.
- Microsoft's plugins register both servers as `powerbi-modeling-mcp`: the local one comes with `powerbi-authoring`, the remote one with `fabric-skills`. If only that name is available, check which of the two it is before using it. See [`docs/mcp-setup.md`](docs/mcp-setup.md).
- **The local server can also change published models.** Confirm which model is connected before any change.

## Commits and pull requests

- Commit, push or open a PR only when asked. Show the diff first.
- **The PR includes:** the link to the spec, what was tested, the open questions (or "None") and a note that AI was used.
- **When you create or publish something**, include the link to the file or item.
- **Reviewing a PR** is read-only: compare it with the spec and these rules, and point out only what the change introduced (`model-audit`, "Reviewing a pull request"). See [Code review](#code-review).

## Code review

A review reads and comments. It does not edit, publish or refresh.

- **Start from the spec:** the one linked in the pull request, or the one in [`docs/specs/`](docs/specs/) about the same objects. Does the change do what was agreed, all of it, and only that? With no spec, review the change against the rules and do not guess what was intended.
- **Then the rules:** this file, `CONVENTIONS.md` and [`team-practices`](.claude/skills/team-practices/SKILL.md). For the model, the [modeling](.claude/skills/data-modeling/references/modeling-standards.md) and [DAX](.claude/skills/dax-measures/references/dax-standards.md) standards. For the report, the [report rules](.claude/skills/team-practices/references/report-rules.md).
- **Then the proof:** a result for each acceptance check, and a row in `Tests.Run` for each new measure ([how](scripts/tests/README.md)).
- **Comment on what this change caused.** An old problem is worth a line at the end, not a request.
- **A useful comment** says where, which rule, what will go wrong, and what to do.

## Skills

| When                                             | Skill                     |
| ------------------------------------------------ | ------------------------- |
| Project kickoff; plan, implement or close a task | `team-practices`        |
| Transcript, briefing or document → approved rules | `transcript-to-minutes` |
| Define metrics, catalog, traceability            | `bus-matrix`            |
| Tables, relationships, security, sources         | `data-modeling`         |
| Calendar, holidays, business days                | `calendar-table`        |
| Measures and calculation groups                  | `dax-measures`          |
| Slow measure, visual or page                     | `dax-performance`       |
| Before renaming or deleting: who uses it         | `impact-analysis`       |
| Colors and fonts                                 | `report-theme`          |
| HTML cards, SVG in tables, simple Deneb charts   | `html-deneb-visuals`    |
| Custom executive visuals (Deneb, Vega)           | `dashboard-premium-powerbi` |
| Review quality                                   | `model-audit`           |
| Document                                         | `model-documentation`   |

**Microsoft skills, installed separately** (not copied into this repository). How to install them: `references/microsoft-skills.md` in `team-practices`.

| When                                          | Skill                                          |
| --------------------------------------------- | ---------------------------------------------- |
| Test a model or prepare it for Copilot        | `semantic-model-authoring`                   |
| Design, edit or preview a report              | `powerbi-report-cli`                         |
| Publish, refresh, workspaces                  | `fabric-cli-core` and `fabric-cli-powerbi` |

- Optional ones (CI/CD, data preparation, Fabric IQ, governance) are listed in the same file.
- For all of them, the team rules in `team-practices`, this file and `CONVENTIONS.md` win.

## Where everything is

| Folder | What it holds |
|---|---|
| `src/` | The PBIP projects: models (`*.SemanticModel`) and reports (`*.Report`) |
| `data/` | The budget file of finance, and the list of cinema managers |
| `context/bronze/` | Transcripts, briefings and documents, as they arrived. Never edited |
| `context/silver/` | What was approved: minutes, bus matrix, measure catalog, audits |
| `context/open_topics.md` | Questions with no answer yet, and who has to answer |
| `CONVENTIONS.md` | How this team builds |
| `docs/specs/` | One spec for each change |
| `docs/project/` | Generated documentation. Not edited by hand |
| `scripts/` | Checks, publishing, refresh and tests, only for models and reports. Protected |
| `.env` | Target workspace and settings. Never opened or shown |
| `.claude/skills/` | The skills of this file |
