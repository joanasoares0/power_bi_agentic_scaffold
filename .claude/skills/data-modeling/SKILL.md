---
name: data-modeling
description: Designs, reviews and fixes a Power BI semantic model (star schema) by editing the TMDL files of a PBIP project, with or without MCP. Use when the request involves fact and dimension tables, grain, data types, Power Query for the tables, relationships, ID columns, storage mode, row-level security, naming, auto date/time or "clean up the model". To create the calendar table, use the calendar-table skill.
---

# Data modeling

Leave the semantic model as a clean **star schema**, following modeling best practices and the rules in `AGENTS.md`.

- Read `AGENTS.md` before starting: the business definitions decide the model (e.g. a target that only exists by month × store).

> Table and column names in this skill (`fact_sales`, `dim_store`...) are **examples**. Always replace them with the real names from the project.

## References

| File | When to read |
|---|---|
| [modeling-standards](./references/modeling-standards.md) | New model or subject area, storage mode, security, naming, sources, or a full review |
| [changing-a-model](./references/changing-a-model.md) | **Before changing an existing model**: way of working, impact, TMDL and PBIP rules |

## Before editing

1. **Without MCP, Power BI Desktop must be closed.** If Desktop is open, it overwrites your edits on save. Ask the person to close it and confirm. If `CONVENTIONS.md` allows working with it open, follow [changing-a-model](./references/changing-a-model.md).
2. **Work on a branch** (e.g. `model`), never directly on `main`.
3. **Never assume names.** Know the real model before proposing anything:
   - With MCP: `ListConnections` → `ListLocalInstances` → `Connect`, then list tables, relationships and measures.
   - With files, read **all** the files in `*.SemanticModel/definition/`: `model.tmdl`, `relationships.tmdl` and `tables/*.tmdl`.
4. **Check decisions K1 (Fabric IQ) and K3 (table names)** in `CONVENTIONS.md`. If they are still open, ask before creating or naming tables. The examples here use prefixes (`fact_`, `dim_`).
5. If any business information is missing, **ask**. Do not invent rules.
6. **New model or new subject area:** agree on the design before building. Collect the purpose, the grain, the priority metrics, the sources, the security and the storage mode.
   - Inspect the source with read-only queries: types, unique keys, blanks, date range, rows with no match. A sample does not prove that a key is unique.
   - Reuse existing dimensions.

## Step 1: classify the tables and declare the grain

Example:

| Table | Type | Grain (1 row =) |
|---|---|---|
| `fact_sales` | Fact | 1 line item within an order |
| `fact_target` | Fact | 1 month × store (`Month` is always day 1) |
| `dim_customer` | Dimension | 1 customer |
| `dim_store` | Dimension | 1 store |
| `dim_salesperson` | Dimension | 1 salesperson |
| `dim_contract` | Dimension | 1 contract / commercial condition |
| `dim_product` | Dimension | 1 product or fee |
| `Calendar` | Dimension | 1 day (created by the `calendar-table` skill) |
| `holidays` | Support | Not loaded: it only feeds the calendar |

