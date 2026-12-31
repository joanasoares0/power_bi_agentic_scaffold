# Deneb: categories against their targets

The wide grey bar is the target. The thin one, inside it, is what happened. The category with the largest shortfall comes first: it is the one that needs a conversation.

**Fields in the visual, with these names:** `Category`, `Actual`, `Target`, `Status`, `Status Color`

Provider: **Vega-Lite**

```json
{
  "description": "Actual against target for each category, starting with the largest shortfall",
  "data": { "name": "dataset" },
  "transform": [
    { "calculate": "datum['Actual'] - datum['Target']", "as": "gap" },
    { "calculate": "datum['Target'] > 0 && isValid(datum['Actual']) ? pbiFormat(datum['Actual'] / datum['Target'], '0%') + ' ' + datum['Status'] : 'No target or no data'", "as": "reading" },
    { "calculate": "max(datum['Actual'], datum['Target'], 0)", "as": "rowEnd" }
  ],
  "encoding": {
    "y": {
      "field": "Category", "type": "nominal",
      "sort": { "field": "gap", "op": "min", "order": "ascending" },
      "axis": { "title": null, "domain": false, "ticks": false, "labelPadding": 8 }
    }
  },
  "layer": [
    {
      "mark": { "type": "bar", "height": { "band": 0.7 }, "color": "#DCE3EA" },
      "encoding": { "x": { "field": "Target", "type": "quantitative", "axis": null } }
    },
    {
      "mark": { "type": "bar", "height": { "band": 0.3 } },
      "encoding": {
        "x": { "field": "Actual", "type": "quantitative" },
        "color": { "field": "Status Color", "type": "nominal", "scale": null }
      }
    },
    {
      "mark": { "type": "text", "align": "left", "dx": 8, "color": "#1F2933" },
      "encoding": { "x": { "field": "rowEnd", "type": "quantitative" }, "text": { "field": "reading", "type": "nominal" } }
    }
  ],
  "config": {
    "font": "Segoe UI",
    "view": { "stroke": null },
    "axis": { "labelColor": "#1F2933", "labelFontSize": 12 },
    "text": { "fontSize": 12 },
    "padding": { "left": 4, "top": 4, "right": 110, "bottom": 4 }
  }
}
```

## Adapt it

- **A cost:** the worst is the largest excess. Change `order` to `descending`.
- **Always the same order** (e.g. phases of a process): put a number in the visual, and use it in `sort` in place of `gap`.
- **Long status words:** increase the `right` padding, or they are cut.

## Know that

- A category with no target has only the thin bar. `Status Color` should give it a neutral color: with a blank one, Vega-Lite chooses.
- All the rows share the scale, so sizes can be compared. A very large category makes the others tiny: use the percentage instead.
- The division here is for one category. A total needs its own measure.
