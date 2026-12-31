---
name: dashboard-premium-powerbi
description: Designs and builds one-off Power BI visuals in Deneb with Vega, for when a page needs a visual made for its question. Covers a KPI with target and trend, a card for a store or person, a status panel, a ranking, layouts that adapt to their size, theme colors, tooltips, cross-filtering, accessibility and checking the numbers with DAX. Use to create, improve or debug a custom Deneb visual, to rebuild a design from an image, or when someone asks to make a visual "premium" or "executive". Needs a finished semantic model. For simple HTML, SVG or Deneb templates, use html-deneb-visuals.
---

# Custom visuals in Deneb with Vega

For the one or two visuals of a report that deserve to be designed. Each one is code that someone will have to maintain, so it has to earn its place.

**It is good when** the reader understands it without help, the numbers match the model, and it survives a small space, a blank value and a filter nobody expected.

> Field and measure names are **examples**. `AGENTS.md` has the definitions and limits, and `CONVENTIONS.md` what the team allows.

| Read | When |
|---|---|
| [components](./references/components.md) | To choose the parts of the visual |
| [vega-patterns](./references/vega-patterns.md) | Before writing or debugging Vega |
| [vega-starter.json](./references/vega-starter.json) | To start from something that works |
| [checklist](./references/checklist.md) | Before showing it to anyone |

## 1. Refuse it, if you can

Ask, in this order, and stop at the first yes:

1. Does a native visual with the theme answer the question?
2. Does a template of `html-deneb-visuals` do it?
3. Are custom visuals forbidden in `CONVENTIONS.md`?
4. Is a measure missing, or not yet confirmed? Then it is too early. A good design makes a wrong number more convincing.

Use **Vega**. Vega-Lite is enough for a simple chart, and those are in the templates.

## 2. Write the brief

Half a page, before any code. Ask what you cannot find.

```text
Question     Are we reaching the revenue target, and which months explain it?
Reader       Managing director, on a laptop, once a week
Size         About 560 × 200. It may be reduced to 300 wide
Fields       Month, Month Order, Actual, Target
One row is   1 month. At most 12
Total        Sum of the months (revenue can be added up)
Good / bad   From 100% / below 90%, as in AGENTS.md
A click      Does nothing
```

"One row is" and "Total" prevent most mistakes. **If the total cannot be added up** (distinct customers, percentages, averages), it has to arrive as its own measure.

## 3. Choose the shape

| The question | A good start | Not this |
|---|---|---|
| How much? | One large number, with something to compare it with | A chart with one bar |
| Did we reach it? | Number, bar up to the target and a word | A speedometer |
| Which ones are behind? | Bars from the largest shortfall to the smallest | One gauge for each |
| Who is first? | Sorted bars, with the names next to them | Alphabetical order |
| Since when? | Line or columns by month | Two numbers and an arrow |
| What explains the change? | Waterfall, or the differences sorted | Two pies |
| Where is the exception? | A table with only that cell in color | A table with every cell in color |

## 4. Draw it in words, and get it approved

Say what is where, what is largest, and what happens in each situation:

| Situation | The reader sees |
|---|---|
| Nothing for this filter | A sentence that says it |
| It needs one store, and there are several | "Choose a store" |
| No target | The value, and "No target". No color |
| Half of the width | What disappears first, and what never does |

**Three levels are enough:** the answer, the reason, the details. Give each one its size, and use the same margin everywhere. If two things look equally important, decide again.

**Style** is a row in `CONVENTIONS.md`, "Visual style":

| Style | Looks like | For |
|---|---|---|
| **Light and quiet** (default) | White, thin lines, color only in the data | Reading at a desk, printing |
| **Dark screen** | Dark background, light text, few and large elements | A screen on the wall |
| **Brand** | Light and quiet, with the brand color in the data | Reports that leave the company |

Colors come from the theme. A status color never decorates.

## 5. Build it

- Start from [vega-starter.json](./references/vega-starter.json), and change one thing at a time.
  - Replace `<KPI>`, the title, with the name of the KPI.
  - It needs the fields `Month`, `Month Order`, `Actual` and `Target`, and Deneb 2.0.
  - The total compares only the months with data. The target of an **open** month must already be the part up to today, or the status will be too low.
- Deliver the **complete** specification. A fragment makes someone else find where it goes.
- If a feature of Deneb is not in its documentation, do not count on it.

## 6. Prove the numbers

Run the query in DAX **with the same filters** as the visual, and compare: the total, one row, the last month, and the case with the fewest data. A visual with a filter never matches a query without it, and that proves nothing.

## When the request is...

- **"Make it premium."** Usually it means *remove*. Take out borders, repeated labels and extra colors, align what is left, make the answer larger. Then see if anything is missing.
- **"Improve this one."** Name the few problems that hurt reading, the worst first, and what you will not touch. Agree, and then change it.
- **"Like this image."** Take its order and proportions. The data, the names and the limits are those of the project. If the image shows something the model does not have, say it.

## Gate: how to deliver

**Before the code:** the brief and the description in words, approved.

**After:**

1. The complete JSON, with the provider and the settings to turn on in Deneb.
2. The fields for the visual, with their exact names, and what one row is.
3. **Value | In the visual | In DAX | Filters | Match?**
4. The [checklist](./references/checklist.md): passed, failed or not tested.
