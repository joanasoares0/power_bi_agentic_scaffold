# Report patterns

Design choices that come up on almost every page. The [report rules](./report-rules.md) and `CONVENTIONS.md` win. The technical how-to is in Microsoft's `powerbi-report-cli`.

## One page, one decision

| The page is for | Give priority to |
|---|---|
| Summary | Few KPIs and one trend. Detail goes to drill-through |
| Monitoring | Exceptions first, sorted by severity |
| Exploring | Filters always in the same place, next to the main chart |
| Comparing | The same scale on every chart, and the variance written out |
| Telling a story | One chart with notes, and a title that states the finding |

- The main result goes top left. The same header and navigation on every page.

## KPIs

- A number alone says little. Show the **reference**, the **gap** (value and %) and the **trend**.
- Say what the reference is: "Budget", "Last year". "Target" alone is ambiguous.
- Color the gap, not the number.
- Units: the largest one that leaves at least one whole digit. One decimal with one digit (3.8M), none with two or more (35M).
- The name appears once: in the title or in the label, not in both.

## Tables and matrices

- **Table** for a flat list, **matrix** when the categories have levels (City → Store). A table that repeats the same value down the rows should be a matrix.
- Sort by the main measure or by the variance, not alphabetically.
- Data bars on the main measure, color scale on the variance, and nothing on the rest.
- Next to another visual, turn off the automatic column width: it can create a horizontal scroll that hides columns.
- Turn off subtotals nobody reads. They also cost queries.

## Tooltip pages

- One or two extra numbers: use the visual's Tooltip field. A page only for a different view of the same point (e.g. the year of that month).
- Something to click is drill-through, not a tooltip.
- One main visual, in the final size: the page does not scale.

## Filters in the pane

- **Lock** a filter the reader should know about ("Region = North"). **Hide** only technical clean-up (excluding tests).
- Never hide a business filter: nobody understands why the number does not match.
- Give the filters business names, and the same name as the matching slicer.
- The pane does not show in reports published to the web.

## Slicers and field parameters

- Where the page only makes sense with one value, force single selection.
- **Field parameters:** no selection means **all**, not none. Use required single selection.
- Conditional formatting and Top N do not follow the chosen field: use a measure that reads the selection.
- For a "Clear filters" button, use a bookmark that only stores data.

## Phone

- Only if the readers use the mobile app. The phone layout does not show in the browser, not even on a phone: test it in the app.
- Choose the 4 to 8 visuals that answer the main question. Do not move everything.

## Order and accessibility

- Set the keyboard order (Selection pane → Tab order) in the reading order. Take decoration out of it.
- Alt text with the message, not the type of chart. Contrast: 4.5:1 for text, 3:1 for large text and controls.
