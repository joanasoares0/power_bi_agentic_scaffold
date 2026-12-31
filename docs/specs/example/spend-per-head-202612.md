> **Example.** A finished spec of an invented project, Farol Cinemas. The model does not exist: the results are part of the story. Delete it when you start your project.

# Spend per head

**Status:** Implemented
**Updated:** 2026-12-16

## Goal

Show how much each visitor spends at the bar, because concessions earn more than tickets. Asked for by the managing director, for the Week page.

## Scope

- **Change:** two new measures, Net Concessions (M07) and Spend per Head (M08), and one card on the Week page.
- **Keep unchanged:** Admissions, and every other page.

## Approach

`fact_concessions` is already in the model, related to `Calendar` and `dim_cinema`, and no measure uses it. M07 adds up its Net Amount. M08 divides M07 by Admissions.

The bar tills do not record the film. If someone filters by film, M07 would still return the whole bar and M08 would show a ratio far too high. So M08 returns blank when a film, start hour, ticket type or member is filtered.

## Team rules

- **Applies:** measures in `_Measures` (K2); definition and format from the catalog; `DIVIDE`.
- **Deviations:** None.

## Acceptance checks

- Net Concessions for November 2026 matches the monthly closing of the bar tills: €212,480.35.
- Spend per Head for the same month = that value ÷ Admissions of the month.
- With one film selected, Spend per Head is blank.
- Net Box Office for 2025 is still €6,318,402.17.

## Open questions

- **O1:** Blank or a "not available" text when a film is selected? · Teresa Vidal. **Answered on 2026-12-11:** blank, with a note on the page.

## Change log

- 2026-12-10: first draft.
- 2026-12-11: O1 answered. Approved by Teresa Vidal and Duarte Pinho.
- 2026-12-15: scope of the filter widened. The draft only covered the film. In the test, the start hour gave the same wrong ratio, and so would ticket type and member. Agreed with Duarte Pinho before building it.
- 2026-12-16: implemented. The four acceptance checks passed in `WORKSPACE_DEV`, and `Tests.Run` has two more rows (November total, blank by film). **Not verified:** the card on a phone.
