---
name: data-modeling
description: Builds, reviews and repairs the star schema of a Power BI semantic model by changing its TMDL files, with or without MCP. Covers fact and dimension tables, grain, Power Query and data types, relationships, keys, hierarchies, storage mode, row-level security, naming and removing auto date/time. Use to design a model, add a table or relationship, fix wrong or repeated totals caused by the model, or clean up an existing one. For the date table use calendar-table, and for measures use dax-measures.
---

# Data modeling

Most wrong numbers are model problems that somebody tried to solve in DAX. Get the tables, their grain and their relationships right, and the measures stay short.

The target is a star: facts in the middle, dimensions around them, filters going one way.

> `fact_sales`, `dim_store` and the other names are **examples**. Use the project's.

| Also read | When |
|---|---|
| [modeling-standards](./references/modeling-standards.md) | New model, storage mode, security, naming, or a full review |
| [changing-a-model](./references/changing-a-model.md) | **Always, before changing a model that exists** |
| [security-patterns](./references/security-patterns.md) | Each person sees only part of the data |
| [advanced-features](./references/advanced-features.md) | Incremental refresh, Direct Lake, calculation groups, DAX functions |
| [ai-readiness](./references/ai-readiness.md) | People will ask questions with Copilot or a data agent |

## Before you start

1. **Read the rules:** `AGENTS.md`, and decisions K1 (Fabric IQ) and K3 (table names) in `CONVENTIONS.md`. Still open? Ask before naming a table.
2. **Read the whole model.** All the TMDL files, or its lists through MCP. Never propose something based on a name you suppose exists.
3. **Know who else is writing.** Without MCP, Desktop must be closed: when it saves, your edits are gone. If the team works with it open, `changing-a-model` says how.
4. **Work on a branch.**
5. **Renaming or deleting?** `impact-analysis` first.
6. **New subject?** Agree on the questions to answer, the sources, the grain, the security and the storage mode before the first table. Look at the source with read-only queries, and reuse the dimensions the model already has.

A business question with no answer stops the work on that part. Ask it.

## 1. Say what one row is

For each table, complete the sentence "one row is one ...". If you need an "or", it is two tables.

| Table | Role | One row is |
|---|---|---|
| `fact_sales` | Fact | 1 item of an order |
| `fact_target` | Fact | 1 month × store |
| `dim_store`, `dim_product`, `dim_customer` | Dimension | 1 store, product, customer |
| `Calendar` | Dimension | 1 day (`calendar-table` creates it) |

- **Facts:** events and amounts, many rows. **Dimensions:** what people filter and group by.
- **Two grains never share a table.** A target in the sales table would be repeated in every row. They meet in a measure, at the level that both have.
- **A list that only feeds another query** (holidays, mappings) is not loaded as a table.

## 2. Power Query: load clean columns

Open the `partition` of each table and look for these. Most give no error, only wrong numbers.

| Symptom | Cause | Fix |
|---|---|---|
| Values moved to the next column, only in some rows | A comma inside quotes was read as a separator | `QuoteStyle = QuoteStyle.Csv` in `Csv.Document` |
| 25,90 became 2590, or an error | The file and the computer write decimals differently | Give the culture of **the file** as third argument: `Table.TransformColumnTypes ( ..., ..., "pt-PT" )` |
| Totals differ by a few cents | Money stored as `Double` | `Currency.Type` in M, `decimal` in TMDL |
| Visuals by date are almost empty | The date column also has the time | A second column with only the date: `each DateTime.Date ( [Ordered At] )`. If it can be empty, `if [Ordered At] = null then null else ...` |
| Dates are numbers such as 20260131 | Exported as text or integer | `Date.FromText ( Text.From ( [Registered] ), [Format = "yyyyMMdd"] )` |
| `Active`, `active ` and `ACTIVE` in one slicer | Nobody cleaned the source | `Text.Trim` and one spelling, or a mapping table |
| It only refreshes on one computer | The path of a personal folder in the query | A parameter, such as `DataFolder` |
| Codes lost their first zeros | A code was read as a number | Keep it as text. Use whole numbers only for real numbers |
| Slow refresh from a database | A step stopped the query from being translated to SQL (query folding) | Filter and choose columns **first**. In Desktop, check "View data source query" on the last step |

A new column needs its pair in TMDL, with the same name in `sourceColumn`.

## 3. Remove auto date/time

