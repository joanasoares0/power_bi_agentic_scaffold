# DAX patterns

Starting points for questions that come up in almost every project. A pattern gives you the formula, **not the definition**: each measure still needs its approved row in the catalog (`bus-matrix`).

> `fact_sales`, `dim_store`, `Invoiced Revenue` and the other names are examples. The calendar columns are those of the `calendar-table` skill.

| Question | Pattern |
|---|---|
| Until when do we have data? | [Last day with data](#last-day-with-data) |
| Are we above or below the target? | [Distance to the target](#distance-to-the-target) |
| Will we get there at this rhythm? | [Pace in an open month](#pace-in-an-open-month) |
| Is that good or bad? | [Status word and color](#status-word-and-color) |
| The target table has no relationship | [Target without a relationship](#target-without-a-relationship) |
| Who comes first? | [Position in a ranking](#position-in-a-ranking) |
| How much is a customer worth? | [Value per customer](#value-per-customer) |
| How many customers did we lose? | [Lost customers](#lost-customers) |
| Who bought recently, often, a lot? | [Recency and frequency](#recency-and-frequency) |

## Last day with data

```dax
Last Data Date = MAXX ( ALL ( fact_sales ), fact_sales[Order Date] )
```

- Use it wherever someone would write `TODAY ()`. If a refresh fails, the numbers stay coherent with the data, and a test gives the same result tomorrow.
- `TODAY ()` is right when the question is about the real calendar: is this invoice overdue?
- With row-level security, it is the last day of the rows **that person** can see.

## Distance to the target

```dax
Revenue Variance =
IF ( [Revenue Target] <> 0, [Invoiced Revenue] - [Revenue Target] )

Attainment (%) = DIVIDE ( [Invoiced Revenue], [Revenue Target] )

Revenue Variance (%) = DIVIDE ( [Revenue Variance], [Revenue Target] )
```

- 94% attainment and −6% variance say the same thing. Choose one for each page.
- With no target, all three are blank. Without the `IF`, a store with no target would show all of its revenue as "above target".

## Pace in an open month

Compares what happened with the part of the target that should be done by now.

```dax
Revenue Pace (%) =
VAR _today = [Last Data Date]
VAR _workdays =
    CALCULATE ( COUNTROWS ( 'Calendar' ), KEEPFILTERS ( 'Calendar'[Is Business Day] = TRUE () ) )
VAR _worked =
    CALCULATE (
        COUNTROWS ( 'Calendar' ),
        KEEPFILTERS ( 'Calendar'[Is Business Day] = TRUE () ),
        KEEPFILTERS ( 'Calendar'[Date] <= _today )
    )
VAR _targetSoFar = [Revenue Target] * DIVIDE ( _worked, _workdays )
RETURN
    IF ( HASONEVALUE ( 'Calendar'[Year Month] ), DIVIDE ( [Invoiced Revenue], _targetSoFar ) )
```

- **One month at a time.** With several, their targets would be mixed, so it is blank. Write it in the description.
- Shops that open every day count every day: remove the two filters on `Is Business Day`.
- In a closed month, it equals the attainment.
- For a cost, above 100% is the bad side.

## Status word and color

Two measures. The limits are only in the first one.

```dax
Revenue Status =
VAR _share = [Attainment (%)]
RETURN
    IF (
        NOT ISBLANK ( _share ),
        SWITCH ( TRUE (), _share < 0.9, "Below target", _share < 1, "Attention", "On target" )
    )

Revenue Status Color =
SWITCH (
    [Revenue Status],
    "On target", "#1A9E6B",
    "Attention", "#C98A12",
    "Below target", "#D64545"
)
```

- The limits are in "Status thresholds" of `AGENTS.md`, and the colors in `report-theme`.
- No data gives blank in both: neither good nor bad.
- **Lower is better** (cost, delay, lost customers)? Write the conditions the other way round. Do not reuse this measure.
- Show the word next to the color, always.
- In the catalog, both have `Type = Presentation` and the same folder, for example `Status`.

## Target without a relationship

For a target by month whose table cannot be connected to the calendar:

```dax
Revenue Target =
VAR _months = VALUES ( 'Calendar'[Year Month Number] )
RETURN
    CALCULATE (
        SUM ( fact_target[Target Amount] ),
        TREATAS ( _months, fact_target[Year Month Number] )
    )
```

- Try the relationship first: a column with the first day of the month is enough.
- The two columns need the same type and the same values: `202601` is not `"2026-01"`.
- A single day shows the target of the complete month. Do not use it in a visual by day.

## Position in a ranking

```dax
Store Position =
VAR _mine = [Invoiced Revenue]
VAR _ahead =
    FILTER ( ALL ( dim_store[Store] ), NOT ISBLANK ( [Invoiced Revenue] ) && [Invoiced Revenue] > _mine )
RETURN
    IF ( HASONEVALUE ( dim_store[Store] ) && NOT ISBLANK ( _mine ), COUNTROWS ( _ahead ) + 1 )
```

- It counts how many are ahead, and adds one. Two stores with the same revenue share the position.
- **Clicking one store does not make it number 1,** because `ALL` brings the others back.
- Filters on other columns stay: with a region selected, it is the position in that region. Say so in the title.
- The column has another one to sort it? `ALL` needs both: `ALL ( dim_store[Store], dim_store[Store Order] )`.
- A ranking of people may need permission: see the privacy rule in `AGENTS.md`.

## Value per customer

```dax
Revenue per Customer =
DIVIDE ( [Invoiced Revenue], DISTINCTCOUNT ( fact_sales[Customer ID] ) )
```

- **It looks back, not forward.** It is what customers spent in the period, not what they will spend in their lifetime. Do not call it LTV without agreeing on what LTV means here: revenue or margin, over how long, forecast or not.
- Someone who did not buy in the period is not in the denominator. If they should be, count them in the customer table.
- To compare with the cost of winning a customer, both numbers need the same group of customers and the same period.

## Lost customers

There is no formula before there is a definition. Ask what "lost" means:

| Definition | What the data needs |
|---|---|
| The contract was cancelled | The date of the cancellation |
| They stopped buying for some time | Only the sales, and the number of days |

A column that says who is lost **today** answers neither: it cannot say how many there were in March.

For the second one, with 90 days:

```dax
Lost Customers (%) =
VAR _days = 90
VAR _start = MIN ( 'Calendar'[Date] )
VAR _end = MIN ( MAX ( 'Calendar'[Date] ), [Last Data Date] )
VAR _before =
    CALCULATETABLE (
        VALUES ( fact_sales[Customer ID] ),
        DATESBETWEEN ( 'Calendar'[Date], _start - _days, _start - 1 )
    )
VAR _recent =
    CALCULATETABLE (
        VALUES ( fact_sales[Customer ID] ),
        DATESBETWEEN ( 'Calendar'[Date], _end - _days + 1, _end )
    )
RETURN
    IF ( _start <= _end, DIVIDE ( COUNTROWS ( EXCEPT ( _before, _recent ) ) + 0, COUNTROWS ( _before ) ) )
```

- Of those who were active when the period started, how many are not active at its end.
- **The first 90 days of data are wrong:** the purchases from before were never loaded. Leave them out.
- A customer who won and lost in the same period does not appear.

## Recency and frequency

```dax
Days since Last Purchase =
VAR _last = MAX ( fact_sales[Order Date] )
RETURN
    IF ( NOT ISBLANK ( _last ), INT ( [Last Data Date] - _last ) )

Number of Purchases = DISTINCTCOUNT ( fact_sales[Order ID] )
```

- With the revenue measure, these are the three parts of an RFM analysis.
- The limits between groups ("recent" is up to 30 days?) belong to the business.
- Show how many customers each group has. Never the list of people.
