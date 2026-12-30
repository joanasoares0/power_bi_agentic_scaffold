# Template: bullet chart (Deneb, Vega-Lite)

Bar = actual, tick = target, grey = scale, text = % of target.

**Fields in Values, with these names:** `Category`, `Actual`, `Target`, `Status Color`.

```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "description": "Actual against target by category",
  "background": "transparent",
  "data": { "name": "dataset" },
  "transform": [
    { "joinaggregate": [ { "op": "max", "field": "Actual", "as": "maxActual" }, { "op": "max", "field": "Target", "as": "maxTarget" } ] },
    { "calculate": "max(datum.maxActual, datum.maxTarget) * 1.05", "as": "scaleMax" },
    { "calculate": "datum['Target'] > 0 ? datum['Actual'] / datum['Target'] : null", "as": "attainment" },
    { "calculate": "isValid(datum.attainment) ? format(datum.attainment, '.1%') : 'No target'", "as": "label" }
  ],
  "encoding": {
    "y": { "field": "Category", "type": "nominal", "sort": { "field": "Actual", "order": "descending" }, "axis": { "title": null, "ticks": false, "domain": false, "labelFontWeight": "bold", "labelColor": "#111827" } }
  },
  "layer": [
    { "mark": { "type": "bar", "height": 16, "color": "#E5E7EB", "cornerRadius": 3 },
      "encoding": { "x": { "field": "scaleMax", "type": "quantitative", "stack": null, "axis": { "title": null, "grid": false, "tickCount": 4, "labelColor": "#4B5563" } } } },
    { "mark": { "type": "bar", "height": 9, "cornerRadius": 3 },
      "encoding": { "x": { "field": "Actual", "type": "quantitative", "stack": null }, "color": { "field": "Status Color", "type": "nominal", "scale": null } } },
    { "transform": [ { "filter": "isValid(datum['Target'])" } ],
      "mark": { "type": "tick", "thickness": 2, "size": 24, "color": "#111827" },
      "encoding": { "x": { "field": "Target", "type": "quantitative" } } },
    { "mark": { "type": "text", "align": "left", "dx": 8, "fontWeight": "bold", "color": "#111827" },
      "encoding": { "x": { "field": "scaleMax", "type": "quantitative" }, "text": { "field": "label", "type": "nominal" } } }
  ],
  "config": { "font": "Segoe UI", "view": { "stroke": null } }
}
```

- **Zones (optional):** `bar` layers in shades of grey, from the largest to the smallest, before the value bar.
- **Meaning:** for sales, above 100% is good. For spending against a budget, it is an alert. The rule belongs in the `Status Color` measure.
- The `attainment` here is per category, from the same two measures. A total must come from a measure.
