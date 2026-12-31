---
name: dax-measures
description: Builds the approved rows of the measure catalog (context/silver/measure-catalog.csv) in a Power BI model, as measures, calculated columns or calculation group items, through the Power BI MCP server or by editing TMDL. Checks the DAX before creating it, builds in dependency order, compares the results with the reference values and updates the status in the catalog. Use to create, change or verify a DAX measure or calculated column, including averages, percentages, target, growth, previous month or year, and calculation groups. A measure that is not in the catalog goes through bus-matrix first.
---

# DAX measures

`bus-matrix` decides what a number means. This skill makes the model calculate exactly that, and proves it.

**The catalog and the model always say the same.** So there are no extra measures "that could be useful", no quiet corrections, no better formulas. If a draft is wrong, stop, show why, and correct the catalog first.

> `fact_sales`, `Invoiced Revenue` and the other names are **examples**. Use the project's.

| Also read | When |
|---|---|
| [dax-standards](./references/dax-standards.md) | **Before writing or reviewing any DAX** |
| [dax-patterns](./references/dax-patterns.md) | Variance, pace, status color, ranking, LTV, churn, RFM |

**No catalog in the project?** Propose creating one. If the person prefers not to, the approved spec does its job, and everything else here still applies.

## 1. Which way to write

Look at the row "MCP server" in `CONVENTIONS.md`.

| | Local MCP (default) | No MCP | Remote MCP |
|---|---|---|---|
| **Writes to** | The model open in Desktop | The TMDL files | Edit the files as in "No MCP" |
| **Desktop** | Open, refreshed | **Closed** | – |
| **In the files when** | The person saves | At once | At once |
| **The DAX is tested** | Before creating it | Later, by the person, in Desktop | In the development workspace, after publishing |

