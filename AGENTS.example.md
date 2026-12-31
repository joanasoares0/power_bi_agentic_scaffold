# Golden Labs: project context

> **Example.** [`AGENTS.template.md`](AGENTS.template.md) filled in for a fictional laboratory: same sections, with real content. The business rules come from the [example minutes](<context/silver/example/2026-12-14 Steering meeting - management report - minutes.md>). Adapted from the `AGENTS.md` by Ana Leticia Sampaio (see [ATTRIBUTIONS.md](ATTRIBUTIONS.md)). Use it as a reference and delete it when your own `AGENTS.md` is ready.
>
> **For the AI:** these are not the rules of this project. Never apply them.

Read this whole file before any task in this repository. It applies to every conversation, every step and every tool (Claude Code, GitHub Copilot or any other).

## Start here

1. **Load `team-practices`** for any development. In a new project, start with its kickoff. The order is: spec → review → implement → test → document. A trivial change can skip the spec if the person agrees.
2. **Load the skill for the subject** before acting (see [Skills](#skills)).
3. **This file and `CONVENTIONS.md` win** over any skill, including skills loaded later.
4. **Discover before asking.** Inspect the files and the model. Ask only for business decisions and what you cannot find.
5. **Smallest complete change.** Change only what was requested. Report other problems; do not fix them without being asked.
6. **End with evidence:** what changed, where it lives, what was tested, what was **not** verified.

## The business

- **Company:** Golden Labs is a clinical analysis laboratory in Rio de Janeiro, with 9 locations (the newest, Recreio, opened on 2026-03-02) plus Home Collection.
- **Volume:** about 60 thousand visits per year.
- **Customers:** private patients and patients from 16 health plans, including SUS.
- **The project:** a single management report in Power BI, so that the board stops arguing about which spreadsheet is right.
- **Who asked for it:** Henrique Vasconcelos (CEO) and Patrícia Lemos (CFO).
- **Who builds it:** Mariana Rocha (BI), with you.
- **Source of the rules:** the 2026-12-14 meeting (`context/bronze/` and `context/silver/`). The minutes are the approved version.
- If this file and a request conflict, **stop and ask**.

## Golden rules

1. **The business rule decides, not the column name.** Before creating any measure, find the definition below.
2. **A term with no definition or no qualifier: ask.**
   - "Revenue" on its own does not exist in this project: it is Invoiced or Received.
   - "Patients" on its own is not enough either: registered, seen or new.
   - Never choose a concept on your own.
3. **Privacy (LGPD):**
   - Aggregated data only, with at least 10 patients per group.
   - Never list patients row by row, neither in the report nor in the DAX queries you run through MCP.
   - To check a number, use totals.
4. **Nothing is "done" without a check.** Every step ends with a human checking (Git diff, or a number against the reference).
   - Saving or deploying without errors is not proof. Report each check as passed, failed, not run or not applicable.
5. **The repository is the source of truth**, not the workspace or an open Desktop. Work on a branch, never directly on `main`.
6. **Ask before anything hard to undo:** deleting or renaming, changing types, storage mode or security, upgrading the compatibility level, overwriting something published.
7. **Publishing needs an explicit request.** Target: the development workspace only, as set in `CONVENTIONS.md`. Production is not defined yet: ask.
8. **Secrets:** never show, save or ask for passwords, tokens or the contents of `.env`.
9. **Protected files:** do not create, edit or delete anything in `scripts/`. You may run the existing scripts.
10. **Do not go around an error.** Never delete, disable a rule or weaken a test just to get past it.

## Approved definitions

- **Rule:** short, testable and in the business's words.
- **In the data:** the real table, column or function, plus the trap to avoid.

| Term | Rule | In the data |
|---|---|---|
| **Visit** | One time the patient came in | `DISTINCTCOUNT(fact_visits[Visit ID])`. Never `COUNTROWS`: each row is an item |
| **Tests Performed** | Sum of the quantity, without fees. Quantity 0 = cancelled | `SUM(fact_visits[Quantity])` excluding `dim_test[Department] = "Reception"` |
| **Invoiced Revenue** | Amount charged, by visit date | `SUM(fact_visits[Amount])` by visit date. Fees are included |
| **Received Revenue** | Amount charged, by visit date + the health plan's payment term | `dim_health_plan[Payment Term (days)]`. It is a forecast from the contract, not actual settlement |
| **Amount** | Always the amount charged on the visit | **Never** `dim_test[Private Price]` × quantity (+40%) |
| **Average Ticket** | Invoiced Revenue ÷ Visits | Per visit, not per test |
| **Growth** | Same locations: only those with both periods complete | Recreio stays out of the comparison and is shown as a new location. Revenue next to volume (6% price increase in January 2026) |
| **Open month** | Compared up to the same day of the previous month (and of the previous year) | Data goes up to 2026-12-10 |
| **Target** | Grain month × location. Visits target = visits. Revenue target = invoiced | `fact_target` does not answer by day, health plan or test. Open month: target proportional to elapsed business days |
| **Location** | Where the visit happened | `fact_visits[Location ID]`. The receptionist's location is only an assignment |
| **Patients** | Three concepts: registered, seen, new | If the request only says "patients", ask which one |
| **New Patient** | Registration date in the period **and** at least one visit in the period | Never "first visit": the data starts in January 2025 |
| **Age Band** | Age on the visit date: 0-17, 18-39, 40-59, 60+ | Never today's age |
| **Patient location** | Always City → District | "Centro" exists in 3 cities |
| **Result on time** | Business days between visit and release ≤ the test's deadline | See "On-time rule" below |
| **Health plan status** | For the list of contracts in force | Never filter history by `Status = "Active"` |

### On-time rule

- **Business day:** Monday to Friday, except the dates in `holidays_rj.csv` (national, state, municipal and optional holidays). Saturday does not count: the lab opens, but only for collection.
- **Pending results** (blank release date): out of the %, but shown separately.
- **Fees and cancelled tests:** have no result, so they stay out.
- **Split** the result by Internal vs Partner lab.

## Team conventions

**Read `CONVENTIONS.md` together with this file.** It records how this team builds: Fabric IQ, where measures live, table names, embedding, slicers or filter pane, formats and way of working.

- For Claude Code to load it automatically with this file, keep this import: @CONVENTIONS.md
- If the file does not exist, or a kickoff decision is still `<to decide>`, ask before doing work that depends on it.

## The report

| Page | Who it is for | Content |
|---|---|---|
| Overview | CEO | Invoiced Revenue, Visits, Average Ticket, Patients Seen, New Patients, % of target; vs previous month and year |
| Finance | CFO (executives only) | Invoiced vs Received, by health plan and payment term, SUS share, fees, received in the coming months |
| Locations and Targets | Executives and managers | Actual vs target by location, same-location growth, Recreio as a new location |
| Patients | Executives and managers | Registered, seen, new, age band, City → District |
| Results | Executives and managers | % on time by department, Internal vs Partner, pending |

- **Filters on every page:** period, location and health plan. The target does not respond to health plan.
- **Titles:** revenue always appears with its qualifier (Invoiced or Received).
- **Audience of the first version:** executives.
- **Out of scope:** WhatsApp bot (phase 2) and access by location for managers. If someone asks, record it and do not build it.

## Acceptance criterion

- Invoiced Revenue for 2025 = **R$ 4,237,874.85** (the CFO's accounting close). If it does not match, the model is wrong.
- % of results on time checked by hand on a sample.

## Tools

| Task                                                     | Use                                             |
| -------------------------------------------------------- | ----------------------------------------------- |
| Model in Power BI Desktop or in a local PBIP/TMDL folder | `powerbi-authoring-local` (MCP)               |
| Model published in a Fabric workspace                    | Publish from `src/` with the scripts below. `powerbi-authoring-remote` (MCP) only if the team chose it, to read and test |
| Quality check (BPA), Windows only                        | `.\scripts\bpa\bpa.ps1 -src @('.\src')`     |
| Deploy / refresh / data tests                            | `python scripts/deploy.py` / `python scripts/refresh.py` / `python scripts/test-data.py`, from the repository root |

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

- **Honor the spec.** Find the development spec linked in the pull request or matching the affected artifacts in [`docs/specs/`](docs/specs/). If a spec exists, review the changes against its goal, scope, approach, acceptance checks and approved deviations. Flag missing requirements, behavior that contradicts the spec and out-of-scope changes. Do not invent requirements when no matching spec exists.
- **Ensure the [`team-practices`](.claude/skills/team-practices/SKILL.md) are applied**, together with `CONVENTIONS.md`. Especially:
  - **Semantic model developments:** the [modeling standards](.claude/skills/data-modeling/references/modeling-standards.md) and the [DAX standards](.claude/skills/dax-measures/references/dax-standards.md).
  - **Report developments:** the [report rules](.claude/skills/team-practices/references/report-rules.md).
- **Check that tests and validation evidence cover the spec acceptance checks** ([testing rules](.claude/skills/team-practices/references/testing-and-delivery-rules.md)). E.g. new measures should implement `Tests.Run` assertions, which `scripts/test-data.py` runs.
- **Keep review read-only.** Do not modify files, deploy artifacts or refresh data. Focus findings on issues introduced or worsened by the changes; do not request unrelated cleanup or redesign.
- **Ground each finding** in the changed code and the specific spec requirement or team rule it violates. Explain the impact and a concrete correction.

## Skills

| When                                             | Skill                     |
| ------------------------------------------------ | ------------------------- |
| Project kickoff; plan, implement or close a task | `team-practices`        |
| Transcript, briefing or document → approved rules | `transcript-to-minutes` |
| Define metrics, catalog, traceability            | `bus-matrix`            |
| Tables, relationships, security, sources         | `data-modeling`         |
| Calendar, holidays, business days                | `calendar-table`        |
| Measures and calculation groups                  | `dax-measures`          |
| Colors and fonts                                 | `report-theme`          |
| Review quality                                   | `model-audit`           |
| Document                                         | `model-documentation`   |

**Microsoft skills, installed separately** (not copied into this repository). How to install them: `references/microsoft-skills.md` in `team-practices`.

| When                                          | Skill                                          |
| --------------------------------------------- | ---------------------------------------------- |
| Test, speed up or prepare a model for Copilot | `semantic-model-authoring`                   |
| Design, edit or preview a report              | `powerbi-report-cli`                         |
| Publish, refresh, workspaces                  | `fabric-cli-core` and `fabric-cli-powerbi` |

- Optional ones (CI/CD, data preparation, Fabric IQ, governance) are listed in the same file.
- For all of them, the team rules in `team-practices`, this file and `CONVENTIONS.md` win.

## Where everything is

| Folder                  | What it holds                                                            |
| ----------------------- | ------------------------------------------------------------------------ |
| `src/`                | PBIP projects: `*.SemanticModel` and `*.Report` folders              |
| `data/*.csv`           | Data extracted on 2026-12-11, period 2025-01-02 to 2026-12-10 (not included in this example) |
| `context/bronze/`     | Raw transcripts, briefings and documents. Never edited                   |
| `context/silver/`     | Approved minutes and rules, bus matrix, measure catalog, audits          |
| `context/open_topics.md` | Unresolved questions, with owner and status                           |
| `CONVENTIONS.md`      | The team's choices and kickoff decisions                                 |
| `docs/specs/`         | Development specs, one per feature, change or refactor                   |
| `docs/project/`       | Generated project documentation. Do not edit by hand                     |
| `scripts/`            | Validation, deployment and tests. Protected                              |
| `scripts/bpa/bpa.ps1` | Windows-only local Best Practice Analyzer. Only covers semantic models and reports. Other Fabric items are not covered |
| `scripts/deploy.py`   | Deploys to the Fabric workspace set in `.env`. Only covers semantic models and reports. Other Fabric items are not covered |
| `scripts/refresh.py`, `scripts/test-data.py` | Refresh and data tests (`Tests.Run`) of the deployed models. Only cover semantic models |
| `.env`                | Target Fabric environment and settings. Never show or print its contents |
| `.claude/skills/`     | The skills listed above                                                  |
