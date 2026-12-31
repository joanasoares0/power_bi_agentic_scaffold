---
name: dax-measures
description: Creates the calculated columns, DAX measures and calculation group of a Power BI model through the Power BI MCP server chosen by the team (powerbi-authoring-local by default), from the measure catalog (context/silver/measure-catalog.csv). Measures go to the _Measures table, or to the tables they describe when the project is linked to Fabric IQ. Validates each expression before creating it, creates in phases in dependency order and checks the numbers against the reference. Use when the request involves creating, updating or checking DAX measures, calculated columns, averages, % of target, growth, previous month, previous year or calculation groups. Never write DAX that is not in the catalog.
---

# DAX measures through MCP

The measure catalog is the **source of truth**. This skill:

- does not invent measures, change business rules or "improve" the calculation on its own;
- takes each approved row of the catalog, validates the DAX against the model and creates the object through MCP, with name, folder, format and description coming from the catalog.

Read `AGENTS.md` before starting. If the catalog and `AGENTS.md` disagree, **stop and ask**.

- Read [dax-standards](./references/dax-standards.md) before writing or reviewing any DAX, including catalog drafts.
- For common requests (variance, pace, status color, ranking, LTV, churn, RFM), start from [dax-patterns](./references/dax-patterns.md).
- **Project with no catalog:** propose creating one (`bus-matrix`). If the person prefers not to, the approved spec takes its place, and the rest of this skill still applies.

> Table, column and measure names in this skill (`fact_sales`, `Invoiced Revenue`...) are **examples**. Always use the real names from the project's catalog and model.

## Before creating

