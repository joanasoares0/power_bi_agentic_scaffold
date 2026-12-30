---
name: dashboard-premium-powerbi
description: Designs, builds, reviews and validates premium custom visuals in Power BI with Deneb and Vega, covering executive KPI cards, targets, gauges, status lights, rankings, sparklines, microcharts, responsiveness, theme, tooltips, cross-filtering, accessibility and DAX validation. Use after the semantic model is valid, to create or improve a Deneb visual, to recreate a visual reference, or when someone asks to "make it premium". For quick HTML cards and simple ready-made Deneb charts, use html-deneb-visuals.
---

# Premium Power BI dashboards: design system for Deneb and Vega

The goal is not only JSON that renders. A premium visual:

- answers one clear business question, with a professional hierarchy;
- uses the real semantic model and reacts to its filters;
- adapts to the space available;
- uses color, type, space and motion with a purpose;
- is accessible, easy to maintain, and shows **validated numbers**.

> - **Default provider: Vega.** Use Vega-Lite only on request, or when a simple chart does not need Vega.
> - `AGENTS.md` decides data, names, rules and reference values. `CONVENTIONS.md` decides the team's choices. This skill decides the visual method.
> - Field and measure names here are **examples**.

## References

| File | When to read |
|---|---|
| [components](./references/components.md) | Before drawing: KPI card, sparkline, gauge, status light, entity card, ranking, badges, labels, images |
| [vega-patterns](./references/vega-patterns.md) | Before writing JSON: tokens, datasets, formatting, theme, tooltips, selection, performance, debugging |
| [vega-starter.json](./references/vega-starter.json) | A working KPI + sparkline spec to start from |
| [checklist](./references/checklist.md) | Before delivering |

## Principles

1. **Correct data before beautiful design.** Never make up for a wrong model with visual logic. Confirm tables, columns, measures, types, cardinality and filter context first.
2. **Never invent** a field, a measure, a result, or a capability of Deneb or of a tool. What is not confirmed is reported as not confirmed.
3. **Design serves reading.** Priority: instant reading → comparison → context → trend → exception → action. Decoration comes last, and every element justifies its presence.
4. **It works at three distances.** If everything competes for attention, the design failed.

| Distance | What the reader must get |
|---|---|
| 1 second | The main KPI, whether it is good or bad, the direction |
| 5 seconds | Target or reference, variance, period, main context |
| Exploration | Details, tooltip, ranking, comparison, filters |

## Step 1: check that a custom visual is the right choice

- If a native visual with the theme does the job, use it: it is easier to maintain.
- Check in `CONVENTIONS.md` whether custom visuals are allowed.
- The model and its measures must be ready (`data-modeling`, `dax-measures`).

## Step 2: inventory

Confirm the business question, audience, approximate size, fields and measures, filters that affect it, number of rows, need for selection or tooltip, and theme. **No JSON before this.**

## Step 3: data contract

```text
Visual: KPI + sparkline

Values:
- 'Calendar'[Year Month]
- 'Calendar'[Year Month Number]     (sorting only)
- [Invoiced Revenue]
- [Revenue Target]

Grain:             1 row per month
Expected rows:     12
Card total:        aggregated inside the spec
Series:            keeps the 12 rows
Interaction only:  none
```

## Step 4: choose the archetype by the question

| Question | Use | Avoid |
|---|---|---|
| How much do we have? | KPI card, big number, KPI + comparison, KPI + sparkline | A large chart for one number |
| Are we meeting the target? | 1. Bullet or progress · 2. Status light · 3. Gauge, for one metric with a known range | Gauges to compare categories |
| Who is doing best? | Ranked bar, lollipop, compact leaderboard. **Always sorted** | Unsorted lists |
| How did it evolve? | Sparkline, line, discreet area, slope, indexed trend | Axis and grid in a micro-trend |
| What changed? | Variance card, dumbbell, delta bar, waterfall | Raw volume louder than the difference |
| Where is the problem? | Heatmap, matrix, exception list, small multiples | Color as ornament |
| What is it made of? | Stacked or 100% bar; waffle or donut with few groups | Donut with many slices |

## Step 5: blueprint before code

Describe zones, hierarchy, alignment, grid, color, type, primary and secondary elements, states, behavior when space shrinks, and interaction.

### Design system

