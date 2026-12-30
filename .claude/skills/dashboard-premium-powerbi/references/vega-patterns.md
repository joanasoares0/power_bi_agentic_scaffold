# Vega patterns for Deneb

Deneb and Vega change. Confirm in the official documentation before stating a behavior: [Deneb](https://deneb.guide/docs), [Vega](https://vega.github.io/vega/docs/).

## Tokens in signals

Put colors, spacing and sizes in signals at the top, not scattered through the JSON.

```json
{
  "signals": [
    { "name": "pad", "update": "max(12, min(24, width * 0.035))" },
    { "name": "isCompact", "update": "width < 420 || height < 180" },
    { "name": "innerW", "update": "max(0, width - 2 * pad)" },
    { "name": "cAccent", "update": "pbiColor(0)" },
    { "name": "cGood", "update": "pbiColor('good')" },
    { "name": "cNeutral", "update": "pbiColor('neutral')" },
    { "name": "cBad", "update": "pbiColor('bad')" }
  ]
}
```

- Position with signals relative to `width` and `height`, not dozens of unrelated fixed coordinates.

## Datasets with predictable names

| Name | Content |
|---|---|
| `dataset` | Rows from Power BI |
| `agg` | Consolidated total, 1 row |
| `series` | Time series or categories, sorted |
| `lastPoint` | The most recent period |

- **A mark is drawn for each row.** If a card shows the total, aggregate to one row. Never trust that only one will arrive.
- **Derived values come from the same base.** Attainment = total actual ÷ total target, never the average of the row percentages. The same applies to status, color and difference.
- Only sum what is additive. For a distinct count or a ratio, the total comes from a DAX measure.
- **Sort explicitly:** month by number, ranking by value, stages by an index.
- **Scales** for mapping data (position, color, dates). **Arithmetic with signals** for interface layout (cards, zones, gauges).

```json
{
  "name": "agg",
  "source": "dataset",
  "transform": [
    { "type": "aggregate", "fields": ["Revenue", "Target"], "ops": ["sum", "sum"], "as": ["actual", "target"] },
    { "type": "formula", "as": "attainment", "expr": "datum.target > 0 ? datum.actual / datum.target : null" }
  ]
}
```

## Order of marks

Shadow → surface → borders → areas and tracks → main data → indicators → text → highlights → hit areas.

- **Light shadow:** a copy of the rectangle behind, moved 2–4 px, with low opacity.
- **Glow:** 2 or 3 overlapping circles, from very low to full opacity.
- Give groups and datasets meaningful names.

## Formatting

- `pbiFormat(value, format, options)` follows the Power BI format and locale. `pbiFormatAutoUnit` chooses the unit (K, M).
- For measures, Deneb can also expose `<measure>__format` and `<measure>__formatted`. Check the exact field names in the dataset.
- Keep the number for calculations. Convert to text only for display.

## Theme

- `pbiColor(0)`, `pbiColor(1)`... for the data colors; `'good'`, `'neutral'`, `'bad'`, `'min'`, `'middle'`, `'max'` for meaning. A second argument from -1 to 1 darkens or lightens.
- Fixed colors only when the brand or a business rule demands it.

## Tooltips

- A good tooltip adds: which period, category, value, target and variation. It does not repeat what is already visible.
- Enable it in Deneb's settings and set `tooltip` on marks that correspond to dataset rows.

## Cross-filtering

- Enable it only when a click must filter other visuals. It is off by default.
- `__selected__` has the values `on`, `off` and `neutral`. Always give feedback: for example, opacity 1, and 0.25 when `off`.
- There is a limit of selected points (50 by default, configurable up to 250 according to the documentation).
- **Advanced mode** (Vega) only when a mark represents transformed data and the click has to find the original rows. Explain why before using it.

## Interaction

- Acceptable: hover, tooltip, selection, focus on a point.
- Avoid whatever delays reading, hides essential information or needs precision on touch.

## Performance

- Aggregate early, in DAX when possible.
- Few decorative marks, no duplicate datasets, shared signals, few glow layers.
- Deneb receives a limited number of rows by default. Confirm that none are missing.

## When it renders wrong

1. Do not rewrite everything. Find out whether it is data, transform, layout or mark.
2. Look at the dataset: field names, number of rows, blanks.
3. Remove layers until you find the fault, fix the cause, and restore them.

Rebuild a complex visual in this order: surface → plain text with one field → transformed dataset → KPI → microvisual → status → interaction → finishing.