> These steps are written for the **local** MCP server, the default of this scaffold. No MCP, or the remote server: see [Without the local MCP server](#without-the-local-mcp-server).

1. **With MCP, Power BI Desktop must be open**, with the project's `.pbip` loaded and refreshed.
   - MCP writes to the model in Desktop; the TMDL files only change when the person **saves** (Ctrl+S).
   - Do not edit the `.tmdl` files by hand while Desktop is open.
2. **Work on a branch** (e.g. `measures`), never directly on `main`.
3. **Connect to the right model.** `connection_operations` → `ListLocalInstances`, then `Connect` to the project's instance. If more than one Desktop is open, confirm with the person which is the right one. Never create a measure in the wrong model.
4. **Read the whole catalog:** `context/silver/measure-catalog.csv` (separator `;`, UTF-8 with BOM, doubled quotes inside fields: `""Services""` is `"Services"`). Never read the `.xlsx`: it is only the reading version.
5. **Check the model against the catalog** through MCP (`table_operations`, `column_operations` and `measure_operations` with `List`):
   - every table and column in `Columns Used` exists with the exact name (accents, spaces, parentheses and capitals included);
   - the inactive relationships the measures need exist and are **inactive** (e.g. `fact_sales[Delivery Date]` → `Calendar[Date]`);
   - the `Calendar` covers the whole period the measures need, including future dates calculated in measures (e.g. last order date + longest payment term). Check with a query (`MIN` and `MAX` of `'Calendar'[Date]`). If it does not, stop: the fix belongs to the `calendar-table` skill;
   - whether catalog notes are out of date compared with the model. Tell the person to fix them through the `bus-matrix` skill, without blocking the creation when the rule is unaffected;
   - which catalog measures and columns **already exist**. You will **update**, not duplicate;
   - whether another measure already calculates the same thing under a different name. If so, show it before creating.

   If a table, column or relationship is missing: **stop**. The fix belongs to the `data-modeling` or `calendar-table` skill, not here.

## Step 1: separate what goes in

| Situation in the catalog | What to do |
|---|---|
| `Status = Approved` | Goes into the plan: create it, or update it if it already exists in the model |
| `Status = Created` | Already in the model. Do not touch it. If it was never validated, offer to do it |
| `Status = Validated` | Done. Do not touch it. To change it, the definition goes through `bus-matrix` first |
| `Status = Pending` | **Do not create.** Goes to "I need your confirmation", with the question from the `Notes` column |
| Approved measure that depends on a pending one | Also waits, and say why |
| Item that is not in the catalog (a "Current" item in the calculation group, a measure "that would be useful") | Do not create. Suggest adding it to the catalog through the `bus-matrix` skill |

- Always read the status from the CSV: it may have changed since the last conversation.

## Step 2: where the measures go

Check decisions K1 and K2 in `CONVENTIONS.md`. In this skill, **the measure's host table** means the result of this step.

| Linked to Fabric IQ? | Host table |
|---|---|
| **Yes** | The table the measure describes. **Never create `_Measures`** |
| **No** | `_Measures` |
| **Not decided** | **Stop and ask.** Do not assume |

- On an existing model, follow what is already there. If it conflicts with K1, show the conflict and propose the migration.

### If linked to Fabric IQ: in the tables they describe

- Base measure → the table in `Fact Table`.
- Derived measure → the table of its main base measure (for a ratio, the numerator).
- Measure over a dimension (e.g. registered customers) → that dimension.
- An existing `_Measures` table: propose moving the measures with `measure_operations` → `Move`, then deleting the empty table, with approval.
- Skip phase 0.

### If not linked: the `_Measures` table

Every measure lives in a **separate, measures-only table** called `_Measures`.

- Do not create measures in fact tables or dimensions.
- The underscore puts the table at the top of the fields pane, and people find all measures in one place, organized by the catalog folders.

If `_Measures` does not exist yet, create it before phase 2:

1. `table_operations` → `Create` with an empty calculated table: name `_Measures`, `daxExpression` = `ROW ( "Measures", BLANK () )`, description "Measures-only table. Measures are organized in the measure catalog folders".
2. `column_operations` → `Update` on the `Measures` column: `isHidden: true`. With its only column hidden and at least one measure, Desktop shows the measure-table calculator icon.
3. **Do not relate** `_Measures` to any table. It filters nothing and is not filtered.

- If there is already a measure table with another name, or catalog measures in other tables, show it in the plan and propose moving them with `measure_operations` → `Move` (keeps the `lineageTag` and does not break visuals).
- **Exception:** calculated columns do **not** go to `_Measures`. A column is an attribute of the row: it stays in its fact (or dimension) table.

## Step 3: map each row to the object

| Catalog column | Becomes | Rule |
|---|---|---|
| `ID` | Annotation `CatalogID` | Traceability: the `ID` links the measure in the model to the catalog row |
| `Measure` | Object name | Exactly the same, with accents, `%` and capitals. Other measures reference it by name |
| `Type` | Where to create it | `Calculated column` → `column_operations` in its table. `Base measure` and `Derived measure` → `measure_operations` in the host table. `Presentation` → the host table too, in its own folder, with `Business Definition` saying which visual uses it. `Time intelligence` with `SELECTEDMEASURE()` → calculation group item (Step 6). `Time intelligence` without `SELECTEDMEASURE()` → regular measure in the host table |
| `Fact Table` | Where the data comes from | Use it to check the columns used. It decides where the measure goes only when the project is linked to Fabric IQ (Step 2) |
| `Folder` | `displayFolder` | Exactly as written |
| `Business Definition` | `description` | Catalog text, not rewritten. It shows in the fields pane tooltip |
| `Format` | `formatString` | Copy untouched: `#,0`, `#,0.00`, `0.0%`, `yyyy-mm-dd`. `Inherits from the measure` or empty → no format |
| `DAX (draft)` | `expression` | See Step 4 |
| `Filters and Exceptions` = "Hidden" | `isHidden: true` | For helper columns and measures |

Calculated columns:

- Set the data type from the result: numbers → `int64` or `decimal` with `summarizeBy: none`; bands and labels → `string`.
- **Yes / No / blank attributes:** use `string` (`"Yes"`, `"No"` or `BLANK()`), with no format. In the model, a boolean expression converts a `BLANK()` result into `FALSE`; filtering the text `"Yes"` keeps non-applicable rows (fees, cancelled, pending) blank.

## Step 4: from draft to final DAX

`DAX (draft)` comes on a single line. Before creating:

1. **Undo the CSV escaping:** `""0-17""` becomes `"0-17"`.
2. **Format** it over several lines, one `VAR` per line, 4-space indentation, functions in capitals. Nobody can review single-line DAX.
3. **Do not change the logic.** Same functions, same filters, same variables. If the draft is wrong (syntax error, column with a different name, result that does not match), **stop and show it**: the fix goes first to the catalog, through the `bus-matrix` skill, and only then to the model. The catalog and the model never differ.
4. **Validate** each expression with `dax_query_operations` → `Validate` before creating it:

```dax
DEFINE
    MEASURE _Measures[Average Ticket] =
        DIVIDE ( [Invoiced Revenue], [Orders] )
EVALUATE
ROW ( "Test", [Average Ticket] )
```

- `_Measures` is the host table in this example. Use the real one.
- Measure that depends on another one not created yet: include the dependency in the same `DEFINE`.
- A calculated column cannot be validated this way: create it, and check the error MCP returns.

Common traps an approved catalog already solves, and that you must **not** "fix":

- **Age or elapsed years:** count birthdays / full years, not `DATEDIFF(..., YEAR)` (which counts year boundaries).
- **Events recorded over several rows** (orders, visits): `DISTINCTCOUNT` of the event ID, never `COUNTROWS`, when each row is an item.
- **Revenue:** sum the amount actually charged, never list price × quantity, and do not filter history by a current-status attribute (e.g. `dim_contract[Status]`).
- **Privacy cut-off:** measures about people return blank below the minimum group size in `AGENTS.md` (e.g. 10). Do not remove the cut-off.
- **Secondary dates:** measures of completed events use `USERELATIONSHIP` with the completion date; pending events have no such date and stay on the original event date.

## Step 5: create in phases, in dependency order

- Create one phase at a time, with `options.useTransaction: true` (if one fails, nothing from that phase goes in).
- At the end of each phase, run its check. Only move on if it matches.

| Phase | Objects | Phase check |
|---|---|---|
| 0. Measure table | Only if K2 is `_Measures` and it does not exist yet | Appears at the top of the field list, with the `Measures` column hidden and no relationship |
| 1. Calculated columns | In dependency order (a column used by another comes first) | Distribution of rows by column value: only the expected values, and blanks only where the catalog says so |
| 2. Base measures | Those that aggregate straight from the fact | **The acceptance-criterion measure matches the reference value: if not, stop.** Orders of magnitude make sense, and related measures are coherent (e.g. items ≥ orders) |
| 3. Simple derived measures | Ratios, percentages, forecasts | Averages within the expected magnitude. Percentages between 0% and 100%. Forecasts only have a value after the last data date |
| 4. Pro-rata targets | Target proportional to elapsed business days | Closed month: equal to the full target. Open month: lower than the full target. By day: blank |
| 5. Like-for-like | Growth over units with both periods complete | New units stay out of the comparison and show blank (not infinity), flagged as "New unit" |
| 6. Calculation group | Period comparison items (Step 6) | The open month compares the same number of days (1 to N with 1 to N), not with the whole previous month |

- After each phase, check that no object is in an error state: it can save and still be broken.
- If the project has data tests (e.g. `Tests.Run()`), add one for each new measure (testing rules in `team-practices`).
- Orders of magnitude quoted by the business are **not** acceptance values. Only the acceptance criterion in `AGENTS.md` is.

## Step 6: the Period Comparison calculation group

Catalog items that use `SELECTEDMEASURE()` are calculation group items, not measures. Use `calculation_group_operations`:

1. `CreateGroup` with the group name (e.g. `Period Comparison`), its column (e.g. `Comparison`) and the items in catalog order (`ordinal` starting at 0).
2. **Format:** percentage items get `formatStringExpression` = `"0.0%"`. Value items have no format: they inherit the measure's.
3. Each item's description is its `Business Definition`; record the `ID` in the `CatalogID` annotation.
4. A calculation group turns on `discourageImplicitMeasures` in the model: the report stops summing columns by itself. This is the right behavior when totals are measures and not automatic sums; tell the person.
5. A calculation group does not restrict itself: applied to another measure, it calculates just the same. Record in the group description which measures it applies to according to the catalog, and flag any that are still pending.

## Checking rules (privacy)

- Every DAX query you run through MCP is **aggregated**: by year, month, store, contract, category or band. **Never** group by a person's ID, name or any column that identifies a person, not even with `TOPN` "just to check".
- To check calculated columns, count rows by column value (`SUMMARIZECOLUMNS` with `COUNTROWS`), never list fact rows.
- Show the check numbers in a table: **Measure | Filter | Expected | Obtained | Match?**

Example of the phase 2 check:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    'Calendar'[Year],
    "Invoiced Revenue", [Invoiced Revenue],
    "Orders", [Orders],
    "Items Sold", [Items Sold],
    "Pending Deliveries", [Pending Deliveries]
)
```

## Without the local MCP server

The catalog, the phases and the gate stay the same. Only the way of writing changes.

### No MCP: edit the TMDL files

1. **Power BI Desktop must be closed.** Its next save would overwrite the files.
2. Write each measure in the file of its host table (Step 2), following the TMDL rules in `data-modeling` (`references/changing-a-model.md`):

```tmdl
	/// <business definition from the catalog>
	measure 'Average Ticket' = DIVIDE ( [Invoiced Revenue], [Orders] )
		formatString: #,0.00
		displayFolder: Revenue

		annotation CatalogID = M06