- **Grid:** 4 px for fine adjustments, 8 px normal, 16 px between blocks, 24–32 px between zones. Nothing "almost aligned".
- **Type:** Segoe UI, at most 4 levels. Use size and weight before color.

| Level | Content | Example |
|---|---|---|
| 1 | KPI, the largest element | `$13.70M` |
| 2 | Decision information | `94.2%` · `Attention` · `+7.2%` |
| 3 | Labels | `REVENUE` · `TARGET` |
| 4 | Context | `Jan to Dec 2026` |

- **Color, 60 / 30 / 10:** neutral surfaces / secondary elements / accent and status.
- **Status:** good, attention, bad and neutral, from the theme or the official colors in `AGENTS.md`. Never replace an official color for convenience.
- **Status uses at least two channels:** color + text + position, shape or icon.
- **Up is not always good.** For cost or churn, a fall is positive. Confirm the meaning of each KPI.
- **Depth with restraint:** close surface tones, low-contrast borders, a light shadow. Glow only on the active status.
- **Empty space is structure.** Remove redundant borders, obvious labels, repeated units and useless decimals. Keep context, scale, reference and exceptions.
- **Dividers are the last resort:** first try space, alignment or a change of surface.

### When space shrinks

- In this order: reduce secondary details → gaps → secondary text → hide decoration.
- **Always keep** the KPI, the status and minimum context. Never just compress everything.

### States

| State | Show |
|---|---|
| No data | "No data for the current selection" |
| One entity required | "Select a salesperson" |
| Division by zero | A dash or a message, never `Infinity` or `NaN` |
| Missing value | "No data". Missing is **not** zero |

### Aesthetic modes

| Mode | Characteristics | Good for |
|---|---|---|
| **Executive Dark** | Graphite surface, high contrast, single accent, large numbers | Monitoring, sales, operations |
| **Editorial Light** | Light background, a lot of space, strong type, color for exceptions | Finance, management, presentations |
| **Brand Premium** | One primary and one supporting brand color, neutrals dominate, status colors preserved | Corporate reports. Logo only on request |

## Step 6: write the spec

- Complete JSON, ready to paste into Deneb. No fragments or pseudocode, unless only a part was requested.
- Follow [vega-patterns](./references/vega-patterns.md).

## Step 7: check

- **Technical, visual and accessibility:** [checklist](./references/checklist.md).
- **Numbers:** compare with DAX **in the same filter context** as the visual: total, by entity, by period, ranking and variance. Never compare a filtered visual with an unfiltered reference. If it does not match, it is not ready.
- **Production:** Desktop, Service when possible, resizing, filters, selection, tooltip, locale, blank, zero, period with no data, light and dark. Say what was not tested.

## Special requests

- **"Improve this visual":** do not rewrite immediately. Assess hierarchy, legibility, composition, color, type, density, interaction and technical robustness. Choose **at most 5** priority problems, keep what works, propose, and only then write the spec.
- **"Make it like this reference":** identify structure, hierarchy, spacing and behavior, and adapt them to the real model. Recreate the principle, not the fixed sizes. Do not invent data the model does not have.
- **"Make it premium":** strengthen hierarchy, reduce noise, align, improve contrast, add **one** useful layer of context, review color, states and responsiveness. Premium never means adding elements indiscriminately.
- **A description in words:** before the JSON, return objective, fields, grain, archetype, layout, interaction and risks.

## Never deliver

- Decorative 3D, rainbow colors, heavy shadows, glow or borders on everything, tiny text.
- Several gauges side by side to compare categories.
- A percentage calculated as an average when it should be a ratio of totals.
- A ranking that becomes #1 when one person is selected.
- Months in alphabetical order, or a big number taken from the last row.
- Fields that do not exist, or a typed value in place of a measure.
- An embedded white background when the visual should be transparent.
- Interaction with no visual feedback.

## Gate: how to deliver

1. **Intention:** the question answered, in one sentence.
2. **Fields** to put in Values, and the expected grain.
3. **Blueprint** and where each field appears. For a new visual, get it approved before the JSON.
4. **Complete Vega JSON.**
5. **Deneb configuration:** provider, background, relevant settings, interactivity.
6. **Validation:** DAX query and comparison table.
7. **Checklist** items that matter here, and what was not tested.
