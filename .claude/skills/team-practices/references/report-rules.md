# Report rules

The team's rules for any report work. The technical how-to is in Microsoft's `powerbi-report-cli`. For KPIs, tables, tooltips, filters and phone, see [report patterns](./report-patterns.md).

- **Approval first:** a new report or page needs an approved spec before building.
- **Filters:** follow decisions K4 and K5 in `CONVENTIONS.md`.
  - **Embedded report: do not use the filter pane.** Keep it hidden, put the filters the reader needs on the page, and check that no hidden filter is active.
  - Otherwise: slicers, filter pane or mixed, as the team decided. If it is still open, ask before the layout.
- **Common filters** defined in `AGENTS.md` are available on every page.
- **Page size and number of visuals:** as in `CONVENTIONS.md`.
- **Colors and fonts** come from the theme (`report-theme`), not from each visual.
- **Native visual first.** Custom visuals only when a native one is not enough and `CONVENTIONS.md` allows it: `html-deneb-visuals` for templates, `dashboard-premium-powerbi` for custom compositions.
- **Ambiguous terms carry a qualifier** in every title (e.g. Invoiced or Received).
- **No business logic in the report.** A missing calculation is a measure, through the catalog (`bus-matrix`).
- **Privacy:** no visual lists people row by row.
- **A measure that does not respond to a filter** on the page (e.g. target by contract) carries a notice.
- **No R or Python visuals:** they stop working in May 2027.
- **Seen, not assumed:** the change is done only after the affected pages were rendered and reviewed. If that was not possible, report it as not run.
