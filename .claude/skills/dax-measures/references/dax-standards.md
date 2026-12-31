# DAX standards

For writing drafts in the catalog and for reviewing DAX. On an existing model, its style wins. An approved draft is not rewritten without going back to the catalog.

## Style

- Columns always as `'Table'[Column]`, measures always as `[Measure]`, with no table. That way, moving a measure breaks nothing.
- Variables with clear names, prefixed with `_`, for intermediate steps.
- Build on base measures: one definition per business rule.
- One argument per line when it does not fit on a single line.
- Comments only for business rules the code does not show.
- Format through the format string, not `FORMAT`, which turns the number into text. Exception: measures that return HTML (`html-deneb-visuals`).

```dax
High Discount Revenue (%) =
VAR _revenue = [Revenue]
VAR _highDiscount =
    CALCULATE (
        [Revenue],
        KEEPFILTERS ( 'Sales'[Discount Rate] >= 0.2 ) // 20% or more needs approval
    )
RETURN
    DIVIDE ( _highDiscount, _revenue )
```

## Prefer

| Instead of | Use |
|---|---|
| `x / y` between measures | `DIVIDE ( x, y )` |
| `1 - DIVIDE ( x, y )` | `DIVIDE ( y - x, y )`, which stays blank when there is no base |
| `FILTER` over a whole table | A filter on the column, with `KEEPFILTERS` to respect the user's selection |
| `ALL` to clear filters inside `CALCULATE` | `REMOVEFILTERS`. Where a table is needed (`RANKX`, `FILTER`, `COUNTROWS`), keep `ALL`: `REMOVEFILTERS` does not return one |
| `IF ( HASONEVALUE (...), VALUES (...) )` | `SELECTEDVALUE` |
| `INTERSECT` for a virtual relationship | `TREATAS` |
| `IFERROR`, `ISERROR` | `DIVIDE` or an explicit check |
| `+ 0` or `COALESCE ( ..., 0 )` | Leave it blank, unless the business asks for zero |

- Never leave `EVALUATEANDLOG` in a model.
- **Do not remove filters without a reason.** `ALL`, `ALLSELECTED` or `REMOVEFILTERS` around a measure is a frequent cause of "the slicer does not work". When it is intentional (e.g. global ranking), say so in the description.

## What gives wrong numbers

- **Aggregation that does not fit:** amounts are summed; ratios divide totals; events over several rows are distinct counts; balances are not summed over time; currencies and units are never mixed.
- **Averaging a ratio** row by row: the total comes out wrong. Divide the sums.
- **Totals are evaluated, not summed.** If the business wants the sum of the rows, iterate explicitly: `SUMX ( VALUES ( 'Product'[Category] ), [Measure] )`.
- **Variables do not recalculate.** In `VAR _s = [Sales] RETURN CALCULATE ( _s, ... )`, the new filter has no effect.
- **A measure inside an iterator** turns the row into a filter. Duplicate rows can be counted more than once.
- **A calculated column** has no filter on its own row: `SUM` returns the grand total.
- **BLANK is not zero.** `=` treats them as equal; use `ISBLANK` or `==` when the difference matters.
- **Filter the dimension**, not the copy of the attribute in the fact.
- **`ISINSCOPE`** detects the level in a visual. `HASONEVALUE` can be true at the total.
- **Sort-by columns** keep their filter. When clearing the name of the month, clear its number too.
- **`ALLSELECTED`** depends on the visual. Test it there.
- **Time intelligence** needs a complete date table. Check the open month, and the first and last period.
- **RLS and `USERELATIONSHIP`** on the same table do not work well together. Avoid it.
- **`SUMMARIZECOLUMNS` inside a measure:** since 2024, filters from other tables no longer change its grouping columns the same way ([documentation](https://learn.microsoft.com/dax/summarizecolumns-function-dax)). Swapping it with `SUMMARIZE` can change the rows: compare the results.
- **A model with a calculation group** treats every measure as *variant*. Text measures can fail when an item does arithmetic on them.

## Queries for checking

- `SUMMARIZECOLUMNS` for groups: columns, then filters, then measures. It hides rows where everything is blank.
- `ROW` for a single row of values.
- `ORDER BY` whenever there is more than one row; `TOPN` to keep it short.
- Filter with `TREATAS` or a table variable.
- Always aggregated. Never rows about people.

For speed, use `dax-performance`. For checks and comparisons, see the testing rules in `team-practices`.
