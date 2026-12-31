---
name: html-deneb-visuals
description: Ready templates for what native Power BI visuals cannot draw. HTML measures for KPI cards and tables with a trend in each row, SVG measures for small bars inside native tables and matrices (no custom visual needed), and simple Deneb charts in Vega-Lite (actual against target, progress ring, line with comparison). Use for an HTML measure, HTML Content, SVG measure, nicer card, table with sparkline, traffic light, gauge, bullet chart, Deneb, Vega-Lite, or to replace R or Python visuals. For one visual with several zones, its own layout or advanced interaction, use dashboard-premium-powerbi.
---

# HTML, SVG and Deneb templates

Copy a template, connect it to the measures of the project, test it with bad data. Do not start from an empty page.

> In the HTML and SVG templates, replace every name in `<...>` listed at the top, such as `[<Actual>]`, with a field that exists. HTML tags, such as `<div>`, stay. The Deneb templates use general names (`Actual`, `Target`): rename the fields in the visual to match.

## 1. Do you need one?

A native visual with the theme is faster to build, works with the keyboard and with a screen reader, and somebody else can change it. Use a template when it cannot show what is needed. Then:

| The reader needs | Use | Template |
|---|---|---|
| One number with its target | HTML | [html-card](./references/html-card.md) |
| A table with a trend in each row | HTML | [html-table-sparkline](./references/html-table-sparkline.md) |
| A small bar inside a **native** table, matrix or card | SVG | [svg-measure](./references/svg-measure.md) |
| Several categories against their targets | Deneb | [deneb-bullet](./references/deneb-bullet.md) |
| One percentage, as a shape | Deneb | [deneb-gauge](./references/deneb-gauge.md) |
| A trend against another period | Deneb | [deneb-area](./references/deneb-area.md) |
| Several of these in one visual | Deneb, in Vega | `dashboard-premium-powerbi` |

What decides between them:

| | HTML | SVG | Deneb |
|---|---|---|---|
| **Written in** | A DAX measure | A DAX measure | JSON, inside the visual |
| **Needs a custom visual** | Yes | **No** | Yes |
| **A click filters the page** | No | No | Yes, if turned on |
| **Follows the theme** | No | No | Yes, with `pbiColor` |

**R and Python visuals are not an option.** They [stop working in May 2027](https://learn.microsoft.com/power-bi/connect-data/service-python-packages-support), including in published reports. Replace the ones that exist.

## 2. Collect what the template needs

- [ ] **Permission:** "Custom visuals" in `CONVENTIONS.md`. If they are not allowed, only SVG is left.
- [ ] **Measures:** all of them in the catalog and in the model. If one is missing, `bus-matrix` and then `dax-measures`.
- [ ] **Status word and color:** two measures, from `dax-patterns.md` in `dax-measures`. The limits come from `AGENTS.md`.
- [ ] **Colors:** those of `report-theme`. The templates have its default ones.

| Used for | Color |
|---|---|
| Main text, secondary text | `#1F2933`, `#3E4C59` |
| Background, tracks and lines | `#FFFFFF`, `#DCE3EA` |
| Data | `#1F5FA8` |

**If the theme changes, HTML and SVG do not.** Search the measures for the old colors.

## 3. Rules for every template

**The number**

- Totals and percentages come from measures. The visual only draws.
- No data is written as "No data" or a dash. It is not zero, and it has no status color.
- An HTML or SVG measure is the last step: no other measure uses it. In the catalog, `Type = Presentation`.

**The reader**

- Status always has its word or number. Color only helps to find it.
- A screen reader gets little or nothing from these visuals. Write the alt text, and have the exact values in a native table.
- No rows about people, unless `AGENTS.md` allows it.

**The code**

- Nothing comes from outside: no script, font, image or data from an address.
- Text from the data can contain `&`, `<` or `>`. Replace them before putting it in HTML or SVG.
- Numbers used to draw (widths, positions) go through `FORMAT ( ..., "0" )`. In many languages the decimal separator is a comma, and the drawing breaks.

## Gate: how to deliver

1. **Before:** which template, and why a native visual is not enough.
2. **The complete code,** with the list of measures and, in Deneb, the exact name each field must have in the visual.
3. **Ask the person to try it with:**
   - [ ] a value confirmed in another visual;
   - [ ] an item with no data, and one with no target;
   - [ ] one item selected, and the total;
   - [ ] the final size on the page.
4. **Say what was not tested.** The usual ones: the Service, PDF export, the phone and an embedded report. Custom visuals can behave differently in each.
