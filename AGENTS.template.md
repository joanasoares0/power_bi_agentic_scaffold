# <Project name>: project context

> **Template. Delete this block once filled in.**
>
> - Copy to the repository root as `AGENTS.md`. Claude Code reads it directly from version 2.1.277. If the project also has a `CLAUDE.md`, that file must import `@AGENTS.md`.
> - See [`AGENTS.example.md`](AGENTS.example.md) for the same structure filled in.
> - The `scaffold-setup` skill can fill in this file with you.
> - Do the same with `CONVENTIONS.template.md`, and settle its kickoff decisions before building anything.
> - Replace every `<...>` with the project's real information.
> - Rows marked *(example)* use a fictional sales model. They are **not approved rules**: adapt them to the project and remove the mark, or delete them.
> - **For the AI:** while a `<...>` or an *(example)* mark remains, treat that item as undefined and ask.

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
| **Who we are** | <what the company does, where, and its size: stores, regions, teams> |
| **What we measure** | <the main event, and about how many per year> |
| **Our customers** | <types of customer, contract or channel> |
| **This project** | <what is being built, and the problem that made someone ask for it> |
| **Decides the rules** | <name (role)>, <name (role)> |
| **Builds it** | <name (role)>, with you |
| **The rules come from** | <minutes and date>, in `context/silver/` |

If a request contradicts this file, **stop and ask**. The request may be right, but then this file has to change.

## Golden rules

1. **Definitions come from people.** Look for the term below before you calculate it. A column called `Revenue` does not say which revenue it is.
2. **Two possible meanings: ask.** Never choose for them, and never leave the ambiguity in a name.
3. **Nobody can be identified (<GDPR / LGPD / other>).** Only totals of <10> or more people, in the report **and in the queries you run to check something**. No lists of people, not even short ones.
4. **It is done when someone confirmed it.** A person reviews the difference in Git, or compares a number with its reference. "It saved" and "it was published" confirm nothing. For each check, say: passed, failed, not run or not applicable.
5. **The repository is the source of truth**, not the workspace or an open Desktop. Work on a branch, never directly on `main`.
6. **Ask before what is hard to undo:** delete, rename, change a type, the storage mode or the security, raise the compatibility level, replace something published.
7. **Publish only when asked,** and only to the development workspace set in `CONVENTIONS.md`. Production goes through <the pipeline>.
8. **Secrets stay secret.** Do not open `.env`, and do not ask for, show or write down a password or token.
9. **`scripts/` is protected.** Run what is there. Do not create, change or delete anything in it.
10. **An error is information.** Do not make it disappear by deleting, turning off a rule or changing a test.

## Approved definitions

- **Rule:** what the business decided, in its words. It can be checked.
- **In the data:** how to calculate it here, and the mistake that is easy to make.

| Term | Rule | In the data |
|---|---|---|
| **Order** *(example)* | One purchase, with any number of items | Count the different `fact_sales[Order ID]`. Each row is an item, so counting rows is wrong |
| **Items Sold** *(example)* | Units delivered or to be delivered. Fees are not items | `fact_sales[Quantity]`, without the category `Fees` |
| **Invoiced Revenue** *(example)* | What we charged, on the day of the order | `fact_sales[Amount]`. Never the price list × quantity: it ignores discounts |
| **Received Revenue** *(example)* | What we expect in the bank, on the day the contract says | Order date + `dim_contract[Payment Term (days)]`. A forecast, not a bank statement |
| **Average Ticket** *(example)* | Invoiced Revenue for each order | Divide the totals. Not the average of the items |
| **Growth** *(example)* | Compares only stores open during both complete periods | The total, with new stores, is shown next to it |
| **Open month** *(example)* | Compared up to the same day | The last day with data is <date> |
| **Target** *(example)* | By month and store | `fact_target` has no product and no day |
| **New Customer** *(example)* | Registered and bought in the same period | The first order in the data is not the first order ever: the data starts in <month> |
| **On-Time Delivery** *(example)* | Business days until delivery, within the deadline of the product | Not delivered yet: shown apart, not counted as late. Business days: `'Calendar'[Business Day Index]` |

### Status thresholds

One place for the limits used by colors, status words and alerts.

| KPI | Better when | Good | Attention | Bad |
|---|---|---|---|---|
| % of target *(example)* | Higher | ≥ 100% | 90–100% | < 90% |
| Budget pace *(example)* | Close to 100% | 90–110% | > 110% or < 90% | <limit> |

- No data has no color: it is not "bad".

## Team conventions

**Read `CONVENTIONS.md` together with this file.** It records how this team builds: Fabric IQ, where measures live, table names, embedding, slicers or filter pane, formats and way of working.

- For Claude Code to load it automatically with this file, keep this import: @CONVENTIONS.md
- If the file does not exist, or a kickoff decision is still `<to decide>`, ask before doing work that depends on it.

## The report

| Page | Who it is for | The question it answers |
|---|---|---|
| Overview *(example)* | Managing director | Are we doing better than last month and last year? |
| Finance *(example)* | Finance director | How much did we invoice, and when does the money arrive? |
| Stores *(example)* | Store managers | Which stores are below target, and since when? |

- **Filters on every page:** <e.g. period and store>
- **Who sees what:** <everyone sees everything, or the rule>
- **Not in this version:** <requests left for later>. If someone asks for one, write it down in `context/open_topics.md` and do not build it.

## Acceptance criterion

**<Measure>, <closed period> = <exact value>** (<where the number comes from, outside Power BI>).

While it does not match, nothing else about the model is trusted. <Other checks: for example, a sample of a complex rule, confirmed by hand by someone.>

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
| `<data folder>` | <Files extracted on which date, with which period> |
| `context/bronze/` | Transcripts, briefings and documents, as they arrived. Never edited |
| `context/silver/` | What was approved: minutes, bus matrix, measure catalog, audits |
| `context/open_topics.md` | Questions with no answer yet, and who has to answer |
| `CONVENTIONS.md` | How this team builds |
| `docs/specs/` | One spec for each change |
| `docs/project/` | Generated documentation. Not edited by hand |
| `scripts/` | Checks, publishing, refresh and tests, only for models and reports. Protected |
| `.env` | Target workspace and settings. Never opened or shown |
| `.claude/skills/` | The skills of this file |
