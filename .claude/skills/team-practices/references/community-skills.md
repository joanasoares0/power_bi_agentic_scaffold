# Optional community skills

[power-bi-agentic-development](https://github.com/data-goblin/power-bi-agentic-development), by Kurt Buhler (data-goblin), is a set of plugins for Power BI and Fabric. The ideas most useful to this scaffold are already in its skills, in our own words. This page is about what is worth **installing** in addition.

- **Nothing here is needed** to use the scaffold.
- `AGENTS.md`, `CONVENTIONS.md` and the team's skills win whenever they disagree.
- **License GPL-3.0:** install the plugins, do not copy their files into the project. Copying brings the obligations of that license with it.

## When it is worth it

| The team needs | Plugin | Requires |
|---|---|---|
| Tabular Editor from the command line, BPA rules, C# scripts | `tabular-editor` | Tabular Editor CLI (`te`) |
| Create and edit reports from the command line | `reports` | `pbir-cli` |
| Trace queries in an open Desktop | `pbi-desktop` | Windows, or a Windows virtual machine |
| Paginated reports (`.rdl`) | `paginated-reports` | – |
| Capacity use, audit of the tenant settings | `fabric-admin` | Fabric administrator |
| Query OneLake with DuckDB, run Spark | `etl` | Fabric capacity |
| Develop a packaged visual (`.pbiviz`) | `custom-visuals` | Node.js |

## Where it overlaps

| Plugin | Overlaps with | If you install it |
|---|---|---|
| `reports`, `pbip` | `powerbi-report-cli` (Microsoft) | Choose **one** way of editing reports and record it in `CONVENTIONS.md`. These plugins do not allow editing the report JSON by hand |
| `semantic-models` | `data-modeling`, `dax-measures`, `dax-performance`, `impact-analysis` | It skips the catalog and the approval steps, and its naming rules reject `fact_` and `dim_` (decision K3) |
| `fabric-cli` | `fabric-cli-core`, `fabric-cli-powerbi` (Microsoft) | Choose one |

- Some plugins bring **hooks**, which run on your computer after each edit. Read them before installing.

## Install

In Claude Code:

```bash
claude plugin marketplace add data-goblin/power-bi-agentic-development
claude plugin install tabular-editor@power-bi-agentic-development
```

- List checked on 2026-12-31. It changes often: confirm in the repository.
