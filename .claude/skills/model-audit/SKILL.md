---
name: model-audit
description: Reviews a Power BI semantic model and report before publishing, or in a pull request, by reading the TMDL and PBIR files and comparing them with the definitions in AGENTS.md, the team conventions, the measure catalog and known best practices (complementing the Best Practice Analyzer, BPA). Delivers findings with severity, evidence and suggested fix, and changes nothing. Use for an audit, quality or security review, "is this ready to publish?", "what is wrong with this model?", a pull request review, or to decide whether a published report is worth keeping.
---

# Model and report audit

An independent look, before someone else finds the problem in a meeting.

- **It only reads.** No fixes during the audit, not even small ones: the list of what was wrong would no longer be true. Approved fixes come later, each with the skill in the last column.
- **It has evidence.** Each finding names the object and the file. Each rule that passed is listed too, because a rule that is not mentioned was perhaps not checked.
- **It thinks about consequences.** A deviation that harms nobody in this model is not a finding.

> `fact_sales`, `Invoiced Revenue` and the other names are **examples**. Translate each rule to the real objects first. A rule with no equivalent is "Not applicable", with the reason.

## Prepare

1. **The files are complete:** the person saved in Desktop, or closed it.
2. **With MCP,** only `List`, `Get` and the queries in [Check the numbers](#check-the-numbers).
3. **Read** `AGENTS.md`, `CONVENTIONS.md`, the catalog, the model and the report.
4. **Ask who uses it.** The same problem is worse in a model that the whole company shares.
5. **Run the automatic checks,** if the project has them (`scripts/bpa/`), and include their results. They know the good practices and not the business: a clean result is where this audit starts. Never change or silence one of their rules here.

**When rules disagree,** `CONVENTIONS.md` wins, then `AGENTS.md`, then the tables below. A kickoff decision that is still open is a Warning, with the rules that could not be checked because of it.

## Severity

| | Means | Publish? |
|---|---|---|
| **Error** | Someone will see a wrong number, or data they should not | No |
| **Warning** | It works today, and will cost time or trust | Yes, with a plan |
| **Info** | Better, not necessary | Yes |

Look first for wrong numbers, then security, then design, speed and ease of use.

## Rules: model

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| MOD01 | Auto date/time is off: no `LocalDateTable_*` or `DateTableTemplate_*` | Warning | `data-modeling` |
| MOD02 | The Calendar is marked as date table: `dataCategory: Time`, and `isKey` in its date | Error | `calendar-table` |
| MOD03 | Relationships filter in one direction (no `bothDirections`) | Error | `data-modeling` |
| MOD04 | No many-to-many relationships, except documented ones | Warning | `data-modeling` |
| MOD05 | Only one road from each dimension to a fact. E.g. the salesperson is not connected to the store too | Error | `data-modeling` |
| MOD06 | Every table is connected to something. `_Measures`, calculation groups, field parameters and security tables are not, on purpose | Warning | `data-modeling` |
| MOD07 | Facts reach the Calendar by a column with no time | Error | `data-modeling` |
| MOD08 | Other dates of a fact have the relationship chosen in `CONVENTIONS.md`: inactive, by default | Error | `calendar-table` |
| MOD09 | Keys on the "one" side unique and not blank; no fact rows without a match (needs data) | Error | source |
| MOD10 | Both columns of each relationship have the same data type | Error | `data-modeling` |
| MOD11 | No inactive relationship that no measure uses | Info | `data-modeling` |
| MOD12 | The calendar has no gaps and covers every date in the facts | Error | `calendar-table` |
| MOD13 | Server, database and folder in parameters; no credentials in the model | Error if there is a credential, otherwise Warning | `data-modeling` |
| MOD14 | Large facts with partitions or incremental refresh | Info | `data-modeling` |
| MOD15 | Incremental refresh: `RangeStart` and `RangeEnd` are Date/Time, and the filter includes **one** end only (`>=` and `<`). With both, rows are counted twice | Error | `data-modeling` |
| MOD16 | Two or more calculation groups have an explicit and different `precedence` | Warning | `data-modeling` |

## Rules: security

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| SEC01 | Row-level security exists when `AGENTS.md` requires it, and someone with no mapping sees nothing | Error | `data-modeling` |
| SEC02 | Hidden columns and perspectives are not being used as security | Error | `data-modeling` |
| SEC03 | Personal or sensitive columns that nobody needs are not in the model | Error | `data-modeling` |
| SEC04 | RLS filters are simple, and not on a table that also uses `USERELATIONSHIP` | Warning | `data-modeling` |
| SEC05 | No RLS filter ends in `TRUE()` for whoever falls outside the condition: that person sees everything | Error | `data-modeling` |

- Who really sees what is confirmed with the testing rules in `team-practices`. The members of a role are in the service, not in the files.

## Rules: columns

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| COL01 | Keys are hidden | Warning | `data-modeling` |
| COL02 | Numbers that make no sense added up (keys, years, months, prices) have `summarizeBy: none` | Warning | `data-modeling` |
| COL03 | Money is `decimal`, not `double` | Warning | `data-modeling` |
| COL04 | Names with an order of their own (months, weekdays) use a hidden number to sort | Info | `calendar-table` |
| COL05 | Places with repeated names have a hierarchy (`City > District`) | Warning | `data-modeling` |
| COL06 | Each calculated column is in the catalog | Warning | `bus-matrix` |
| COL07 | Every visible table and column with a non-obvious meaning has a description | Warning | `data-modeling` |
| COL08 | No unused columns, or high-cardinality columns without a purpose (GUIDs, free text, times) | Warning | `data-modeling` |
| COL09 | No calculated column that could be done at the source or in Power Query | Info | `data-modeling` |
| COL10 | Names follow decision K3 and a single pattern, with no leading or trailing spaces | Warning | `data-modeling` |

## Rules: measures

"Catalog first" means: the definition or the draft is corrected with `bus-matrix`, and then the model with `dax-measures`.

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| DAX01 | Measures are where decision K2 says: in the tables they describe if **linked to Fabric IQ**, with no `_Measures`; otherwise all in `_Measures` | Error if linked to Fabric IQ, otherwise Warning | `dax-measures` |
| DAX02 | Each measure has a folder, a description and, unless it returns text, a format | Warning | `dax-measures` |
| DAX03 | Each measure has a `CatalogID` that exists in the catalog | Warning | `dax-measures` |
| DAX04 | Nothing was built without approval: no measure outside the catalog, and none `Pending`, unless `Notes` says `In review since` (then see DAX20) | Error | `bus-matrix`, then `dax-measures` |
| DAX05 | Name, folder and format match the catalog | Warning | `dax-measures` |
| DAX06 | Ratios use `DIVIDE` | Warning | Catalog first |
| DAX07 | Errors are prevented, not hidden: no `IFERROR` or `ISERROR` | Warning | Catalog first |
| DAX08 | `CALCULATE` filters columns. `FILTER` over a complete table only when there is no other way | Warning | Catalog first |
| DAX09 | What takes several rows (an order, a visit) is counted by its ID, not by its rows | Error | Catalog first |
| DAX10 | Revenue is what was charged, not price list × quantity | Error | Catalog first |
| DAX11 | The past is not filtered by the status of today (e.g. only contracts that are active now) | Error | Catalog first |
| DAX12 | A name that can mean two things has a qualifier (`Invoiced Revenue`, not `Revenue`) | Error | `bus-matrix` |
| DAX13 | No measure in an error state or with a broken reference | Error | `dax-measures` |
| DAX14 | No averaging of ratios, summing of balances over time, or mixing of currencies or units | Error | Catalog first |
| DAX15 | No two measures with the same definition, or that only point to another | Warning | `bus-matrix` |
| DAX16 | Columns written with the table, measures without it | Info | Catalog first |
| DAX17 | No `1 - x / y`, no `EVALUATEANDLOG`, `TREATAS` instead of `INTERSECT` | Warning | Catalog first |
| DAX18 | Color and status measures handle blank and use the thresholds in `AGENTS.md` | Warning | Catalog first |
| DAX19 | `REMOVEFILTERS`, `ALL` or `ALLSELECTED` only where the description explains why | Warning | Catalog first |
| DAX20 | `Status` in the catalog matches the model: `Created` and `Validated` exist in it, no `Approved` measure is waiting without a reason, and none in the model still has an older definition (`Approved`, or `Pending` with an `In review since` note) | Warning | `Pending`: `bus-matrix`. Others: `dax-measures` |
| DAX21 | With a calculation group in the model, no item does arithmetic on measures that return text without checking `ISNUMERIC` | Error | Catalog first |

## Rules: report

"Report" means the report rules of `team-practices` and Microsoft's `powerbi-report-cli`, which has its own complete design checklist.

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| REP01 | Each field in a `visual.json` exists in the model, with the same name | Error | report |
| REP02 | **Nobody can be identified:** no personal ID, name or date of birth in a table, axis or tooltip | Error | report |
| REP03 | Titles use the complete name of the measure (DAX12) | Error | report |
| REP04 | Colors and fonts come from the theme, not from the visual | Warning | `report-theme` |
| REP05 | The filters that `AGENTS.md` promises are on every page, in the form chosen in K5 | Warning | report |
| REP06 | A number that ignores a filter of its page says so (e.g. a target next to a product slicer) | Info | report |
| REP07 | The project's theme is the one in use (`customTheme`) | Info | `report-theme` |
| REP08 | At most 20 visible visuals per page (target: up to 12) and 10 pages per report | Warning | report |
| REP09 | Alt text on every visual with data | Warning | report |
| REP10 | Drill-through and tooltip pages hidden; drill-through with a Back button | Warning | report |
| REP11 | No unused custom visuals | Info | report |
| REP12 | "Show items with no data" off, unless justified; few Top N and advanced filters per page | Info | report |
| REP13 | No bars that do not start at zero, no dual axis with different units | Error | report |
| REP14 | Embedded report (decision K4): filter pane not used, and hidden | Error | report |
| REP15 | Custom visuals (HTML, Deneb and others) only as allowed in `CONVENTIONS.md`; no external URL, font, image or script | Error | `html-deneb-visuals` |
| REP16 | HTML and Deneb visuals show a state for no data, and status is never color alone | Warning | `html-deneb-visuals` / `dashboard-premium-powerbi` |
| REP17 | No R or Python visuals (`scriptVisual`, `pythonVisual`): they [stop working in May 2027](https://learn.microsoft.com/power-bi/connect-data/service-python-packages-support). The fix is to **replace** them, not to improve them | Error | `html-deneb-visuals` |
| REP18 | Keyboard order (`tabOrder`) follows the reading order, and no visual with data has a negative value (it cannot be reached with the keyboard) | Warning | report |
| REP19 | Buttons, bookmarks and interactions point to pages and visuals that still exist: a broken one gives no error | Warning | report |
| REP20 | No hidden or locked filter that changes the numbers without the page saying so | Error | report |
| REP21 | Every theme and image registered in `report.json` exists in `StaticResources/`: a missing one can stop the report from opening | Error | `report-theme` |
| REP22 | Measures that return SVG have the data category `Image URL`, handle the total row and have the number in a column next to them | Warning | `html-deneb-visuals` |

- **Accessibility:** the files prove the alt text, the order and the fixed colors. Reading with the keyboard and with a screen reader must be tested in the open report: list it as not checked.
- **Visual count (REP08)** is a sign, not a proof, of slowness. To know, measure with `dax-performance`.

## Rules: Copilot and data agents

Only if `CONVENTIONS.md` says they are used. Otherwise, "Not applicable". How to fix: `ai-readiness.md` in `data-modeling`.

| ID | Must be true | Severity | Fixed with |
|---|---|---|---|
| AI01 | Visible measures and columns have a description, with the meaning in the first 200 characters | Warning | Measures: catalog first. Columns: `data-modeling` |
| AI02 | No abbreviations or names with two meanings among the visible objects | Warning | `bus-matrix` / `data-modeling` |
| AI03 | The AI instructions say the same as `AGENTS.md` | Error | `data-modeling` |
| AI04 | The AI data schema is not being used as security | Error | `data-modeling` |
| AI05 | There is a list of test questions with confirmed answers, and the result of the last test | Warning | `data-modeling` |

## Check the numbers

Only with a connection to the model. Totals only, never people (privacy rule in `AGENTS.md`).

1. **The acceptance criterion,** with its filter: the exact value.
2. **Every measure, with no filter:** none gives an error.
3. **Percentages of a whole:** from 0% to 100%.
4. **The main averages:** a value that the business recognizes.

With no connection, say that this part was **not checked**. Never write "ready to publish" without point 1.

## Is a published report still worth keeping?

Only when asked. The numbers come from the report's [usage metrics](https://learn.microsoft.com/power-bi/collaborate-share/service-modern-usage-metrics), which the person opens in the Service.

- **They cover only 30 days.** A monthly, quarterly or yearly report can look unused and not be.
- **Leave out** whoever builds and supports the report.
- **Views of the report** are reliable. **Views of each page** are not: some are never recorded. Do not call a page unused because of them.
- People who get the report by e-mail subscription may not appear.
- Few viewers out of many with access can mean that nobody told them about it, not that the report is bad.
- Conclude with one of: keep, make it known, redesign or retire. **Retire only with the owner's confirmation**, and keep the files in Git.

## Reviewing a pull request

Only what the change **introduced or made worse**. Old problems go in one line at the end, not in the review.

1. **Against the spec** in `docs/specs/`: what is missing, what does something else, what nobody asked for. If there is no spec, do not invent its requirements.
2. **Against the rules** above, only for the objects that changed.
3. **The proof:** each acceptance check has a result, and new measures have tests.
4. **What it breaks:** something renamed or deleted that others use (`impact-analysis`).

Each comment has the line, the rule or requirement, what will happen because of it, and a fix.

## Gate: how to deliver

1. **In the chat:** the number of errors, warnings and infos, the errors in one line each, and the conclusion: ready, or not ready, to publish.
2. **In `context/silver/audit/YYYY-MM-DD audit.md`:**
   - **Findings:** ID, severity, object, file, what is wrong, suggested fix, who fixes it.
   - **Passed:** the rules with no findings.
   - **Not applicable, exceptions and not checked,** each with its reason. An exception agreed today saves the discussion in the next audit.
3. **Ask which ones to fix.** On a branch, with the skill of each one. Then audit again.

- Something wrong that no rule covers is an **Info**, marked "no rule". Suggest adding the rule.
- Names of objects and totals only. No personal data in the audit.