```

3. If the host table is `_Measures` and it does not exist, create `tables/_Measures.tmdl` with the measures inside, and add `ref table _Measures` to `model.tmdl`:

```tmdl
/// Measures-only table. Measures are organized in the measure catalog folders
table _Measures

	column Measures
		isHidden
		summarizeBy: none
		sourceColumn: [Measures]

	partition _Measures = calculated
		mode: import
		source = ROW ( "Measures", BLANK () )
```

4. Say that the DAX was **not validated**. Ask the person to open the project in Desktop, refresh it, and run the query of each phase in the DAX query view.

- If the person prefers to keep Desktop open, give the same block to paste into the TMDL view instead.

### Remote MCP server

An option for teams that chose it in `CONVENTIONS.md`, not the default. It only reaches models published in Fabric.

- Edit the TMDL files as above, and use the server to **read and test** the model in the development workspace after publishing it.
- Change a published model directly only on request, and bring the change back to `src/`: the repository is the source of truth.

## Gate: how to deliver

**Before creating**, present the plan and wait for approval:

1. **Plan:** a table **ID | Name | Type | Table | Folder | Format | Phase | Already exists?** with everything to be created or updated.
2. **Left out:** pending items and those that depend on them, each with the reason.
3. **I need your confirmation:** the questions in the `Notes` of pending items, any draft with an error and any difference between the catalog and the model.

**During:** one phase at a time. At the end of each, show the check table. If something does not match, stop and show it; do not move to the next phase.

**After creating:**

1. Ask the person to **save in Desktop** (Ctrl+S): that is what writes the PBIP's TMDL.
2. Ask the person to check the **Git diff**: measures appear in the file of their host table (`tables/_Measures.tmdl` or the fact's file); calculated columns in their table's file; the calculation group in a new file in `tables/`. Check that no measure appeared outside the catalog or outside its host table.
3. Ask the person to check **one number in a visual**: a card with the acceptance-criterion measure, with its filter, against the reference value in `AGENTS.md`.
4. **Update `Status` in the catalog**, the only column this skill changes there, and regenerate the Excel (`bus-matrix`, "The Excel for the business"):
   - `Created`: the measure is in the saved TMDL files, with no error.
   - `Validated`: its numbers matched an independent source, and the person confirmed it. Never set it on your own. A measure with nothing to compare with stays `Created`.
5. Suggest the commit: `:abacus: measures: add calculated columns, approved measures and Period Comparison group`.
