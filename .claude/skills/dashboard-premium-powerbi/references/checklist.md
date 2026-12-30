# Checklist for a Deneb visual

Report each item as passed, failed or **not tested**.

## Data

- [ ] Real fields, confirmed grain and number of rows
- [ ] Correct aggregation; ratios calculated from the totals
- [ ] Explicit sorting; last period found by its key
- [ ] Blank and zero handled, and different from each other
- [ ] Validated with DAX in the same filter context, and against `AGENTS.md`

## JSON

- [ ] Valid, with the right provider
- [ ] Every `source` and field exists; signal names are unique
- [ ] Tokens in signals, meaningful names, no redundancy

## Design

- [ ] Clear business question; the main KPI dominates
- [ ] Consistent grid, up to 4 type levels, controlled accent
- [ ] Controlled density, justified decoration
- [ ] States: no data, required selection, division by zero

## Responsiveness

- [ ] Uses `width` and `height`; has a compact layout
- [ ] Essential information preserved, with no collision or clipping

## Power BI

- [ ] Reacts to the expected filters
- [ ] Format and locale correct; theme respected
- [ ] Tooltip only if it adds something; cross-filter only if needed, with visible selection
- [ ] No external data, image, font or script
- [ ] Desktop, Service, PDF export and mobile, when relevant

## Accessibility

- [ ] Status does not depend on color alone; red and green are never the only contrast
- [ ] Sufficient contrast, readable text, intuitive reading order
- [ ] `description` in the spec, and alt text on the visual
