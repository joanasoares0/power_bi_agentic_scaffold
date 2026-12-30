# <Project name></project>: project context

> **Template. Delete this block once filled in.**
>
> - Copy to the repository root as `AGENTS.md`. For Claude Code, also create a `CLAUDE.md` with two lines: `@AGENTS.md` and `@CONVENTIONS.md`.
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

- **Company:** <name></name> is a <type of business></type> in <place></place>, with <number and names of locations, and the opening date of any recent one>.
- **Volume:** about <number></number> <events></events> per year.
- **Customers:** <segments, contract types, channels>.
- **The project:** <what is being built, e.g. a single management report in Power BI>, so that <the problem it solves, e.g. management stops arguing about which spreadsheet is right>.
- **Who asked for it:** <name (role)> and <name (role)>.
- **Who builds it:** <name (role)>, with you.
- **Source of the rules:** the <date></date> meeting (`Bronze/` and `Silver/`). The minutes are the approved version.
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
7. **Publishing needs an explicit request.** Target: the development workspace only, as set in `CONVENTIONS.md`. Production only through <the pipeline></the>.
8. **Secrets:** never show, save or ask for passwords, tokens or the contents of `.env`.
9. **Protected files:** do not create, edit or delete anything in `<scripts/>`. You may run the existing scripts.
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
| **Open month** *(example)*       | Compared up to the same day of the previous month (and of the previous year)                                   | Data goes up to <last data date></last>                                                                                                         |
| **Target** *(example)*           | Grain month × store. State what each target measures (e.g. orders target = orders, revenue target = invoiced) | `fact_target` does not answer by day, contract or product. Open month: target proportional to elapsed business days                           |
| **Store** *(example)*            | Where the sale happened                                                                                        | `fact_sales[Store ID]`. The salesperson's store is only their home assignment (floating staff)                                                |
| **Customers** *(example)*        | Three concepts: registered, active, new                                                                        | If the request only says "customers", ask which one                                                                                             |
| **New Customer** *(example)*     | Registration date in the period **and** at least one order in the period                                 | Never "first order": the data only starts in <first month></first>, so older customers would look new                                           |
| **Age Band** *(example)*         | Age on the order date: 0-17, 18-39, 40-59, 60+                                                                 | Never today's age                                                                                                                               |
| **Location** *(example)*         | Always City → District                                                                                        | The same district name exists in several cities                                                                                                 |
| **On-Time Delivery** *(example)* | Business days between order and delivery ≤ the product's deadline                                             | See "On-time rule" below                                                                                                                        |
| **Contract Status** *(example)*  | Used for the list of contracts in force                                                                        | Never filter history by `Status = "Active"`: contracts that ended also had revenue                                                            |

### On-time rule *(example)*

- **Business day:** Monday to Friday, except the dates in `<holidays file>`. Saturday does not count.
- **Pending items** (blank end date): out of the %, but shown separately.
- **Fees and cancelled items:** have no deadline, so they stay out.
- **Split** the result by who is responsible (e.g. internal vs outsourced).

## Team conventions

**Read [`CONVENTIONS.md`](CONVENTIONS.md) together with this file.** It records how this team builds: Fabric IQ, where measures live, table names, embedding, slicers or filter pane, formats and way of working.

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

- <Measure></measure> for <closed period></closed> =  (<source, e.g. the CFO's accounting close>). If it does not match, the model is wrong.
- <Indicator with a complex rule, e.g. % on time> checked by hand on a sample.

## Tools

| Task                                                     | Use                                             |
| -------------------------------------------------------- | ----------------------------------------------- |
| Model in Power BI Desktop or in a local PBIP/TMDL folder | <local modeling MCP, e.g. `powerbi-modeling`> |
| Model published in a Fabric workspace                    | <remote MCP, for reading and testing>           |
| Quality check (BPA)                                      | `<command>`                                   |
| Deploy / refresh / data tests                            | `<command>` / `<command>` / `<command>`   |

- One way of working per task: never mix file edits and live changes.
- If a tool is missing, say so and use the files. Do not improvise another route.

## Commits and pull requests

- Commit, push or open a PR only when asked. Show the diff first.
- **The PR includes:** the link to the spec, what was tested, the open questions (or "None") and a note that AI was used.
- **When you create or publish something**, include the link to the file or item.
- **Reviewing a PR** is read-only: compare it with the spec and these rules, and point out only what the change introduced (`model-audit`, "Reviewing a pull request").

## Skills

| When                                             | Skill                     |
| ------------------------------------------------ | ------------------------- |
| Project kickoff; plan, implement or close a task | `team-practices`        |
| Meeting transcript → approved rules             | `transcript-to-minutes` |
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
| `<src/>`              | PBIP project: `*.SemanticModel` and `*.Report`                       |
| `<data folder>/*.csv` | Data extracted on <date></date>, period <from></from> to <to></to>       |
| `Bronze/`             | Raw meeting transcripts (bronze)                                         |
| `Silver/`             | Approved minutes and rules, bus matrix, measure catalog, audits (silver) |
| `CONVENTIONS.md`      | The team's choices and kickoff decisions                                 |
| `docs/specs/`         | One spec per feature or change                                           |
| `docs/project/`       | Generated documentation. Do not edit by hand                             |
| `<scripts/>`          | Validation, deployment and tests. Protected                              |
| `.env`                | Environment settings. Never show its contents                            |
| `.claude/skills/`     | The skills listed above                                                  |
