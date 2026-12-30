# Template: area with gradient (Deneb, Vega-Lite)

Time series with a thick line, soft fill, both ends marked and the last point labeled.

**Fields in Values, with these names:** `Date` (a date) and `Value`.

```json
{
  "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
  "description": "Trend over time",
  "background": "transparent",
  "data": { "name": "dataset" },
  "transform": [
    { "filter": "isValid(datum['Value'])" },
    { "joinaggregate": [ { "op": "min", "field": "Date", "as": "firstDate" }, { "op": "max", "field": "Date", "as": "lastDate" } ] },
    { "calculate": "time(datum['Date']) === time(datum.firstDate) || time(datum['Date']) === time(datum.lastDate)", "as": "isEdge" }
  ],
  "encoding": {
    "x": { "field": "Date", "type": "temporal", "axis": { "title": null, "grid": false, "labelColor": "#4B5563" } },
    "y": { "field": "Value", "type": "quantitative", "axis": { "title": null, "grid": false, "tickCount": 4, "labelColor": "#4B5563" } }
  },
  "layer": [
    { "mark": {
        "type": "area",
        "line": { "color": "#1F5FA8", "strokeWidth": 3 },
        "color": {
          "gradient": "linear", "x1": 1, "y1": 1, "x2": 1, "y2": 0,
          "stops": [ { "offset": 0, "color": "rgba(31,95,168,0)" }, { "offset": 1, "color": "rgba(31,95,168,0.45)" } ]
        }
      } },
    { "transform": [ { "filter": "datum.isEdge" } ],
      "mark": { "type": "point", "filled": true, "opacity": 1, "size": 90, "color": "#1F5FA8" } },
    { "transform": [ { "filter": "datum.isEdge && time(datum['Date']) === time(datum.lastDate)" } ],
      "mark": { "type": "text", "align": "right", "dy": -14, "fontWeight": "bold", "color": "#111827" },
      "encoding": { "text": { "field": "Value", "type": "quantitative", "format": ",.0f" } } }
  ],
  "config": { "font": "Segoe UI", "view": { "stroke": null } }
}
```

- The first and last points are found by date: no extra field is needed.
- The gradient ends transparent, so it works on any background.
- **Several series:** use lines without fill, add `"color": { "field": "Category" }` and find the edges by category (`"groupby": ["Category"]`).
- An area starts at zero. To show small variations, use only the line.
- An open month at the end looks like a fall: remove it or say so.
