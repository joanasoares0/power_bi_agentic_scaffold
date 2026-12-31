# Writing Vega for Deneb

What is different when Vega runs inside Power BI, and how to write a specification that someone else can change. For the rest: [Deneb](https://deneb.guide/docs/getting-started) and [Vega](https://vega.github.io/vega/docs/) documentation.

## What Deneb adds

| Need | Use | Know that |
|---|---|---|
| The rows of the visual | A dataset called `dataset` | In a field name, `.`, `[`, `]`, `\` and `"` become `_` |
| The size of the visual | `denebContainer.width`, `denebContainer.height` | Before Deneb 2.0: `pbiContainerWidth`, `pbiContainerHeight` |
| Colors of the theme | `pbiColor(0)` for the first one; `pbiColor('good')`, `'neutral'`, `'bad'` | A second value, from -1 to 1, makes it darker or lighter |
| Numbers as in Power BI | `pbiFormat(value, '#,0')`, `pbiFormatAutoUnit(value, '#,0.0')` | They return text. Keep the number for the calculations |

**Deneb 2.0** is from September 2026 ([changes](https://deneb.guide/docs/changelog)). In an older specification, also look for:

- `"$schema"` at the top: remove it, it gives a warning.
- `__identity__` and `__key__`: now `__row__`.
- `<measure>__format`, `__formatted`, `__highlight`: they have to be turned on for each field.

**Rows:** up to 30,000. Reading more is possible, but PDF and PowerPoint may come out incomplete. If you are near the limit, the calculation belongs in DAX.

## The order of the file

1. **Signals:** margin, colors, limits, and what changes with the size. Everything someone may want to adjust, with a name.
2. **Data:** `dataset`, then one step for each need.
3. **Scales:** only for marks that represent data.
4. **Marks:** from the back to the front. Each one with a `name`.

[vega-starter.json](./vega-starter.json) follows this order.

## Data: one dataset for each need

A mark is drawn once **for each row**. Twelve months and a title connected to `dataset` give twelve titles, one over the other. They look like one, only a little bolder.

| Dataset | Rows | For |
|---|---|---|
| `months` | One for each month, sorted | Columns, line |
| `total` | One | The number, the status |

- **Percentages come from the totals:** sum of the actual ÷ sum of the target. The average of twelve percentages is another number.
- **What cannot be added up** arrives as a measure.
- **`total` with no rows** means no data. That is what decides the sentence to show.
- `null` counts as zero in an operation. Test with `isValid` first.
- The rows can arrive in any order. Sort with `collect`, by a number.

## Size: decide with signals

```json
[
  { "name": "showMonths", "update": "width >= 380" },
  { "name": "bigText", "update": "clamp(height * 0.2, 22, 44)" }
]
```

- **First remove, then reduce.** Text below 11 is not read by anyone.
- One signal for each decision, and `opacity` in the marks that depend on it.
- `limit` in a text cuts it with "…" before it covers its neighbor.

## A click that filters the page

Off by default. Turn it on in Deneb's settings only if the brief asks for it.

- Each row gets `__selected__`: `on`, `off` or `neutral`. Show it, or nobody understands what happened:

```json
{ "opacity": { "signal": "datum['__selected__'] === 'off' ? 0.3 : 1" } }
```

- The click works in marks connected to rows of `dataset`. A mark of `total` does not know which rows it came from. There is an advanced mode for that, much harder to maintain.
- By default, up to 50 points can be selected. The setting goes up to 250.

## Tooltips

Turn them on in the settings, and add `tooltip` to the mark. Say what is **not** on the screen: the exact value, the target, the complete name of the month.

## It draws nothing, or draws it wrong

Do not start again. Find the step where it stops being right:

1. **`dataset`:** in Deneb's data viewer, are the names, the number of rows and the blanks as expected?
2. **Each dataset:** does `total` have one row? Is `share` a number?
3. **Signals:** is one `null` or `NaN`? Everything that uses it disappears.
4. **Marks:** give the suspect one a fixed position and color. If it appears, the problem is in the encoding. If it does not, in the data.
5. **Order:** is something drawn over it?

**Slow?** Fewer rows, then fewer marks. Shadows and transparencies are drawn too.
