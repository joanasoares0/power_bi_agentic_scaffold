# DAX patterns

Ready patterns for common requests. Every measure still goes through the catalog first (`bus-matrix`), with its definition approved.

> Table, column and measure names are **examples**.

## Reference date: "up to the date"

```dax
Last Data Date =
CALCULATE ( MAX ( 'fact_sales'[Order Date] ), REMOVEFILTERS () )
```

- Prefer the last date with data over `TODAY()`: the result does not change by itself when the data is late, and tests can be repeated.
- Use `TODAY()` only when the business wants the calendar day (e.g. overdue invoices).
- With RLS, `REMOVEFILTERS` does not lift the security: each person sees the last date of their own data.

## Variance against target

```dax
Revenue Variance =
VAR _target = [Revenue Target]
RETURN IF ( NOT ISBLANK ( _target ), [Invoiced Revenue] - _target )

Revenue Variance (%) = DIVIDE ( [Revenue Variance], [Revenue Target] )
```

- Actual, target, gap and attainment are four different measures.

## Table with no relationship to the calendar

When a budget has only a text or number for the month and cannot be related:

```dax
Planned Budget =
CALCULATE (
    SUM ( 'fact_budget'[Monthly Budget] ),
    TREATAS ( VALUES ( 'Calendar'[Year Month Number] ), 'fact_budget'[Year Month Number] )
)
```

- Prefer a relationship when it is possible (e.g. through day 1 of the month).
- Both columns have the same type and format.
- It works by month. By day, it returns the budget of the whole month: do not show it by day.

## Pace (pacing): are we on the expected rhythm?

```dax
Budget Pace (%) =
VAR _lastDate = [Last Data Date]
VAR _days = COUNTROWS ( 'Calendar' )
VAR _elapsed = COUNTROWS ( FILTER ( 'Calendar', 'Calendar'[Date] <= _lastDate ) )
VAR _expected = [Planned Budget] * DIVIDE ( _elapsed, _days )
RETURN
    IF ( HASONEVALUE ( 'Calendar'[Year Month Number] ), DIVIDE ( [Spend], _expected ) )
```

- Requires **one month** in context: with several, it returns blank. Say this in the description.
- Use business days instead of calendar days if that is the rule (`'Calendar'[Is Business Day]`).
- 100% = on pace. For spending, above can be the alert.

## Status and color

```dax
Attainment Status Color =
VAR _value = [Attainment (%)]
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( _value ), BLANK (),
        _value >= 1, "#1A9E6B",   // good
        _value >= 0.9, "#C98A12", // attention
        "#D64545"                 // bad
    )
```

- **Test blank first.** Otherwise, an item with no data appears in red.
- Thresholds come from "Status thresholds" in `AGENTS.md`; colors from the theme (`report-theme`).
- Check the direction: for cost, delay or churn, lower is better.
- Use in the conditional formatting of native visuals, in HTML and in Deneb. Next to it, a measure with the status word: color alone is not enough.
- In the catalog: `Type = Presentation`, in its own folder (e.g. `Status`).

## Ratios with units

- Percentage `0.0%` · multiple `0.00"x"` · currency as in `CONVENTIONS.md`.

## Ranking that keeps its universe

```dax
Rank =
IF (
    HASONEVALUE ( 'dim_table'[column_name] ) && NOT ISBLANK ( [measure_name] ),
    RANKX ( ALL ( 'dim_table'[column_name] ), [measure_name], , DESC, DENSE )
)
```

- Replace `dim_table`, `column_name` and `measure_name` with the real names.
- `ALL` here, not `REMOVEFILTERS`: `RANKX` needs a table, and `REMOVEFILTERS` does not return one.
- If the column is sorted by another one, include both: `ALL ( 'dim_table'[column_name], 'dim_table'[sort_column] )`.
- The position does not become #1 when one item is selected.
- State the universe in the title: among all items, or only those of the region?

## Customer value (LTV)

```dax
Average Revenue per Customer =
AVERAGEX ( VALUES ( 'fact_sales'[Customer ID] ), [Invoiced Revenue] )

LTV to CAC =
DIVIDE ( [Average Margin per Customer], [Average Acquisition Cost] )
```

- This is the **historical** value in the filtered period, not a forecast of lifetime. Name it accordingly.
- Ask: revenue or margin? Which period? Do customers without purchases count? Here they do not.
- Numerator and denominator refer to the same group of customers.

## Churn

- **Ask for the definition first:** what counts as lost (cancelled contract, or N days without buying), in which period, and what the base is.
- The usual rate: customers lost **in the period** ÷ customers active **at the beginning**.
- A `Status = "Churn"` attribute only shows today's picture. It is **not** a monthly rate, and must not be used to filter the past.
- To analyze over time, a cancellation date or a history of the status is needed.

## Recency, frequency, monetary value (RFM)

```dax
Recency (days) =
VAR _lastPurchase = MAX ( 'fact_sales'[Order Date] )
RETURN IF ( NOT ISBLANK ( _lastPurchase ), DATEDIFF ( _lastPurchase, [Last Data Date], DAY ) )

Frequency = DISTINCTCOUNT ( 'fact_sales'[Order ID] )
```

- Monetary value is the approved revenue measure.
- The segment limits are a business decision. Show segments, never a list of people.
