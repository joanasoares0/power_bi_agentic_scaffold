# Deneb: progress ring

One percentage: how much of the target is done. It takes more space than a number and says little more, so use it once on a page, for the KPI that matters.

**Fields in the visual, with these names:** `Attainment` (0.94 is 94%), `Status`, `Status Color`. Only measures, so that there is one row.

Provider: **Vega-Lite**

```json
{
  "description": "Share of the target reached",
  "data": { "name": "dataset" },
  "transform": [
    { "calculate": "isValid(datum['Attainment'])", "as": "known" },
    { "calculate": "datum.known ? clamp(datum['Attainment'], 0, 1) * 2 * PI : 0", "as": "sweep" }
  ],
  "params": [
    { "name": "outer", "expr": "min(width, height) / 2 - 4" },
    { "name": "inner", "expr": "outer * 0.78" }
  ],
  "layer": [
    { "mark": { "type": "arc", "theta": 0, "theta2": 6.28319, "innerRadius": { "expr": "inner" }, "outerRadius": { "expr": "outer" }, "color": "#DCE3EA" } },
    {
      "mark": { "type": "arc", "theta": 0, "theta2": { "expr": "datum.sweep" }, "innerRadius": { "expr": "inner" }, "outerRadius": { "expr": "outer" } },
      "encoding": { "color": { "field": "Status Color", "type": "nominal", "scale": null } }
    },
    {
      "mark": {
        "type": "text", "baseline": "bottom", "dy": 4, "fontWeight": 600, "color": "#1F2933",
        "fontSize": { "expr": "outer * 0.42" },
        "text": { "expr": "datum.known ? pbiFormat(datum['Attainment'], '0%') : '–'" }
      }
    },
    {
      "mark": {
        "type": "text", "baseline": "top", "dy": 8, "color": "#3E4C59",
        "fontSize": { "expr": "max(10, outer * 0.16)" },
        "text": { "expr": "datum.known ? datum['Status'] : 'No data'" }
      }
    }
  ],
  "config": { "font": "Segoe UI", "view": { "stroke": null } }
}
```

## Adapt it

- **Thicker or thinner:** the `0.78` in `inner`. Closer to 1 is thinner.
- **Long status words:** they have to fit inside the ring. Shorten the word, not the letters.

## Know that

- The ring follows the smaller side of the visual.
- Above 100% it is full, and the number has the real value. If the part above is the message, use [categories against their targets](./deneb-bullet.md), even with one category.
- **Never several rings side by side.** People compare lengths well and angles badly.
