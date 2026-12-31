> **Example.** See the [note in the index](README.md). Generated on 2027-01-08, from commit `4e1f0ac`.

# cinema-performance

Opened every Monday by management, at the monthly closing by finance, and before Wednesday by operations, when the programme of the next film week is decided.

- **Folder:** `src/cinema-performance.Report`
- **Model:** [cinema](cinema.semantic-model.md)
- **Theme:** `FarolTheme.json`

## Pages at a glance

| Page | For | Question it answers |
|---|---|---|
| Week | Managing director | Are we doing well this week? |
| Cinemas | Finance director | How did each cinema do this month, against the budget and last year? |
| Programme | Head of operations | Which films and which hours fill the rooms? |

## Week

*No image: the report could not be rendered when this was generated.*

Read the four cards first. Each one compares with the previous film week and with the same week of last year, up to the same weekday. The line below shows whether this week is an exception or a trend.

| Visual | Shows | By |
|---|---|---|
| 4 cards | Admissions, Net Box Office, Occupancy, Spend per Head | – |
| Line: "Admissions in the last 13 film weeks" | Admissions, and the same week of last year | Film Week |
| Bar: "Net Box Office by cinema" | Net Box Office | Cinema |

- **Filters:** cinema and dates, as slicers. Opens on the current film week.
- **Goes to:** Cinemas, from the bar of a cinema (drill-through).

## Cinemas

*No image: see Week.*

Start with same-cinema growth, and only then look at the total: the difference between them is Aveiro, opened on 2026-04-17.

| Visual | Shows | By |
|---|---|---|
| 2 cards | Same-cinema growth, total growth | – |
| Matrix: "Month by cinema" | Admissions, Net Box Office, % of budget, Net Concessions | Cinema |

- **Filters:** cinema and dates. Opens on the last closed month.
- **Missing:** Average Ticket Price (M06), until its definition is approved.
- The % of budget is blank in an open month, and a note on the page says why.

## Programme

*No image: see Week.*

| Visual | Shows | By |
|---|---|---|
| Heat map: "When the rooms fill" | Occupancy | Weekday, Start Hour |
| Table: "Films this week" | Admissions, Tickets Sold, Seats Offered, Occupancy | Film → Version |

- **Filters:** cinema and dates.
- Spend per Head is not here on purpose: it does not exist by film.

## Everywhere in the report

- The cinema and date slicers keep their selection from page to page.
- Cinema managers see the same pages, with their own cinema only.

## What was checked

| Check | Result | Date and environment |
|---|---|---|
| Every field used exists in the model | Passed | 2027-01-08, files |
| Pages opened by the three readers | Passed | 2027-01-08, `WORKSPACE_DEV` |
| Keyboard and screen reader | Not run | – |
