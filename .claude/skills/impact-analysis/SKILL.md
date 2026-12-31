---
name: impact-analysis
description: Shows everything that depends on a table, column, measure or model before it is renamed, deleted, moved or changes type, in the model, in the reports of the repository and in the reports published in other workspaces. Then guides the rename in the right order. Use before a breaking change, or when the request mentions rename, delete, remove, unused columns or measures, "who uses this", dependencies, lineage or impact. Read-only until the plan is approved.
---

# Impact analysis

Renaming or deleting gives no error in the model and breaks a report in another workspace. This skill finds **who uses it** first.

- **Read-only** until the person approves the plan.
- "I found nothing" is not "nobody uses it". Always say **where you looked and where you could not look**.

> Names such as `fact_sales` or `Invoiced Revenue` are **examples**.

## Step 1: the model

Search the exact name in every file of `*.SemanticModel/`, or through MCP (read-only):

- [ ] Measures, calculated columns and calculated tables
- [ ] Calculation items and dynamic format strings
- [ ] DAX functions (`functions.tmdl`)
- [ ] Relationships, sort-by columns, hierarchies
- [ ] Roles (row-level and object-level security)
- [ ] Field parameters, perspectives, translations
- [ ] Power Query: later steps and other queries that use the column

- A column can be used **without its table name** in DAX. Search for `[Name]` too, and separate columns from measures with the same name.
- Follow the chain: a measure that uses this one, and the measures that use that one.

## Step 2: the reports in the repository

Search in `*.Report/definition/`:

- [ ] Visuals: fields, filters, sorting, conditional formatting, dynamic titles
- [ ] Page and report filters
- [ ] Bookmarks, which keep their own copy of the filters
- [ ] Drill-through and tooltip pages
- [ ] Measures created in the report (`reportExtensions.json`)

**Places a rename usually leaves behind**, because the name is inside a text:

| Where | What to look for |
|---|---|
| Sparklines in tables and matrices | `SparklineData(...)` in the `visual.json` |
| Deneb specs | Field names inside the JSON of the visual. Deneb replaces some characters with `_` |
| `cultures/*.tmdl` | Synonyms and translations |
| `DAXQueries/` and `TMDLScripts/`, inside the model folder | Saved queries and scripts |
| Measures that return HTML or SVG | Names written as text in titles |
| `context/silver/measure-catalog.csv`, `AGENTS.md`, `docs/`, `scripts/tests/` | The project's own documentation and tests |

## Step 3: outside the repository

Other reports may use the published model. Ask whether it is published and who uses it.

If the team has the Fabric CLI (`fab`) and the person agrees, list the reports that use the model, in every workspace they can see. These calls only read:

```bash
fab get "<Workspace>.Workspace/<Model>.SemanticModel" -q "id"
fab api -A powerbi "groups"
fab api -A powerbi "groups/<workspace id>/reports"
```

- Keep the reports whose `datasetId` is the id of the model. Repeat for each workspace.
- Without the CLI: in the Service, open the model and use **View lineage** or **Impact analysis**.

**This list never shows everything.** Ask the person about:

- workspaces they have no access to;
- Excel files connected to the model;
- composite models built on top of this one;
- paginated reports, notebooks, data agents and other tools.

An administrator can get a complete list with the [scanner API](https://learn.microsoft.com/rest/api/power-bi/admin/workspace-info-post-workspace-info).

## Step 4: present and wait

1. **Summary:** safe, breaks something, or cannot be confirmed.
2. **The table:**

   | Where | Object | How it is used | What happens | Fix |
   |---|---|---|---|---|

3. **Not checked:** which places, and why.
4. **Recommendation.** When something outside the repository depends on it, prefer one of these to an immediate rename:
   - keep the old measure for a while, hidden, pointing to the new one, with an end date in its description. `model-audit` flags it (DAX15): record the exception;
   - tell the owners first, and agree on a date.

**Never delete** something only because this search found no use: ask the owner. Low use is not a reason either: a yearly report has no views for eleven months.

## Step 5: apply, in this order

Only after approval, on a branch, with a baseline ([testing rules](../team-practices/references/testing-and-delivery-rules.md)) and following [changing-a-model](../data-modeling/references/changing-a-model.md):

1. **Catalog**, if it is a measure or a calculated column (`bus-matrix`).
2. **Model:** the object, then everything from Step 1. Keep the `lineageTag`.
3. **Reports** in the repository: everything from Step 2.
4. **Search for the old name again**, in the whole repository. What is left must be on purpose.
5. **Test:** repeat the baseline and open every affected page.
6. **Publish the model and the reports together.** One without the other leaves broken visuals.
