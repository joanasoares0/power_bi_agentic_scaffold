---
name: dax-performance
description: Finds out why a Power BI measure, visual or page is slow and proposes a proven fix, by measuring first, reading server timings (formula engine, storage engine, callbacks, number of queries) and checking that the results stay identical. Use when the request mentions a slow report, slow visual or slow measure, performance, optimization, Performance Analyzer, DAX Studio, server timings or "the page takes too long". Does not change a business rule, and does not create new measures.
---

# DAX and report performance

A faster measure with a different number is a regression. This skill **measures, explains, proposes and proves**, in that order.

- Read `AGENTS.md` and `CONVENTIONS.md` before starting.
- **No change without a baseline.** No "optimization" of something nobody measured.
- The rewritten DAX goes through the catalog, like any other (`bus-matrix` → `dax-measures`). The business rule does not change.
- Queries are aggregated: no rows about people, not even to test speed.

> Names such as `fact_sales` or `Invoiced Revenue` are **examples**.

## Step 1: find where the time goes

Ask which page, which filters, and how slow. Then use **Performance Analyzer** in Desktop (View → Performance analyzer → Start recording → Refresh visuals). Without access to Desktop, ask the person to run it and send the exported file.

| The time is in | It means | Go to |
|---|---|---|
| **DAX query** | The measure or the model is slow | Step 2 |
| **Direct query** | The source is slow to answer | The source: indexes, aggregations, fewer queries |
| **Visual display** | The visual is slow to draw: too many points, a heavy custom visual | Fewer rows or a simpler visual |
| **Other** | The visual waited for others | [Too many expensive queries](#the-page-not-the-measure) |

- Times include waiting. Before calling one visual slow, refresh **only that one**.
- Copy the visual's query ("Copy query"). It is the one to optimize: the measure alone, without the visual's groups and filters, can behave differently.

## Step 2: capture the baseline

1. **Time:** in DAX Studio, turn on **Server Timings**, clear the cache before each run, and run the query several times. Ignore the first and use the **median**.
   - Clearing the cache affects everyone who uses the model. Do it on a local or development model, never in production.
2. **Results:** save the complete result of the query, sorted, with every row. Check that the tool did not limit the rows.
3. Record both in a table. Without DAX Studio, use the Performance Analyzer times and say they are less precise.

## Step 3: read the timings

Two engines do the work. The **storage engine** (SE) reads and adds up data, fast and in parallel. The **formula engine** (FE) does everything else, on a single thread.

Look in this order: callbacks → formula engine time → number of storage engine queries → volume read.

| What you see | Likely cause | What to try |
|---|---|---|
| `CallbackDataID` in a storage engine query | Logic inside an iterator that the storage engine cannot do (`IF`, `SWITCH`, `DIVIDE`, a measure), called row by row | Take the logic out of the iterator, or turn the condition into a filter |
| High formula engine share, many short queries | The same expression calculated several times, or an iterator over too many rows | Store it in a `VAR`. Iterate the smallest table that gives the right answer, not the fact |
| Several almost equal queries over the same fact | Measures that differ only by a filter and could not be combined | Apply the common filter once, outside. Avoid branches that calculate everything and choose at the end |
| Rows read far above the rows in the result | The filter is applied after reading everything | A filter on the column in `CALCULATE`, not `FILTER` over the table |
| Distinct count dominates | `DISTINCTCOUNT` is expensive | `COUNTROWS`, **only** where the key is proven to be unique |
| Few queries, simple, and still slow | The problem is the data, not the DAX | [The model](#the-model-not-the-dax) |

## Step 4: propose

Show one table and wait for approval:

| # | Cause, with evidence | Change | Expected gain | Risk | Who applies it |
|---|---|---|---|---|---|

- One change at a time, from the biggest gain to the smallest.
- **Needs its own approval:** changing the visual, the model structure, the storage mode or a relationship.
- Be careful with these, which can change results:
  - `SUMMARIZECOLUMNS` inside a measure: its behavior with outside filters changed in 2024 ([documentation](https://learn.microsoft.com/dax/summarizecolumns-function-dax)). Swapping it for `SUMMARIZE`, or the opposite, can change the rows.
  - Removing `KEEPFILTERS`, or replacing `FILTER ( table )` with a column filter: the selection of the user may be overwritten.
  - Replacing `DISTINCTCOUNT` when the key is not unique after all.

### The model, not the DAX

- High-cardinality columns that nobody uses, Date/Time columns that could be split into date and time, auto date/time still on. In DAX Studio, **View Metrics** shows the size of each column.
- Fix through `data-modeling`. Deleting a column first goes through `impact-analysis`.

### The page, not the measure

What counts is the **cost of the queries**, not the number of visuals: twelve simple cards can be lighter than two large matrices.

- Every visual with data runs at least one query when the page opens, **including hidden ones**. Text, shapes and images run none.
- Matrices with totals and subtotals, Top N filters and filters on measures run extra queries. Turn off totals nobody reads.
- A measure that builds HTML or SVG runs once per cell: keep the calculations in base measures.
- With DirectQuery or a slow model, consider an Apply button on slicers and turning off the interactions nobody needs. On a fast Import model, do not: it removes interactivity for no gain.

## Step 5: prove it

Repeat Step 2, with the same query, filters and number of runs.

| | Before | After |
|---|---|---|
| Median time (ms) | | |
| Storage engine queries | | |
| Results identical, all rows and columns | – | Yes / No |

- **Results different, even in one cell: undo and say so.** If the old number was wrong, that is a correction, and it goes through the catalog.
- Test also with no filter, with one item selected, and at the total.
- Check the acceptance criterion in `AGENTS.md`.
- Gain within the normal variation between runs: keep the simpler version.
- Never leave `EVALUATEANDLOG` in the model.

## What to deliver

1. **Where the time was**, in one sentence anyone understands.
2. The proposal (Step 4) and, once applied, the before and after (Step 5).
3. **What was not measured**, e.g. the Service, several users at the same time, a cold cache.
