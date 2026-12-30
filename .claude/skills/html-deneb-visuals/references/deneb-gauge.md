# Template: progress ring (Deneb, Vega-Lite)

A ring, not a needle: simpler and more reliable.

**Fields in Values, with these names:** `Attainment` (e.g. 0.94) and `Status Color`. One row.

```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "description": "Attainment of the target",
  "background": "transparent",
  "data": { "name": "dataset" },
  "layer": [
    {
      "transform": [
        { "calculate": "isValid(datum['Attainment']) ? clamp(datum['Attainment'], 0, 1) : 0", "as": "value" },
        { "calculate": "1 - datum.value", "as": "rest" },
        { "fold": [ "value", "rest" ], "as": [ "segment", "share" ] },
        { "calculate": "datum.segment === 'value' ? 1 : 2", "as": "position" }
      ],
      "mark": { "type": "arc", "innerRadius": 58, "outerRadius": 80 },
      "encoding": {
        "theta": { "field": "share", "type": "quantitative", "stack": true, "scale": { "domain": [ 0, 1 ] } },
        "order": { "field": "position", "type": "quantitative" },
        "color": {
          "condition": { "test": "datum.segment === 'value'", "field": "Status Color", "type": "nominal", "scale": null },
          "value": "#E5E7EB"
        }
      }
    },
    {
      "transform": [ { "calculate": "isValid(datum['Attainment']) ? format(datum['Attainment'], '.1%') : 'No data'", "as": "label" } ],
      "mark": { "type": "text", "fontSize": 24, "fontWeight": "bold", "color": "#111827" },
      "encoding": { "text": { "field": "label", "type": "nominal" } }
    }
  ],
  "config": { "font": "Segoe UI", "view": { "stroke": null } }
}
```

- **Above 100%:** the ring is full and the text shows the real value. If the excess matters, use the bullet chart.
- **Half-moon:** add `"range": [ -1.5708, 1.5708 ]` to the `theta` scale.
- **Status word:** add it below, or in the title of the visual. Color alone is not enough.
- **One metric only.** To compare categories, use the bullet chart.
- The radius is fixed. For a ring that adapts to its space, use `dashboard-premium-powerbi`.
