# Components

Think in reusable parts: **containers** (card, inset panel, accent rail), **data** (big number, delta, progress, bullet, sparkline, gauge), **identity** (avatar, name, badge, rank), **context** (period, filter state, benchmark, target) and **interaction** (hover, selected, hit area).

## KPI card

| Layer | Example |
|---|---|
| 1. Label, short and discreet | `REVENUE` |
| 2. Main number, the largest element | `$13.70M` |
| 3. Reference | `Target $14.55M` |
| 4. Context or trend | `94.2% of target` · `▲ 7.2% vs previous month` |

- Never eight KPIs with the same weight.

## Target comparison

- **Actual, target, gap and attainment are four different things.** Name each one.
- If space is limited, do not use two metrics that say the same.

## Sparkline and lines

- Main line strong, area very subtle, last point highlighted, final label optional.
- No grid, legend, full axis or label on every point.
- Baseline, maximum or minimum only if they add something. Benchmark dashed.
- The last point is identified by the sort key, never by the order of arrival.

## Gauge

Answers "where are we within a range?". It is not a decorative speedometer.

- Background arc, meaningful segments, indicator, central value, status, and target when needed.
- If the KPI can exceed 100%, do not silently cut it: use a domain such as 0–120%, or a documented maximum.
- Protect the angle: minimum, maximum, clamp and division by zero.

## Status light

- Only one light looks active; inactive ones have low contrast.
- Always with the status word and the percentage. Never color alone.
- Composition: KPIs on one side, light on the other, context at the bottom.

## Entity card (salesperson, store, product)

| Zone | Content |
|---|---|
| A. Identity | Photo or avatar, name, place, rank or status |
| B. Performance | Main KPI, target, delta, variation |
| C. Microvisual | Gauge, sparkline or small bullet |

- Requires a single selection. Without it, show the instruction.
- When narrow, keep name, KPI and status.
- Privacy: showing one person's performance needs to be allowed by `AGENTS.md`.

## Ranking

- State the universe: "Ranking among all stores".
- The global ranking comes from a **DAX measure** that keeps its universe when one item is selected. Never fix it inside Vega.
- Horizontal bars, sorted, label close, selected item highlighted.

## Bars and progress

- Bars start at a coherent baseline (zero when comparing size).
- Progress: track, fill, target, percentage.

## Badges and microtext

- Badge: short (`#2`, `ON TRACK`, `+7.2%`), discreet background, rounded, good contrast. Never a long sentence.
- Microtext is context (`vs previous month`). Never hide critical information in it.
- Arrows: `▲` up, `▼` down, `●` neutral. Their **color** depends on the meaning of the KPI.

## Microcharts in cards

- Not a full chart made smaller. Remove title, legend, axis and grid.
- Keep shape, direction, last point and important exceptions.

## Labels

- No clipping, collision or value hidden behind the mark.
- Dense series: label the last point, or maximum and minimum. The rest goes in the tooltip.

## Images

- Do not assume an external image URL works inside Deneb in every environment.
- Safer: Deneb draws the space, and a native image visual, with the column categorized as Image URL, sits on top.
- Test in Desktop **and** in the Service before calling it portable.

## Example blueprints

**Target status light** · Values: `[Invoiced Revenue]`, `[Revenue Target]`

- Left: label, revenue, target, attainment. Right: vertical light and status word.
- Aggregate both measures in the spec, and recalculate attainment and status from the totals.

**Salesperson card** · Values: photo URL, name, city, `[Invoiced Revenue]`, `[Revenue Target]`, `[Attainment (%)]`, `[Gap to Target]`, `[Revenue (MoM %)]`, `[Overall Rank]`, `[Status Color]`

- Identity, KPIs, gauge. Instruction state when no one is selected. Rank from the global measure.

**KPI + sparkline** · Values: year month, year month number, `[Invoiced Revenue]`, `[Revenue Target]`

- Left: label, big number, target, attainment. Right: sparkline with last point.
- The monthly rows stay for the series; the total comes from an aggregated dataset. Working spec: [vega-starter.json](./vega-starter.json).