With this option on, Desktop hides a small date table behind every date column. They make the file bigger and compete with the real calendar.

| Where | Delete |
|---|---|
| `tables/` | The files `LocalDateTable_*` and `DateTableTemplate_*` |
| `model.tmdl` | Their `ref table` lines. Then set `__PBI_TimeIntelligenceEnabled` to `0` |
| `relationships.tmdl` | Each relationship that points to a `LocalDateTable_*` |
| Each date column | Its `variation` block, complete |

Ask the person to also turn it off in Desktop (**Options → Current File → Data Load**), or the tables come back. A visual that used the automatic hierarchy needs a column of the Calendar instead: find them before deleting.

## 4. Connect the tables

```mermaid
flowchart LR
    Calendar -->|Order Date| fact_sales
    Calendar -.->|Delivery Date, inactive| fact_sales
    dim_store --> fact_sales
    dim_product --> fact_sales
    dim_customer --> fact_sales
    Calendar -->|Month| fact_target
    dim_store --> fact_target
```

**The rule:** one dimension row to many fact rows, filtering from the dimension to the fact. In TMDL, `fromColumn` is the fact:

```tmdl
relationship fact_sales_dim_store
	fromColumn: fact_sales.'Store ID'
	toColumn: dim_store.'Store ID'

relationship fact_sales_Calendar_Delivery
	isActive: false
	fromColumn: fact_sales.'Delivery Date'
	toColumn: Calendar.Date
```

**Before creating one, prove it** with queries on all the rows, not on a sample:

- the key is unique and never blank on the dimension side;
- both columns have the same type;
- how many fact rows have no match. They will appear under a blank name.

**What not to do, and why:**

| Temptation | What happens |
|---|---|
| Filter in both directions "so that the slicer shows less" | Ambiguous paths and slower queries. If one measure needs it, use `CROSSFILTER` inside that measure |
| Connect two dimensions, e.g. the salesperson's store to `dim_store` | A second road to the store. Sales may appear where the person is assigned, not where they happened |
| Many-to-many, because the key repeats | The duplicate is the problem. Fix it at the source, or agree on a bridge table |
| Connect a column with date **and** time | Only midnight finds its day |
| Two active relationships to the same Calendar | Not possible. Secondary dates follow `CONVENTIONS.md`: inactive, or a second date table |

## 5. Finish the columns

Whoever builds a report should only see columns that make sense in it.

| Column | Set |
|---|---|
| Keys and technical columns | `isHidden` |
| Amounts and quantities | `summarizeBy: none`: totals come from measures. Amounts also need a format |
| Years, months, codes | `summarizeBy: none` |
| Month names and other text with an order of its own | `sortByColumn`, with a hidden number |
| Names that repeat under different parents ("Centre" in three cities) | A hierarchy, **City → District** |
| Meaning that is not obvious | A description |

Stop here. Measures are the next step, with the model approved.

## Writing TMDL

- Tabs, never spaces. The level of indentation is part of the syntax.
- Quotes around names with spaces or symbols: `'Store ID'`.
- Never invent, copy or change a `lineageTag`. A new object gets one when Desktop opens the project.
- If `model.tmdl` has `ref table` lines, keep them in line with the files.
- Leave `.pbi/` alone, with one exception, below.

**The exception: a type that cannot be converted** (a number that becomes a date). `cache.abf` still has the old values, and Desktop refuses to open the project (`Datatype conversion failed`). With the person's agreement and Desktop closed, rename `.pbi/cache.abf` to `cache.abf.bak`. The model opens empty and needs a refresh. Once the numbers are confirmed, delete the copy: it contains data, and must never reach Git. From a whole number to a decimal, none of this is needed.

## Gate: how to deliver

**Before changing anything,** show and wait for the approval:

1. What is wrong: **Problem | File | Fix | What changes in the numbers**.
2. The proposed diagram and relationships.
3. **"I need your confirmation":** every decision that belongs to the business.
4. If a type change will empty the model, say it now.

**After:**

1. The files changed, and the Git diff for the person to review.
2. The person opens the project in Desktop. A syntax error appears with its line.
3. **One number against the acceptance criterion** in `AGENTS.md`. If it is wrong, go back to section 2 and then to section 4: that is where it usually is.
4. The tests of `team-practices`, compared with the values from before.
5. Suggest the commit, for example: `:bricks: model: add star schema and fix data types`.
