---
name: bus-matrix
description: Builds and updates the bus matrix and the measure catalog of a Power BI project (the "metrics base", a CSV for Git plus a formatted Excel for the business to read) from AGENTS.md, the meeting minutes and the semantic model. For each measure it records business definition, calculation, tables, columns, grain, valid dimensions, format, report page and status. Use before creating DAX measures, or when the request mentions bus matrix, measure catalog, metrics dictionary, metrics base, KPIs or traceability.
---

# Bus matrix and measure catalog

Before writing any DAX, every measure must be **defined, approved and tied to a business question**. This skill generates three files in `context/silver/`:

| File | What it is | Who it is for |
|---|---|---|
| `bus-matrix.md` | Business processes × dimensions, with the grain of each process | Model overview: what crosses with what |
| `measure-catalog.csv` | One row per measure, with everything needed to build and check it | The "metrics base": the **source of truth**, versioned in Git and feeding the DAX step |
| `measure-catalog.xlsx` | The same catalog formatted for reading, generated from the CSV | The business (executives, managers): read, review and approve |

- The CSV is the source of truth for the same reason PBIP replaces PBIX: **text has a diff in Git**.
- The `.xlsx` is only the reading version for the business:
  - **Never edit the `.xlsx` by hand.**
  - Never write content in it that is not in the CSV.
  - Always regenerate it with `generate_excel.py` after every change to the CSV or to `bus-matrix.md`.

> Table, column and measure names in this skill (`fact_sales`, `dim_store`, `Invoiced Revenue`...) are **examples**. Always replace them with the real names from the project's model and `AGENTS.md`.

## Sources, in this order

1. `AGENTS.md`: approved definitions, the report pages and the acceptance criterion.
2. The minutes in `context/silver/`: the detail, and who asked for what.
3. The model in `*.SemanticModel/definition/`: the **real** names of tables, columns and relationships.
4. If `measure-catalog.csv` already exists, read it first. You will **update** it, not recreate it.

- **Never invent a definition.** If a measure has no rule in the sources, it enters the catalog with `Status = Pending` and goes to the "I need your confirmation" list.

## Step 1: business processes and grain

- A business process is an event the company measures.
- For each one, state the fact table, the grain and the date that positions it in time.

Example:

| Process | Fact | Grain | Date |
|---|---|---|---|
| Sales | `fact_sales` | 1 line item of an order | Order Date (active) |
| Cash receipt | `fact_sales` + `dim_contract[Payment Term (days)]` | 1 line item | Order Date + term (calculated in the measure) |
| Delivery | `fact_sales` | 1 deliverable item (no fees, no cancelled items) | Delivery Date (inactive, `USERELATIONSHIP`) |
| Target | `fact_target` | 1 month × store | Month (day 1) |
| Customer registration | `dim_customer` | 1 customer | Registration Date (no relationship, filtered in the measure) |

- If a process shows up that is not in the approved sources, include it and mark it for confirmation.

## Step 2: the bus matrix

- Rows = processes. Columns = model dimensions.
- **X** = the process can be sliced by that dimension.
- **—** = it cannot, and the reason goes in the notes.

```markdown
| Process | Grain | Calendar | Store | Customer | Contract | Product | Salesperson |
|---|---|---|---|---|---|---|---|
| Sales | Item | X | X | X | X | X | X |
| Target | Month × store | X (month/year) | X | — | — | — | — |
```

Rules the bus matrix has to make visible:

