---
name: model-audit
description: Audits a Power BI semantic model and report against best practices (in the style of Tabular Editor's Best Practice Analyzer) and against the business rules in AGENTS.md, by reading the TMDL and the PBIR. Produces a findings report with severity, object, file and suggested fix, and fixes nothing without approval. Use when the request involves audit, review, best practices, BPA, Best Practice Analyzer, quality checklist, "is the model ready?", "review the model" or before publishing.
---

# Model and report audit

AI says "done" too early. This skill is the **Verify** step: it reads the whole project, compares it with the rules below and delivers a list of findings.

- **It fixes nothing on its own.** Each fix goes to the skill that owns the subject, with your approval.
- Read `AGENTS.md` before starting. The business rules there are audit rules too.

> Names such as `fact_sales`, `dim_store` or `Invoiced Revenue` are **examples**. Before auditing, translate each rule into the project's real objects. If a rule has no equivalent in the project, list it as "Not applicable", with the reason.

## Before auditing

1. **Without MCP:** close Power BI Desktop or save first (Ctrl+S). The audit reads the files; what was not saved does not exist for it.
2. **With MCP (optional):** with Desktop open, use MCP only to **read** (`List`, `Get`) and for the queries in the "Check the numbers" section. No `Create`, `Update` or `Delete`.
3. Read, in this order:
   - `AGENTS.md` and `CONVENTIONS.md`
   - `context/silver/measure-catalog.csv`
   - `*.SemanticModel/definition/` (`model.tmdl`, `relationships.tmdl`, `tables/*.tmdl`)
   - `*.Report/definition/` (`report.json`, `pages/*/page.json`, `pages/*/visuals/*/visual.json`)

4. Find out who uses the model and whether it is already in production: the same problem is more serious in a model shared across the company.
5. **Automatic tools, if the project has them:** run the Best Practice Analyzer (e.g. Tabular Editor for the model, Fab Inspector for the report) and add its results to the report.
   - The tool does not know the business: a clean result does not replace the rules below.
   - Never change or suppress the tool's rules during the audit.

## The rules

- **`CONVENTIONS.md` wins.** If the team chose something different from a rule, audit against the team's choice.
- **A kickoff decision still open** (`<to decide>`) is a Warning: say which rules could not be audited.
- Check in this order: correct numbers → security and privacy → design → performance → usability.
- Do not report a deviation with no consequence. Explain why it matters **in this model**.

Each rule has an ID, a severity and who fixes it.

- **Error:** wrong number, broken business rule or privacy breach. Do not publish with an open error.
- **Warning:** it works, but will cause problems (performance, maintenance, confused users).
- **Info:** finishing touches.

### Model

| ID | Rule | Severity | Who fixes it |
|---|---|---|---|
| MOD01 | No `LocalDateTable_*` or `DateTableTemplate_*` tables (auto date/time off) | Warning | `data-modeling` |
| MOD02 | `Calendar` marked as a date table (`dataCategory: Time` and the `Date` column with `isKey`) | Error | `calendar-table` |
| MOD03 | No bidirectional relationship (`crossFilteringBehavior: bothDirections`) | Error | `data-modeling` |
| MOD04 | No many-to-many relationship | Warning | `data-modeling` |
| MOD05 | No relationship between dimensions that creates a second path to the same dimension (e.g. `dim_salesperson` → `dim_store`: floating staff inflate their home store) | Error | `data-modeling` |
| MOD06 | No orphan table (without relationships), except `_Measures` and calculation groups | Warning | `data-modeling` |
| MOD07 | `Calendar` connects through **date-only** columns, never through `Date/Time` | Error | `data-modeling` |
| MOD08 | Relationships for secondary dates (e.g. `fact_sales[Delivery Date]` → `Calendar[Date]`) exist and are **inactive** | Error | `calendar-table` |
| MOD09 | Keys on the "one" side unique and not blank; no fact rows without a match (needs data) | Error | source |
| MOD10 | Both columns of each relationship have the same data type | Error | `data-modeling` |
| MOD11 | No inactive relationship that no measure uses | Info | `data-modeling` |
| MOD12 | The calendar has no gaps and covers every date in the facts | Error | `calendar-table` |
| MOD13 | Server, database and folder in parameters; no credentials in the model | Error if there is a credential, otherwise Warning | `data-modeling` |
| MOD14 | Large facts with partitions or incremental refresh | Info | `data-modeling` |

### Security

| ID | Rule | Severity | Who fixes it |
|---|---|---|---|
| SEC01 | Row-level security exists when `AGENTS.md` requires it, and someone with no mapping sees nothing | Error | `data-modeling` |
| SEC02 | Hidden columns and perspectives are not being used as security | Error | `data-modeling` |
| SEC03 | Personal or sensitive columns that nobody needs are not in the model | Error | `data-modeling` |
| SEC04 | RLS filters are simple, and not on a table that also uses `USERELATIONSHIP` | Warning | `data-modeling` |

- To confirm who sees what, follow the testing rules in `team-practices`. Role members are in the service, not in the model files.

### Columns

| ID | Rule | Severity | Who fixes it |
|---|---|---|---|
| COL01 | ID columns hidden (`isHidden`) | Warning | `data-modeling` |
| COL02 | `summarizeBy: none` on IDs, years, month numbers and any numeric column that is not summed | Warning | `data-modeling` |
| COL03 | Monetary columns as fixed decimal (`dataType: decimal`), never `double` | Warning | `data-modeling` |
| COL04 | Sort columns (`Month Number`, `Year Month Number`) hidden, and `Month`/`Year Month` with `sortByColumn` | Info | `calendar-table` |
| COL05 | Hierarchy for nested attributes whose names repeat under different parents (e.g. `City > District`) | Warning | `data-modeling` |
| COL06 | No calculated column outside the catalog (`Type = Calculated column`) | Warning | `bus-matrix` |
| COL07 | Every visible table and column with a non-obvious meaning has a description | Warning | `data-modeling` |
| COL08 | No unused columns, or high-cardinality columns without a purpose (GUIDs, free text, times) | Warning | `data-modeling` |
| COL09 | No calculated column that could be done at the source or in Power Query | Info | `data-modeling` |
| COL10 | Names follow decision K3 and a single pattern, with no leading or trailing spaces | Warning | `data-modeling` |

### Measures and DAX

| ID | Rule | Severity | Who fixes it |
|---|---|---|---|
| DAX01 | Measures where decision K2 says: **linked to Fabric IQ** → in the tables they describe, with no `_Measures` table; **not linked** → all in `_Measures` | Error if linked to Fabric IQ, otherwise Warning | `dax-measures` |
| DAX02 | Every measure has a description (`///`), `displayFolder` and `formatString` | Warning | `dax-measures` |
| DAX03 | Every measure has the annotation with the catalog ID, and the ID exists in the catalog | Warning | `dax-measures` |
| DAX04 | No measure in the model that is outside the catalog, or `Pending` without an `In review since` note in `Notes` (with the note, see DAX20) | Error | `bus-matrix` → `dax-measures` |
| DAX05 | Name, folder and format equal to the catalog's | Warning | `dax-measures` |
| DAX06 | Division with `DIVIDE`, never with `/` between measures | Warning | catalog → `dax-measures` |
| DAX07 | No `IFERROR` / `ISERROR` | Warning | catalog → `dax-measures` |
| DAX08 | No `FILTER` over a whole table inside `CALCULATE` when a column filter does the job | Warning | catalog → `dax-measures` |
| DAX09 | Events recorded over several rows (orders, visits) counted with `DISTINCTCOUNT` of the event ID, never `COUNTROWS` | Error | catalog → `dax-measures` |
| DAX10 | No measure uses a list price for revenue (the amount actually charged is what counts) | Error | catalog → `dax-measures` |
| DAX11 | No measure filters history by a current-status attribute (e.g. `dim_contract[Status]`: contracts that ended also had revenue) | Error | catalog → `dax-measures` |
| DAX12 | No measure named with an ambiguous term and no qualifier (e.g. just "Revenue", without Invoiced or Received) | Error | `bus-matrix` |
| DAX13 | No measure in an error state or with a broken reference | Error | `dax-measures` |
| DAX14 | No averaging of ratios, summing of balances over time, or mixing of currencies or units | Error | catalog → `dax-measures` |
| DAX15 | No two measures with the same definition, or that only point to another | Warning | `bus-matrix` |
| DAX16 | Columns written with the table, measures without it | Info | catalog → `dax-measures` |
| DAX17 | No `1 - x / y`, no `EVALUATEANDLOG`, `TREATAS` instead of `INTERSECT` | Warning | catalog → `dax-measures` |
| DAX18 | Color and status measures handle blank and use the thresholds in `AGENTS.md` | Warning | catalog → `dax-measures` |
| DAX19 | `REMOVEFILTERS`, `ALL` or `ALLSELECTED` only where the description explains why | Warning | catalog → `dax-measures` |
| DAX20 | `Status` in the catalog matches the model: `Created` and `Validated` exist in it, no `Approved` measure is waiting without a reason, and none in the model still has an older definition (`Approved`, or `Pending` with an `In review since` note) | Warning | `Pending`: `bus-matrix`. Others: `dax-measures` |

- "catalog → `dax-measures`" means: fix the DAX in the catalog first (`bus-matrix` skill) and only then in the model.

### Report (PBIR)

| ID | Rule | Severity | Who fixes it |
|---|---|---|---|
| REP01 | Every field used in a `visual.json` exists in the model (table, column or measure with the exact name) | Error | report |
| REP02 | **Privacy:** no visual with a person's ID, date of birth or other personal field in rows, axis or table | Error | report |
| REP03 | No title with an ambiguous term and no qualifier (e.g. "Revenue" without Invoiced or Received) | Error | report |
| REP04 | No local color or font formatting in `visual.json` (formatting comes from the theme) | Warning | `report-theme` |
| REP05 | The common filters defined in `AGENTS.md` (e.g. period, store, contract) available on every page, in the form chosen in decision K5 | Warning | report |
| REP14 | Embedded report (decision K4): filter pane not used, and hidden | Error | report |
| REP06 | A visual whose measure does not respond to a filter on the same page (e.g. target × contract) carries a notice | Info | report |
| REP07 | Custom theme registered in `report.json` (`customTheme`) | Info | `report-theme` |
| REP08 | At most 20 visible visuals per page (target: up to 12) and 10 pages per report | Warning | report |
| REP09 | Alt text on every visual with data | Warning | report |
| REP10 | Drill-through and tooltip pages hidden; drill-through with a Back button | Warning | report |
| REP11 | No unused custom visuals | Info | report |
| REP12 | "Show items with no data" off, unless justified; few Top N and advanced filters per page | Info | report |
| REP13 | No bars that do not start at zero, no dual axis with different units | Error | report |
| REP15 | Custom visuals (HTML, Deneb and others) only as allowed in `CONVENTIONS.md`; no external URL, font, image or script | Error | `html-deneb-visuals` |
| REP16 | HTML and Deneb visuals show a state for no data, and status is never color alone | Warning | `html-deneb-visuals` / `dashboard-premium-powerbi` |

- "report" means: fixed in the report files, following the report rules in `team-practices` and Microsoft's `powerbi-report-cli`, which also has a complete design checklist.

## Check the numbers (only with MCP)

Run, in this order, **aggregated** queries only (privacy rule in `AGENTS.md`):

| Check | Expected |
|---|---|
| Acceptance-criterion measure, with its filter | The **exact reference value** in `AGENTS.md` |
| Main averages (if they exist) | Within the order of magnitude known by the business |
| Percentages of a whole (e.g. % on time, if it exists) | Between 0% and 100% |
| Every measure in the model with no filter | No evaluation error |

- Without MCP, skip this section and say it was left for checking in Desktop.

## Reviewing a pull request

- **Read-only:** no edits, deploys or refreshes.
- Look for the linked spec in `docs/specs/` and compare: goal, scope, approach, acceptance checks. Point out what is missing, what contradicts it and what is out of scope. If there is no spec, do not invent requirements.
- Focus on problems this change **introduced or made worse**. Do not ask for unrelated clean-up.
- Check that there is evidence of tests for each acceptance check, and tests for new measures.
- Each finding cites the changed line, the rule or requirement, the impact and a concrete fix.

## What to deliver

1. **Summary in the chat:** how many errors, warnings and infos, and the sentence "ready to publish" **only** if there is no error.
2. **The report** in `context/silver/audit/YYYY-MM-DD audit.md`, with one row per finding:

   | ID | Severity | Object | File | What is wrong | Suggested fix | Who fixes it |
   |---|---|---|---|---|---|---|

   Plus a **"Passed"** section, with the rules that had no findings. An audit without the list of what passed does not prove the rule was checked.
3. **Ask which findings to fix.** Fix only the approved ones, each through the skill that owns the subject, on a branch. Then run the audit again.

## Cautions

- **Do not fix during the audit.** Auditing and fixing at the same time hides what was wrong.
- **Do not invent rules.** Found something odd that is not on the list? Record it as **Info** with the note "outside the rules" and suggest adding it to the skill.
- **No personal data in the audit report.** Only object names and totals.
- **A false positive is a finding too.** If a rule does not apply (e.g. a table that is orphan on purpose), record the exception in the report, with the reason.
