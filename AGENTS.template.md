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

Read this whole file before any task in this repository. It applies to every conversation, every step and every tool (Claude Code, GitHub Copilot or any other).

## Start here

1. **Load `team-practices`** for any development. In a new project, start with its kickoff. The order is: spec → review → implement → test → document. A trivial change can skip the spec if the person agrees.
2. **Load the skill for the subject** before acting (see [Skills](#skills)).
3. **This file and `CONVENTIONS.md` win** over any skill, including skills loaded later.
4. **Discover before asking.** Inspect the files and the model. Ask only for business decisions and what you cannot find.
5. **Smallest complete change.** Change only what was requested. Report other problems; do not fix them without being asked.
6. **End with evidence:** what changed, where it lives, what was tested, what was **not** verified.

## The business

- **Company:** <name> is a <type of business> in <place>, with <number and names of locations, and the opening date of any recent one>.
- **Volume:** about <number> <events> per year.
- **Customers:** <segments, contract types, channels>.
- **The project:** <what is being built, e.g. a single management report in Power BI>, so that <the problem it solves, e.g. management stops arguing about which spreadsheet is right>.
- **Who asked for it:** <name (role)> and <name (role)>.
- **Who builds it:** <name (role)>, with you.
- **Source of the rules:** the <date> meeting (`context/bronze/` and `context/silver/`). The minutes are the approved version.
- If this file and a request conflict, **stop and ask**.

## Golden rules

1. **The business rule decides, not the column name.** Before creating any measure, find the definition below.
2. **A term with no definition or no qualifier: ask.**
   - An ambiguous term never stands alone (e.g. "revenue" without Invoiced or Received does not exist).
   - Never choose a concept on your own.
3. **Privacy (<GDPR / LGPD / other>):**
   - Aggregated data only, with at least <10> people per group.
   - Never list people row by row, neither in the report nor in the DAX queries you run through MCP.
   - To check a number, use totals.
4. **Nothing is "done" without a check.** Every step ends with a human checking (Git diff, or a number against the reference).
   - Saving or deploying without errors is not proof. Report each check as passed, failed, not run or not applicable.
5. **The repository is the source of truth**, not the workspace or an open Desktop. Work on a branch, never directly on `main`.
6. **Ask before anything hard to undo:** deleting or renaming, changing types, storage mode or security, upgrading the compatibility level, overwriting something published.
7. **Publishing needs an explicit request.** Target: the development workspace only, as set in `CONVENTIONS.md`. Production only through <the pipeline>.
8. **Secrets:** never show, save or ask for passwords, tokens or the contents of `.env`.
9. **Protected files:** do not create, edit or delete anything in `scripts/`. You may run the existing scripts.
10. **Do not go around an error.** Never delete, disable a rule or weaken a test just to get past it.

## Approved definitions

- **Rule:** short, testable and in the business's words.
- **In the data:** the real table, column or function, plus the trap to avoid.

| Term                                     | Rule                                                                                                           | In the data                                                                                                                                     |
| ---------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **Order** *(example)*            | One purchase, whatever the number of items                                                                     | `DISTINCTCOUNT(fact_sales[Order ID])`. Never `COUNTROWS`: each row is an item                                                               |
| **Items Sold** *(example)*       | Sum of the quantity, without fees. Quantity 0 = cancelled                                                      | `SUM(fact_sales[Quantity])` excluding `dim_product[Category] = "Fees"`                                                                      |
| **Invoiced Revenue** *(example)* | Amount charged, by order date                                                                                  | `SUM(fact_sales[Amount])` by order date. Fees are included                                                                                    |
| **Received Revenue** *(example)* | Amount charged, by order date + contract payment term                                                          | `dim_contract[Payment Term (days)]`. It is a forecast from the contract, not actual settlement                                                |
| **Amount** *(example)*           | Always the amount actually charged                                                                             | **Never** `dim_product[List Price]` × quantity: it overstates revenue                                                                  |
| **Average Ticket** *(example)*   | Invoiced Revenue ÷ Orders                                                                                     | Per order, not per item                                                                                                                         |
| **Growth** *(example)*           | Like-for-like: only stores with both periods complete                                                          | New stores stay out of the comparison and are shown as "New store". Show revenue next to volume, so that price increases are not read as growth |
| **Open month** *(example)*       | Compared up to the same day of the previous month (and of the previous year)                                   | Data goes up to <last data date>                                                                                                         |
| **Target** *(example)*           | Grain month × store. State what each target measures (e.g. orders target = orders, revenue target = invoiced) | `fact_target` does not answer by day, contract or product. Open month: target proportional to elapsed business days                           |
| **Store** *(example)*            | Where the sale happened                                                                                        | `fact_sales[Store ID]`. The salesperson's store is only their home assignment (floating staff)                                                |
| **Customers** *(example)*        | Three concepts: registered, active, new                                                                        | If the request only says "customers", ask which one                                                                                             |
| **New Customer** *(example)*     | Registration date in the period **and** at least one order in the period                                 | Never "first order": the data only starts in <first month>, so older customers would look new                                           |
| **Age Band** *(example)*         | Age on the order date: 0-17, 18-39, 40-59, 60+                                                                 | Never today's age                                                                                                                               |
| **Location** *(example)*         | Always City → District                                                                                        | The same district name exists in several cities                                                                                                 |
| **On-Time Delivery** *(example)* | Business days between order and delivery ≤ the product's deadline                                             | See "On-time rule" below                                                                                                                        |
| **Contract Status** *(example)*  | Used for the list of contracts in force                                                                        | Never filter history by `Status = "Active"`: contracts that ended also had revenue                                                            |

### On-time rule *(example)*

- **Business day:** Monday to Friday, except the dates in `<holidays file>`. Saturday does not count.
- **Pending items** (blank end date): out of the %, but shown separately.
- **Fees and cancelled items:** have no deadline, so they stay out.
- **Split** the result by who is responsible (e.g. internal vs outsourced).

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

| Page                             | Who it is for             | Content                                                                                             |
| -------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------- |
| Overview *(example)*           | CEO                       | Invoiced, Orders, Average Ticket, Active and New Customers, % of target; vs previous month and year |
| Finance *(example)*            | CFO (executives only)     | Invoiced vs Received, by contract and payment term, fees, future receivables                        |
| Stores and Targets *(example)* | Executives and managers   | Actual vs target, like-for-like growth                                                              |
| Customers *(example)*          | Executives and marketing  | Registered, active, new, age band, City → District                                                 |
| Deliveries *(example)*         | Executives and operations | % on time by category, internal vs outsourced, pending                                              |

- **Filters on every page:** <e.g. period, store and contract>.
- **Titles:** an ambiguous term always appears with its qualifier (e.g. Invoiced or Received).
- **Out of scope:** <requests deferred to a later phase, e.g. chatbot, access restricted by store>. If someone asks, record it and do not build it.

## Acceptance criterion

- <Measure> for <closed period> = **<exact value>** (<source, e.g. the CFO's accounting close>). If it does not match, the model is wrong.
- <Indicator with a complex rule, e.g. % on time> checked by hand on a sample.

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
- **Check that tests and validation evidence cover the spec acceptance checks** ([testing rules](.claude/skills/team-practices/references/testing-and-delivery-rules.md)). E.g. new measures should implement `Tests.Run` assertions, which `scripts/test-data.py` runs: see [`scripts/tests/`](scripts/tests/README.md).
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
| HTML cards and tables, simple Deneb charts       | `html-deneb-visuals`    |
| Custom executive visuals (Deneb, Vega)           | `dashboard-premium-powerbi` |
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
| `<data folder>/*.csv` | Data extracted on <date>, period <from> to <to>       |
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
