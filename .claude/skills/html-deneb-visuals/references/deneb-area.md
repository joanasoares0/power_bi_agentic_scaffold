# Deneb: trend against another period

A line with a soft area under it, the other period as a dashed line, and the last value written at the end.

**Fields in the visual, with these names:** `Date` (the first day of each month), `Value`, `Comparison` (optional: last year, target).

Provider: **Vega-Lite**

```json
{
  "description": "Monthly value, compared with the same months of last year",
  "data": { "name": "dataset" },
  "params": [
    { "name": "main", "expr": "pbiColor(0)" },
    { "name": "quiet", "value": "#66717D" }
  ],
  "encoding": {
    "x": { "field": "Date", "type": "temporal", "axis": { "title": null, "format": "%b", "tickCount": "month", "labelOverlap": true, "grid": false } }
  },
  "layer": [
    {
      "mark": { "type": "area", "opacity": 0.12, "color": { "expr": "main" } },
      "encoding": { "y": { "field": "Value", "type": "quantitative" } }
    },
    {
      "mark": { "type": "line", "strokeDash": [4, 3], "strokeWidth": 1.5, "color": { "expr": "quiet" } },
      "encoding": { "y": { "field": "Comparison", "type": "quantitative" } }
    },
    {
      "mark": { "type": "line", "strokeWidth": 2.5, "color": { "expr": "main" } },
      "encoding": { "y": { "field": "Value", "type": "quantitative", "axis": { "title": null, "tickCount": 3, "gridColor": "#DCE3EA", "domain": false, "ticks": false } } }
    },
    {
      "transform": [
        { "filter": "isValid(datum['Value'])" },
        { "window": [{ "op": "row_number", "as": "fromEnd" }], "sort": [{ "field": "Date", "order": "descending" }] },
        { "filter": "datum.fromEnd === 1" }
      ],
      "encoding": { "y": { "field": "Value", "type": "quantitative" } },
      "layer": [
        { "mark": { "type": "circle", "size": 70, "opacity": 1, "color": { "expr": "main" } } },
        {
          "mark": { "type": "text", "align": "left", "dx": 9, "fontSize": 13, "fontWeight": 600, "color": "#1F2933", "text": { "expr": "pbiFormatAutoUnit(datum['Value'], '#,0.0')" } }
        }
      ]
    }
  ],
  "config": {
    "font": "Segoe UI",
    "view": { "stroke": null },
    "axis": { "labelColor": "#3E4C59" },
    "padding": { "left": 4, "top": 8, "right": 56, "bottom": 4 }
  }
}
```

## Adapt it

- **No comparison:** remove the second layer.
- **More than one year:** change `format` to `%b %Y`.
- **Small changes in a large number:** remove the area layer and add `"scale": { "zero": false }` to each `y`. With an area, the axis has to start at zero.
- **Several products or regions:** this is not the template. Lines with names, in a native visual, are easier to read.

## Know that

- The title of the visual must say what the dashed line is. There is no legend.
- The last value is the last month **with data**, even when the comparison continues.
- An open month always looks like a fall. Leave it out in the measure, or say it in the title.
- With no data, only the axis appears.
