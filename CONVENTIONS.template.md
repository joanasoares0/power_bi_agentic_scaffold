# <Project name>: team conventions

> **Template. Delete this block once filled in.**
> - Copy to the repository root as `CONVENTIONS.md`, next to `AGENTS.md`. `AGENTS.md` imports it.
> - Fill in the **Kickoff decisions** at the beginning of the project, before the first table, measure or page.

`AGENTS.md` says what the business means and how to work. This file records **how this team builds**.

- These choices win over any skill.
- **For the AI:** if a decision below is still `<to decide>`, ask before doing work that depends on it. Show the options and what each one implies. Never choose on your own. Work that does not depend on it can go ahead.
- On an existing model or report, what is already there wins, until the team decides to migrate.
- Changing a decision later is a change request: list what is affected before touching anything.

## Kickoff decisions

| ID | Question | Decision | Decided by, date |
|---|---|---|---|
| **K1** | Will this project be linked to Fabric IQ? | `<to decide>` yes / no | |
| **K2** | Where do measures live? | Follows from K1 (see below) | |
| **K3** | How are tables named? | `<to decide>` A / B | |
| **K4** | Will the reports be embedded? | `<to decide>` yes / no | |
| **K5** | Slicers or filter pane? | If K4 is yes: A. If not: `<to decide>` A / B / C | |

### K1 and K2: Fabric IQ and where measures live

| K1: linked to Fabric IQ? | K2: measures live in |
|---|---|
| **Yes** | The tables they describe. **No `_Measures` table** |
| **No** | A dedicated `_Measures` table |

- **Why it depends on Fabric IQ:** an ontology generated from a semantic model turns its tables into business entities. `_Measures` is not a business entity. The measures become metrics of the entity whose table they are in.
- **Why `_Measures` otherwise:** all measures in one place, at the top of the field list, organized by folder.
- If the answer changes from no to yes, move the measures to their tables and remove `_Measures` **before** generating the ontology.
- Fabric IQ ontology is in preview: check the current [requirements](https://learn.microsoft.com/fabric/iq/ontology/how-to-generate-from-semantic-models).

### K3: table names

| Option | Example | In favor | Against |
|---|---|---|---|
| **A. With prefix** | `fact_sales`, `dim_store` | The role of each table is obvious to whoever builds the model; facts and dimensions stay grouped in the list | Technical names visible to business users, Copilot and, if K1 is yes, as entity names |
| **B. Business names** | `Sales`, `Store` | Reads naturally for self-service, Copilot and Fabric IQ | The role of the table is only visible in the diagram or the description |

- **In both:** one pattern for the whole model, and the grain in the description of every fact.
- **In B:** facts in the plural, dimensions in the singular.
- The skills use option A in their examples. Replace the names if the decision is B.

### K4 and K5: embedding, slicers or filter pane

| K4: will the report be embedded (in an app, portal or website)? | K5: options |
|---|---|
| **Yes** | **A only.** Do not use the filter pane |
| **No** | A, B or C: the team decides |

| Option | In favor | Against |
|---|---|---|
| **A. Slicers on the page** | Visible and easy for any reader; the current selection is always in view | Take up space and add visuals to the page; with many, too much choice |
| **B. Filter pane**, with at most one slicer | Leaves the page for the data; handles many filters; same place on every page | Easy to miss, especially if collapsed; readers need to know it exists |
| **C. Mixed** | The 1–3 most used filters as slicers, the rest in the pane | Two places to look for filters |

**What Microsoft's report skill (`powerbi-report-cli`) recommends, and why:**

- **1 to 3 slicers:** fine, in line with the page title. The charts keep the full width.
- **5 or more slicers:** they take up space and overwhelm the reader with choices. Keep the 2–3 key ones visible and move the rest to the filter pane or a collapsible panel.
- **Filter pane:** suits analysts and power users. Hide it for executives.

This is a recommendation, not a rule. **The team decides**, and records the decision in the table above. The only fixed rule is no filter pane in embedded reports.

- **Questions that help to decide:** who reads it (executives, managers, analysts)? How many filters? Do they already use the pane? Is there room on the page?
- **Embedded with many filters:** use a collapsible panel of slicers (opened by a button and bookmarks), or let the application pass the filters.
- **If only some reports are embedded,** record the decision per report.
- **In every option:** the common filters are available on every page, the active filters are visible, and long lists have search.

## Other conventions

Defaults, to be changed as needed.

### Model

| Topic | Convention |
|---|---|
| **Measure variants** | <`Revenue (LY)`, `Revenue (YTD)`, `Margin (%)`>. One pattern for the whole model |
| **Secondary dates** | Inactive relationship + `USERELATIONSHIP` <or a second active date dimension> |
| **Language** | <of names, descriptions and documentation> |
| **Copilot and data agents** | <not used / used, by whom>. If used: `ai-readiness.md` in `data-modeling` |
| **Formats** | <currency, dates, percentages, fiscal year label> |

### Report

| Topic | Convention |
|---|---|
| **Theme** | <path of the theme file> |
| **Page size** | <1920 × 1080 / 1280 × 720> |
| **Visuals per page** | Target 12, limit 20 |
| **Custom visuals** | <none / only certified / list: Deneb, HTML Content>. Confirm with the administrator and in embedded reports |
| **Visual style** | <Light and quiet / Dark screen / Brand> |

### Way of working

| Topic | Convention |
|---|---|
| **Editing files with Desktop open** | No: close Desktop first <or: save, edit, reload, confirm> |
| **Branches and commits** | Messages: `<to decide>` option A (by project part) / B (Conventional Commits: `feat`, `fix`...) of `.github/commit_template.md`. Branches: <pattern of names> |
| **Development workspace** | <name>. May be overwritten without asking: <yes / no> |
| **MCP server** | <local (default) / remote / none>, as explained in `docs/mcp-setup.md`. Exceptions: <e.g. who works on a Mac> |
| **CI/CD** | <option 1, 2, 3 or 4 of "CI/CD options" in `README.md`, a combination, or manual publishing>. Tool: <deployment pipelines / Git integration / `fabric-cicd` / Fabric APIs>. Values per environment: <deployment rules / `src/parameter.yml` / variable library / none> |
| **Guardrails** | <hooks and permission rules turned on, from `.claude/hooks/README.md`, or "None"> |
| **BPA rules** | <which rules block a merge and which only warn; rules in `scripts/bpa/` changed or disabled, and why> |
| **Who approves** | Definitions: <name> · Design: <name> · Pull requests: <name> |

### Team-specific rules

- <Any rule that only makes sense in this team, one per line>

## Change log

- <YYYY-MM-DD>: <decision changed, reason and who decided>
