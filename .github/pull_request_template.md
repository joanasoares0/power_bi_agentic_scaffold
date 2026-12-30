<!---
Title: say what changes for the business or the model. Examples:
* "Feature: Average Ticket measure and Finance page"
* "Fix: Received Revenue ignores the payment term"
* "Update: calendar extended to 2027"

Remove the sections that do not apply. Never paste secrets or personal data, including in screenshots.
-->

## Summary
<!--- What changes and why, in one to three sentences. -->

- **Spec:** <!--- link to docs/specs/..., or "None: trivial change" -->
- **Issue:** <!--- link, or "None" -->

## What changed
<!--- List the objects by name, and mark each one as new, changed, renamed or deleted. -->

- **Semantic model:** <!--- tables, columns, relationships, measures, roles, Power Query -->
- **Report:** <!--- pages, visuals, filters, theme -->
- **Other:** <!--- scripts, workflows, parameter.yml, documentation -->

## Impact on what already exists
<!---
Which measures and reports use what changed? Do any published numbers change? By how much, and who approved it?
Renamed or deleted objects break the reports that use them: list those reports.
-->

- **Row-level security:** <!--- unchanged, or what changed and which roles were tested -->

## Validation
<!--- State each check as passed, failed, not run or not applicable. Aggregated values only. -->

| Check | Result | Notes |
| --- | --- | --- |
| Best Practice Analyzer (`scripts/bpa/bpa.ps1`) | | |
| Acceptance criterion in `AGENTS.md` | | |
| Data tests (`Tests.Run`), if the project uses them | | |
| Refresh | | |
| Affected pages opened and reviewed | | |

| Measure | Filter | Expected (source) | Obtained |
| --- | --- | --- | --- |
| | | | |

## Screenshots
<!--- Before and after of each page that changed. -->

| Before | After |
| --- | --- |
| | |

## Deployment
<!---
Anything needed before or after the merge: full refresh, new parameter or value in src/parameter.yml,
data source credentials, gateway, role members, order of deployment.
-->

## Open questions
<!--- Or "None". -->

## Use of AI
<!--- What was done with AI, and what a person checked. Or "Not used". -->

## Checklist

- [ ] The pull request covers one piece of work, and matches the spec.
- [ ] New or changed measures follow the approved definitions in `AGENTS.md`, and the measure catalog is up to date.
- [ ] New visible tables, columns and measures have a description and a format.
- [ ] Documentation in `docs/project/` is up to date.
- [ ] No secrets, personal data or local files (`.pbi/cache.abf`, `.pbi/localSettings.json`) are included.