- **Facts with a coarser grain** (e.g. a target by month × store) only cross with the dimensions in their grain, at that level (month and year, never day).
- **Ambiguous dimensions:** state which key gives the right answer (e.g. the store is where the sale happened, `fact_sales[Store ID]`; the salesperson's home store does not lead to the store).
- **Secondary dates:** state which processes use an inactive relationship (e.g. delivery uses the delivery date).
- **Conformed dimensions** (e.g. Calendar, Store) are the ones that connect different processes. They are what makes comparing actual with target possible.

Below the matrix, list the notes: every **—** and every exception, with the reason.

### Structure of `bus-matrix.md`

The Excel script reads the table in the section numbered `## 2.`, so keep this structure:

1. `## 1. Business processes and grain`
2. `## 2. The matrix`
3. `## 3. Notes and exceptions`
4. `## 4. Traceability` (page → measures, measure → page, definition → measures)

## Step 3: the measures

- Start with the **base measures** (they sum or count straight from the fact), then the **derived measures** (they use other measures).
- Use the names from the `AGENTS.md` glossary, with no abbreviations.

To find the measures, go through:

1. Every approved definition in `AGENTS.md`.
2. Every report page: each number shown on a page needs a measure.
3. The requested comparisons: vs previous month (up to the same day), vs previous year, like-for-like growth, % of target.

- Attributes that depend on the row (e.g. age band on the transaction date, business days until delivery) also go in, with `Type = Calculated column`.

## Step 4: the measure catalog

One row per measure or calculated column, with these columns, in this order:

| Column | What goes in | Example |
|---|---|---|
| `ID` | Fixed code, never reused | `M05` |
| `Measure` | Exact name that goes into the model | `Received Revenue` |
| `Type` | Base measure · Derived measure · Time intelligence · Calculated column · Presentation (color, status or HTML, with no business rule) | `Base measure` |
| `Process` | Row of the bus matrix | `Cash receipt` |
| `Folder` | Display folder in the model | `Revenue` |
| `Business Definition` | One sentence, in the business's own words | `The money that reaches the bank, on the date expected by the contract term` |
| `Calculation` | In words, step by step | `Sum of Amount, positioned on order date + contract payment term` |
| `DAX (draft)` | Sketch of the formula. Not the final version | `SUMX(...)` |
| `Fact Table` | Where the number comes from | `fact_sales` |
| `Columns Used` | `Table[Column]`, comma-separated | `fact_sales[Amount], fact_sales[Order Date], dim_contract[Payment Term (days)]` |
| `Measures Used` | Dependencies (for derived measures) | |
| `Grain` | The lowest level at which the measure makes sense | `Day` |
| `Valid Dimensions` | What it can be sliced by | `Calendar, Store, Contract, Product` |
| `Invalid Dimensions` | What it can **not** be sliced by, and why | |
| `Additivity` | Additive · Semi-additive · Non-additive | `Additive` |
| `Date Relationship` | Which date, and whether it uses an inactive relationship | `Calculated in the measure (order + term)` |
| `Filters and Exceptions` | What is in and what is out | `Contract forecast, not actual settlement` |
| `Format` | Format string | `#,0.00` |
| `Business Question` | The question it answers | `How much cash comes in over the next months?` |
| `Page` | Report page | `Finance` |
| `Owner` | Who decides the definition | `CFO` |
| `Source` | Where the rule came from | `Minutes YYYY-MM-DD` |
| `Reference Value` | Number to check against, when there is one | |
| `Status` | Pending · Approved · Created · Validated | `Approved` |
| `Notes` | Anything that did not fit above | |

Filling rules:

- **Columns Used** only with columns that exist in the model. If the column does not exist yet (e.g. a date-only column before modeling), write it anyway and flag it in `Notes`: `to be created`.
- **DAX (draft)** follows the standards in the `dax-measures` skill (`references/dax-standards.md`).
- **Look for duplicates** before adding a row: the same calculation under another name is a question for the business, not a new measure.
- **Variants with a single naming pattern** (e.g. always `Revenue (LY)`, never also `Revenue Last Year`), according to `CONVENTIONS.md`.
- **Ambiguous terms always carry a qualifier.** A measure with "revenue" always says which one (e.g. Invoiced or Received).
- **Non-additive measures** (averages, percentages, distinct counts): say in `Notes` that the total is not the sum of the rows.
- **Reference Value:** only numbers approved in the sources. Do not invent others: they come in at the validation step.
- **Personal data never appears in the catalog.** Only the rule.

### The life of a measure (`Status`)

| Status | Means | Who sets it |
|---|---|---|
| `Pending` | The definition is missing, not approved, or in review after a change | `bus-matrix`, when the row is added or its definition changes |
| `Approved` | The business approved the definition. Not in the model yet, or in the model with an older definition | `bus-matrix`, after approval |
| `Created` | It exists in the model with this definition | `dax-measures`, after creating it |
| `Validated` | Its numbers were compared with an independent source, and a person confirmed them | `dax-measures`, after that confirmation |

- **The definition or the calculation changes:** the row goes back to `Pending`, and to `Approved` once approved. The measure in the model is then updated.
- **If that measure is already in the model,** add to `Notes`: `In review since YYYY-MM-DD: <what changed>`. Remove it on approval. `model-audit` uses it to tell a measure in review from one created without approval.
- Every change of status regenerates the Excel.

## CSV format

- Separator `;` and **UTF-8 with BOM** encoding, so that Excel opens the right columns and accented characters in locales with a decimal comma. In locales with a decimal point, `,` may be used instead (pass `--delimiter ","` to the script).
- Every text field in double quotes. Quotes inside a field are doubled (`""Services""`).
- Draft DAX in English, with a comma as argument separator.
- Sorted by `ID`.

## The Excel for the business

After saving the CSV and `bus-matrix.md`, generate the Excel. At the repository root:

```bash
python .claude/skills/bus-matrix/generate_excel.py --project "<Project name>" --source "<Approved minutes, date and owners>"
```

- Requires `openpyxl` (included in `scripts/requirements.txt`).
- Optional arguments: `--folder` (default `context/silver`) and `--delimiter` (default `;`).

The script reads `measure-catalog.csv` and section `## 2.` of `bus-matrix.md`, and writes `measure-catalog.xlsx` with five sheets:

| Sheet | What it shows |
|---|---|
| `Read me` | What the catalog is, the source of the rules, the generation date, the "do not edit" warning and the count by status |
| `Measures` | The business view, with no DAX or column names: ID, Measure, Page, Business Definition, Business Question, Calculation, Filters and Exceptions, Owner, Status, Reference Value, Notes |
| `Open items` | `Pending` measures and those that depend on a column or object to be created: this is the approval agenda with the business |
| `Bus matrix` | The process × dimension matrix (X in green, — in grey) |
| `Technical detail` | All 25 CSV columns, including the DAX draft, for the BI team |

Fixed formatting:

- Arial, blue header with filter, frozen panes, wrapped text.
- Colored status: Pending yellow, Approved green, Created blue, Validated dark green.
- Landscape printing, fitted to page width.

Rules:

- **If the CSV or the bus matrix changes, regenerate the Excel** in the same step. CSV and Excel are never out of sync in a commit.
- If the script fails (empty CSV, renamed column), fix the CSV. Do not work around it by writing the Excel some other way.
- Changing the Excel layout means changing `generate_excel.py`, not the generated file.
- Business comments that arrive through the Excel go back into the CSV, through the BI team.

## Step 5: traceability

Before delivering, check in every direction:

- **Page → measure:** does every report page have the measures it needs?
- **Measure → page:** does every measure appear on some page? A measure with no page is either a question for the business or a leftover.
- **Definition → measure:** did every definition in `AGENTS.md` become at least one measure?

## Gate: how to deliver

1. Generate or update `context/silver/bus-matrix.md` and `context/silver/measure-catalog.csv`, then run `generate_excel.py` to generate `context/silver/measure-catalog.xlsx`. Check the script output: the number of measures must match the CSV rows.
2. In the chat, show a summary: the bus matrix and a short table **ID | Measure | Definition | Page | Status**.
3. List **"I need your confirmation"**: every `Pending` measure, every ambiguous definition and every column that does not exist in the model yet.
4. When updating an existing catalog, list what changed: new measures, changed definitions and removed measures. **A changed definition of a measure already created is a change request**: say which DAX measures need to be redone.
5. Only after approval, change `Status` to `Approved` in the CSV and regenerate the Excel. The DAX step only builds approved measures.
6. Suggest the commit, for example: `:brain: knowledge: add bus matrix and measure catalog`.