The rest of this skill describes the local MCP. What changes without it is in [Without MCP](#without-mcp).

## 2. Check that the model is ready

1. **Branch,** never `main`.
2. **The right model.** `ListLocalInstances`, then `Connect`. With two Desktops open, ask which one.
3. **`AGENTS.md` and the whole CSV.** Doubled quotes are single ones (`""Fees""` is `"Fees"`). The Excel is only a copy. If the two disagree about a rule, stop and ask.
4. **What the measures need exists:**
   - [ ] each table and column in `Columns Used`, letter by letter;
   - [ ] the inactive relationships, and they are still inactive;
   - [ ] a Calendar that reaches the last date needed, including dates calculated in the future.
5. **What is already there:** measures to update instead of creating again, and measures that calculate the same under another name.

Something missing is fixed by `data-modeling` or `calendar-table`. Do not work around it in DAX.

## 3. Choose the rows

| `Status` | Do |
|---|---|
| `Approved` | Build it, or update it if it exists with an older definition |
| `Pending` | Leave it out, and say which question is open |
| `Created` | Nothing. Offer to validate it |
| `Validated` | Nothing. A change starts in `bus-matrix` |

An approved measure that uses a pending one waits with it.

## 4. Choose the table

Decisions K1 and K2 in `CONVENTIONS.md`. **If they are open, stop and ask.** The result is the **home table** of the measures.

| Linked to Fabric IQ? | Home table |
|---|---|
| **No** | One table only for measures, `_Measures` |
| **Yes** | The table that each measure describes. **No `_Measures`** |

An existing model keeps what it has. If that contradicts the decision, show it and propose moving the measures (`measure_operations` → `Move`, which does not break the visuals).

**With `_Measures`,** if it does not exist yet:

1. Create a calculated table with the expression `ROW ( "Measures", BLANK () )` and a description.
2. Hide its only column. With a measure in it, the table gets its own icon and goes to the top of the list.
3. No relationships.

**In the tables they describe:** a base measure goes to its `Fact Table`. A ratio goes with its numerator. A count of customers goes to the customer table.

**In both cases,** a calculated column stays in the table whose rows it describes.

## 5. From the catalog to the object

| In the catalog | In the model |
|---|---|
| `Measure` | The name, with no change: other measures call it by that name |
| `Folder` | `displayFolder` |
| `Format` | `formatString`. Text measures have none |
| `Business Definition` | `description`. People see it when they point to the measure |
| `ID` | An annotation called `CatalogID` |
| `Hidden` in `Filters and Exceptions` | `isHidden` |
| `DAX (draft)` | The expression, after section 6 |

| `Type` | Create it as |
|---|---|
| `Base measure`, `Derived measure` | Measure |
| `Presentation` | Measure, in its own folder. The description says which visual uses it |
| `Time intelligence` | Item of the calculation group if it uses `SELECTEDMEASURE ()`. Otherwise, measure |
| `Calculated column` | Column. Numbers: `summarizeBy: none`. Yes / No / not applicable: **text**, because a true/false column turns blank into "false" |

## 6. Prepare and test the DAX

1. **Break the draft into lines:** one variable per line, functions in capitals. A formula in a single line does not get reviewed.
2. **Keep its logic.**
3. **Test it without creating it:** `dax_query_operations` → `Validate`, with the measures it needs in the same `DEFINE`:

```dax
DEFINE
    MEASURE _Measures[Orders] = DISTINCTCOUNT ( fact_sales[Order ID] )
    MEASURE _Measures[Average Ticket] = DIVIDE ( [Invoiced Revenue], [Orders] )
EVALUATE
    SUMMARIZECOLUMNS ( 'Calendar'[Year], "Average Ticket", [Average Ticket] )
```

A calculated column can only be tested by creating it.

**It looks like a mistake, and it is not.** Before you "correct" one of these, read the definition again:

| In the draft | Reason |
|---|---|
| `DISTINCTCOUNT` of the order, instead of counting rows | One order has several rows |
| The amount charged, instead of price × quantity | Discounts. The price list is not revenue |
| No filter for active contracts | Contracts that ended also sold |
| Age without `DATEDIFF ( ..., YEAR )` | It counts changes of year, not birthdays |
| Blank for small groups | Privacy limit of `AGENTS.md` |
| `USERELATIONSHIP` in some measures only | They follow another date. What has not happened yet has no such date |

## 7. Build in rounds

One round at a time, each in one transaction (`useTransaction: true`): it goes in complete or not at all. **Check it before starting the next.** A mistake in a base measure appears again in everything built on it.

| Round | What | Move on if |
|---|---|---|
| 1 | Calculated columns, in order of dependency | Rows per value: only expected values, and blanks only where they make sense |
| 2 | Measures that read the tables | **The one in the acceptance criterion gives the exact value. If not, stop everything** |
| 3 | Ratios and combinations | Parts of a whole are between 0% and 100%. The total makes sense, not only the rows |
| 4 | Targets | A closed month shows the full target, an open one shows its share, and a day shows nothing |
| 5 | Growth between comparable units | A new store is not in it, and shows blank instead of infinity |
| 6 | Calculation group | An open month is compared with the same days, not with a complete month |

After each round:

- look for objects in error. A measure can be saved and be broken;
- add a row to `Tests.Run`, if the project has it, for each new measure;
- show the result: **Measure | Filter | Expected, and from where | Obtained | Match?**

"About 60 thousand" in a meeting is an order of magnitude. It helps to notice an absurd value, and it does not validate one.

**Privacy.** Every query returns totals: by month, store, category. Never by person, not even the "top 10 just to check". To check a calculated column, count rows by value.

## 8. Calculation group

For the items that use `SELECTEDMEASURE ()`. Read "Calculation groups" in `data-modeling` (`references/advanced-features.md`) first: **the first group changes the behavior of the whole model.**

1. Create the group (e.g. `Period Comparison`), its column and its items, in the order of the catalog, with description and `CatalogID`.
2. Percentage items have their own format (`formatStringExpression`: `"0.0%"`). The others keep the format of the measure.
3. Tell the person: columns stop being added up automatically in visuals (`discourageImplicitMeasures`).
4. The group applies to **any** measure, not only to those in the catalog. Say in its description which ones it was made for.
5. Test measures that return text, measures with dynamic format, and two items selected together.

## Without MCP

Write the measure in the file of its home table, with the rules of `data-modeling`:

```tmdl
	/// How much each order brings in, on average
	measure 'Average Ticket' = DIVIDE ( [Invoiced Revenue], [Orders] )
		formatString: #,0.00
		displayFolder: Revenue

		annotation CatalogID = M06
```

A new `_Measures` is a file `tables/_Measures.tmdl`, plus `ref table _Measures` in `model.tmdl`:

```tmdl
/// Holds the measures of the model
table _Measures

	column Measures
		isHidden
		summarizeBy: none
		sourceColumn: [Measures]

	partition _Measures = calculated
		mode: import
		source = ROW ( "Measures", BLANK () )
```

- **Say clearly that the DAX was not tested.** Give the person the query of each round, to run in the DAX query view after opening and refreshing the project.
- If Desktop has to stay open, give the same text to paste in the TMDL view.
- **With the remote server:** publish to the development workspace and test there. Change a published model directly only if asked, and bring the change back to `src/`.

## Gate: how to deliver

**Before building,** show and wait for the approval:

1. **ID | Name | Type | Table | Folder | Format | Round | New or update**
2. What stays out, and the question that blocks it.
3. **"I need your confirmation":** drafts with errors, and differences between the catalog and the model.

**After:**

1. The person saves in Desktop. Until then, nothing is in the files.
2. In the Git diff: only the expected files, and no measure outside its home table.
3. The person compares one card with the reference value of `AGENTS.md`.
4. Update `Status`, the only column this skill changes, and generate the Excel again (`bus-matrix`, "The Excel for the business"):
   - `Created`: it is in the saved files and has no error.
   - `Validated`: it matched a number from outside the model **and a person confirmed it**. With nothing to compare it with, it stays `Created`.
5. Suggest the commit: `:abacus: measures: add calculated columns, approved measures and Period Comparison group`.