- Facts with different grains are never mixed in a single table.
- The comparison between facts (e.g. `fact_sales` and `fact_target`) happens in a measure, at the coarser grain (the target's).

## Step 2: Power Query and data types

Check the `partition ... = m` of each table.

| Check | Rule |
|---|---|
| **CSV reading** | `QuoteStyle.Csv`. With `QuoteStyle.None`, a value such as `"25,9"` is cut at the comma and the following columns shift |
| **Decimal separator** | Convert the type with the culture of the source file, e.g. for a decimal comma: `Table.TransformColumnTypes(Table, {{"Amount", Currency.Type}}, "pt-PT")` |
| **Monetary value** | Fixed Decimal: `Currency.Type` in M, `dataType: decimal` in TMDL. Never Int64 or Double |
| **Date/Time in the fact** | Create a date-only column to relate to the calendar: e.g. `Order Date` and `Delivery Date` (`type date`). Dates of events that have not happened yet may be blank |
| **Date in YYYYMMDD format** | When it arrives as a number, convert it: `Date.FromText(Text.From([Registration Date]), [Format = "yyyyMMdd"])` |
| **Keys** | Int64 when the ID is a number. Text IDs (`AB1000001`) stay text: do not invent a new key |
| **Dirty status and categories** | Clean spaces and variants at the source or in Power Query (`Text.Trim`, a mapping table): `Active`, `active ` and `ACTIVE` are one value |
| **File path** | A hard-coded path breaks on someone else's machine. Recommend a parameter such as `DataFolder` |

Example of date-only columns in the fact (M):

```powerquery
#"Order Date" = Table.AddColumn(#"Types", "Order Date", each DateTime.Date([#"Order Date/Time"]), type date),
#"Delivery Date" = Table.AddColumn(#"Order Date", "Delivery Date", each if [#"Delivery Date/Time"] = null then null else DateTime.Date([#"Delivery Date/Time"]), type nullable date)
```

- Every new column in M needs a TMDL column with the **same name** in `sourceColumn`.

## Step 3: turn off auto date/time

Desktop creates a hidden `LocalDateTable_*` for each date column. They weigh on the model and compete with the calendar. To remove them through the files:

1. Delete the files `tables/LocalDateTable_*.tmdl` and `tables/DateTableTemplate_*.tmdl`.
2. In `model.tmdl`, delete the lines `ref table LocalDateTable_...` and `ref table DateTableTemplate_...`, and change `annotation __PBI_TimeIntelligenceEnabled = 1` to `0`.
3. In `relationships.tmdl`, delete every relationship with `LocalDateTable_` (they have `joinOnDateBehavior: datePartOnly`).
4. In each date column, delete the whole `variation Variation` block (the lines `isDefault`, `relationship:` and `defaultHierarchy:`).

- Tell the person to turn it off in Desktop too: **File → Options → Current File → Data Load → Auto date/time**.

## Step 4: relationships

Example of the expected model:

```mermaid
flowchart LR
    CAL[Calendar] -->|Order Date, active| F[fact_sales]
    CAL -.->|Delivery Date, inactive| F
    CUS[dim_customer] --> F
    STO[dim_store] --> F
    SAL[dim_salesperson] --> F
    CON[dim_contract] --> F
    PRO[dim_product] --> F
    CAL -->|Month| TGT[fact_target]
    STO --> TGT
```

| From (many side) | To (one side) | Note |
|---|---|---|
| `fact_sales[Customer ID]` | `dim_customer[Customer ID]` | |
| `fact_sales[Store ID]` | `dim_store[Store ID]` | The store is **where the sale happened** |
| `fact_sales[Salesperson ID]` | `dim_salesperson[Salesperson ID]` | |
| `fact_sales[Contract ID]` | `dim_contract[Contract ID]` | |
| `fact_sales[Product ID]` | `dim_product[Product ID]` | |
| `fact_sales[Order Date]` | `Calendar[Date]` | Active |
| `fact_sales[Delivery Date]` | `Calendar[Date]` | **Inactive**: only with `USERELATIONSHIP` |
| `fact_target[Store ID]` | `dim_store[Store ID]` | |
| `fact_target[Month]` | `Calendar[Date]` | The target answers by month and year, never by day |

Rules:

- Always **many-to-one**, with a **single-direction** filter (dimension → fact). No bidirectional filtering as a default solution.
- **Never** create a second path to the same dimension. Example: relating `dim_salesperson[Store ID]` (home store) to `dim_store` would show revenue by where the salesperson is assigned, not by where the sale happened, and inflate the stores where floating staff are assigned.
- **Never** relate a Date/Time column to the calendar: only midnight would match and the visual comes out blank.
- No relationships between dimensions (snowflake) and no many-to-many.
- Before creating a relationship, **prove** that the key on the "one" side is unique and not blank, and that both columns have the same type.
- For secondary dates, follow `CONVENTIONS.md`: an inactive relationship (shown here) or a second date dimension.

TMDL syntax in `relationships.tmdl` (the name only needs to be unique):

```tmdl
relationship fact_sales_dim_store
	fromColumn: fact_sales.'Store ID'
	toColumn: dim_store.'Store ID'

relationship fact_sales_Calendar_Delivery
	isActive: false
	fromColumn: fact_sales.'Delivery Date'
	toColumn: Calendar.Date
```

- `fromColumn` is always the many side (the fact).
- Names with spaces or special characters go in single quotes.

## Step 5: column properties

| Column | Rule |
|---|---|
| IDs, year, month, day number | `summarizeBy: none`. An ID is never summed |
| IDs in the fact | `isHidden`: people filter through the dimension |
| Original Date/Time columns | Can be hidden once the date-only columns exist |
| Monetary columns (`Amount`) | `dataType: decimal`, a currency `formatString` (e.g. `#,0.00`), `summarizeBy: none` (revenue is a measure, not an automatic sum) |
| Quantity columns | `summarizeBy: none`, for the same reason |
| Geography or other nested attributes | Create a hierarchy (e.g. **City → District**) when the same name exists under different parents ("Downtown" in several cities) |
| Text columns with a natural order | `sortByColumn` pointing to the matching numeric column |

- Do not create measures in this skill. Measures are the next step, after the model is approved.

## TMDL editing rules

- Indent with **tabs**, never spaces. One extra level for each property inside the object.
- A new object does not need a `lineageTag`: Desktop creates it on open. Never change or copy existing ones.
- If `model.tmdl` lists `ref table`, add the new table and remove the deleted one.
- Do not touch `.pbi/cache.abf`, `localSettings.json` or report files. **Exception:** see "Incompatible type change" below.
- **Incompatible type change** (text or number → date, e.g. a registration date from Int64 to date):
  - `cache.abf` still holds the old data and Desktop will not open the PBIP (`Datatype conversion failed ... Value: '20200116'`).
  - With Desktop **closed** and the person's confirmation, rename `.pbi/cache.abf` to `cache.abf.bak`.
  - The model opens empty: ask the person to click **Refresh**.
  - After checking the number, the `.bak` can be deleted. Make sure it is covered by `.gitignore`.
  - Compatible changes (Int64 → decimal) do not need this.
- When renaming or removing a column, search for the name in every `.tmdl` and in the report (`*.Report/definition`) first. A visual pointing to a column that does not exist is broken.

## Gate: how to deliver

**Before editing**, present the plan and wait for approval:

1. **Diagnosis:** a table **Problem | Where (file) | Fix** with everything that is off-standard.
2. **Proposed model:** the mermaid diagram and the list of relationships.
3. **I need your confirmation:** every business question or decision that changes the result.

**After editing:**

1. List the changed files and ask the person to check the **Git diff** before committing. Test according to the testing rules in `team-practices`, comparing with the baseline.
2. If any column changes to an incompatible type, warn **beforehand** that `cache.abf` must be renamed (see the editing rules). Ask the person to open the PBIP in Desktop: if there is a syntax error, Desktop shows the line.
3. Ask the person to check **one number** in a simple visual against the acceptance criterion in `AGENTS.md` (e.g. the sum of `Amount` for a closed year). If it does not match, the types or the CSV reading are wrong.
4. Suggest the commit message, for example: `:bricks: model: add star schema and fix data types`.
