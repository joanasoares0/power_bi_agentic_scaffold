# Advanced model features

Read only the section you need. These features fail in ways that give no clear error. Limits change often: confirm in the linked page before promising anything.

## Incremental refresh

[Documentation](https://learn.microsoft.com/power-bi/connect-data/incremental-refresh-overview)

Before the policy:

- [ ] Two parameters of type **Date/Time**, named exactly `RangeStart` and `RangeEnd`.
- [ ] The filter of the table includes one end only: `>= RangeStart and < RangeEnd`. With `<=`, the rows on the boundary are loaded twice.
- [ ] **The filter reaches the source** (query folding). Confirm with "View Native Query" or in the source's query history. If not, each partition reads the whole table and the first refresh may never finish.
- [ ] If the source date is a number (`20260131`), turn `RangeStart` and `RangeEnd` into numbers and leave the column as it is. Converting the column can stop the filter from reaching the source.

```powerquery
#"Period" = Table.SelectRows ( Source, each [#"Order Date/Time"] >= RangeStart and [#"Order Date/Time"] < RangeEnd )
```

The `#"..."` is needed because the name of the column has a `/`.

Good to know:

- The partitions are only created at the first refresh **in the Service**. In Desktop, the table only has the period of the parameters: do not compare its totals with the reference.
- Periods are calculated in UTC, unless the scheduled refresh has another time zone.
- "Detect data changes" needs a column **different** from the one that filters the period, e.g. the last change date.
- Publishing the model again from Desktop can remove the partitions and force a complete reload. Publish only the definitions.

## Direct Lake

[Documentation](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview)

There are **two kinds**, and they behave differently. Find out which one before changing anything: the shared expression has a SQL endpoint address, or a OneLake path.

| | On SQL endpoint | On OneLake |
|---|---|---|
| When it cannot read the table directly | Falls back to DirectQuery: slower, with no warning | No fallback: it fails |
| Security defined in the SQL endpoint | Causes the fallback | Not applied. Define it in the model, in OneLake security, or in both |
| Mixed with Import tables | No | Yes |

- **Security in OneLake and in the model at the same time** (on OneLake): a person sees only what both allow. Decide where each rule lives, or nobody will understand why a row is missing ([documentation](https://learn.microsoft.com/fabric/fundamentals/direct-lake-security-integration)).

- **On SQL endpoint, during development,** set `directLakeBehavior: directLakeOnly` in `model.tmdl`. The fallback then gives an error instead of hiding as slowness.
- A table just added has no data until the next refresh (framing).
- Duplicate keys on the "one" side only fail when someone opens the visual. Check them with a query: `COUNTROWS` equal to `DISTINCTCOUNT`.

## Calculation groups

[Documentation](https://learn.microsoft.com/power-bi/transform-model/calculation-groups). The items come from the catalog and are created with `dax-measures`.

- **Adding the first group affects every measure**, even those that do not use it: in reports, they all become of type *variant*. After adding it, check:
  - measures that return **text** (dynamic titles, colors, HTML). An item that does arithmetic on them gives an error. Protect the item:

    ```dax
    IF ( ISNUMERIC ( SELECTEDMEASURE () ), SELECTEDMEASURE () - _previous, SELECTEDMEASURE () )
    ```

  - dynamic format strings that reuse another measure. Wrap it: `FORMAT ( [Format Measure], "" )`.
- **Two groups at the same time:** the one with the higher `precedence` is applied on the outside, and the result depends on the order. Set it on purpose, and test the combination.
- **Several items selected:** by default, the measure comes out with no transformation and no warning. Use a single-select slicer, or define the expression for multiple selections.
- An item can refer to another by its name, as text. Renaming the item breaks it.

## DAX functions (UDF)

[Documentation](https://learn.microsoft.com/dax/best-practices/dax-user-defined-functions)

- They need **compatibility level 1702** or higher. The upgrade cannot be undone: ask first.
- Worth it when the same logic repeats in several measures. The business rule still comes from the catalog.
- Inside a function, always write `'Table'[Column]`. A rename does not fix a column written without its table.
- Functions cannot be hidden or put in folders: use a name with a prefix, e.g. `Finance.AddTax`.
- Before replacing measures with a function, prove that the results are identical.
- A function installed from a library (e.g. [DaxLib](https://daxlib.org/)) is not edited. Create your own that calls it.
