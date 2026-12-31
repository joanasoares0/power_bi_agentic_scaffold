---
name: bus-matrix
description: Defines the metrics of a Power BI project before any DAX exists. Keeps the bus matrix (which business process can be analyzed by which dimension) and the measure catalog, one row per measure with its definition, owner, source, valid dimensions and approval status, plus an Excel copy for the business to review. Use to define or change a metric or KPI, to build a bus matrix, measure catalog or metrics dictionary, to approve definitions, or to trace a number on a page back to who decided it.
---

# Bus matrix and measure catalog

A measure is cheap to write and expensive to disagree about. This skill settles the disagreement first: what the number means, who decided it, and what it can be sliced by. `dax-measures` then builds only what was approved here.

> `fact_sales`, `dim_store`, `Invoiced Revenue` and the other names are **examples**. Use the project's. A finished set, from another business, is in `context/silver/example/`.

## The files

All in `context/silver/`:

| File | Holds | Edited by |
|---|---|---|
| `measure-catalog.csv` | Every measure, one per row. **The one that counts** | This skill. `dax-measures` changes only `Status` |
| `bus-matrix.md` | Processes, dimensions, and why some do not cross | This skill |
| `measure-catalog.xlsx` | A copy of both, easier to read | Nobody: a script generates it |

Text files show in a Git diff what changed in a definition. An Excel file does not: that is why it is only a copy.

## What to read first

| Source | Take from it |
|---|---|
| `AGENTS.md` | Definitions in force, pages of the report, acceptance criterion |
| Minutes in `context/silver/` | Detail, and who asked for what |
| `*.SemanticModel/definition/` | Real table and column names |
| The current catalog, if there is one | What to **update**. Never start over: IDs and history would be lost |

If two sources disagree, ask. If none defines a measure, it still gets a row, as `Pending`, with the question in `Notes`. Filling the gap yourself is the one thing this skill must never do.

## 1. Draw the matrix

**Rows: the processes.** A process is something that happens and is measured: a sale, a delivery, a payment. For each one, find its table, what one row is, and which date places it in time.

| Process | Table | One row is | Date used |
|---|---|---|---|
| Sales | `fact_sales` | 1 item of an order | Order Date |
| Delivery | `fact_sales` | 1 item that is delivered | Delivery Date (inactive relationship) |
| Cash receipt | `fact_sales` + `dim_contract` | 1 item | Order Date + payment term, calculated in the measure |
| Target | `fact_target` | 1 month × store | First day of the month |

One table can serve several processes, as above. A process nobody mentioned but the data shows goes in too, marked for confirmation.

**Columns: the dimensions.** Mark `X` where the process can be sliced, and `—` where it cannot:

| Process | Grain | Calendar | Store | Product | Customer |
|---|---|---|---|---|---|
| Sales | Item | X | X | X | X |
| Target | Month × store | X (month) | X | — ¹ | — ¹ |

Every `—` has a note with its reason. While filling it in, look for these:

- **A coarser grain.** A monthly target has an answer for March, not for the 14th.
- **Two roads to the same dimension.** The store of the sale and the store where the salesperson is assigned are different answers. Write down which one is right.
- **Shared dimensions.** A ratio between two processes (% of target) only works by the dimensions that both have.

`bus-matrix.md` has four sections with fixed titles, because the Excel script looks for the second one:

```markdown
## 1. Business processes and grain
## 2. The matrix
## 3. Notes and exceptions
## 4. Traceability
```

## 2. List the measures

Look in three places: the approved definitions, each number planned for each page, and the comparisons people asked for (last month, last year, target).

- First the ones that read a table directly, then the ones that combine others.
- Search the catalog before adding. The same calculation under a second name is a question for the business.
- A name with two possible meanings gets a qualifier: Invoiced Revenue or Received Revenue, never "Revenue".
- Variants follow one pattern, from `CONVENTIONS.md`: always `(LY)`, never sometimes `Last Year`.
- A column calculated for each row (age band, days until delivery) also gets a row, with the type `Calculated column`.

## 3. Fill in the catalog

25 columns, in this order. The names cannot change: the script and `dax-measures` read them.

**What it is**

| Column | Content | Example |
|---|---|---|
| `ID` | Permanent. A removed measure's ID is not given to another | `M07` |
| `Measure` | The exact name in the model | `Received Revenue` |
| `Type` | `Base measure`, `Derived measure`, `Time intelligence`, `Calculated column` or `Presentation` (color, status or HTML: no business rule) | `Base measure` |
| `Process` | A row of the matrix | `Cash receipt` |
| `Folder` | Display folder | `Revenue` |
| `Business Definition` | One sentence that its owner would say | `What we expect to enter the bank, on the day the contract says` |

**How it is calculated**

| Column | Content | Example |
|---|---|---|
| `Calculation` | The steps, in words | `Adds Amount on the order date plus the payment term` |
| `DAX (draft)` | A sketch, following `dax-standards.md` of `dax-measures` | `SUMX ( ... )` |
| `Fact Table` | Where the data is | `fact_sales` |
| `Columns Used` | `table[column]`, separated by commas | `fact_sales[Amount], dim_contract[Payment Term (days)]` |
| `Measures Used` | Other measures it needs | |

**How it can be used**

| Column | Content | Example |
|---|---|---|
| `Grain` | The finest level that still makes sense | `Day` |
| `Valid Dimensions` | From the matrix | `Calendar, Store, Product` |
| `Invalid Dimensions` | With the reason | |
| `Additivity` | `Additive`, `Semi-additive` or `Non-additive` | `Additive` |
| `Date Relationship` | Which date, and whether its relationship is inactive | `Calculated in the measure` |
| `Filters and Exceptions` | What is left in or out. `Hidden` for helpers | `A forecast: not the money actually received` |
| `Format` | Format string | `#,0.00` |

**Why it exists**

| Column | Content | Example |
|---|---|---|
| `Business Question` | What it answers | `How much comes in next month?` |
| `Page` | Where it appears | `Finance` |
| `Owner` | Who can change the definition | `Finance director` |
| `Source` | Document and position | `Minutes 2026-01-31, 00:12:04` |
| `Reference Value` | A number **from outside the model** to compare with | |
| `Status` | See below | `Approved` |
| `Notes` | Doubts and warnings | |

Four things that go wrong:

- **A column that does not exist yet:** write its future name, and `to be created` in `Notes`. The Excel lists it as an open item.
- **Percentages, averages and distinct counts:** say in `Notes` that the total is not the sum of the rows.
- **Reference values:** only from an approved source. A number read from the model proves nothing about the model.
- **Personal data:** the catalog holds rules, never people.

**File format:** `;` between fields, every field in double quotes, quotes inside a field doubled (`""Fees""`), UTF-8 with BOM, sorted by `ID`. Excel then opens it correctly where the comma is the decimal separator. Elsewhere `,` also works: tell the script with `--delimiter ","`.

### Status

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Approved: the owner agrees
    Approved --> Created: dax-measures builds it
    Created --> Validated: a person confirms the number
    Approved --> Pending: the definition changes
    Created --> Pending: the definition changes
    Validated --> Pending: the definition changes
```

- This skill sets `Pending` and `Approved`. `dax-measures` sets `Created` and `Validated`.
- **When the measure is already in the model** and its definition changes, add `In review since YYYY-MM-DD: <what changed>` to `Notes`, and remove it once approved. `model-audit` needs it to know that the difference is being handled.

## 4. Follow each number both ways

| From | To | A gap means |
|---|---|---|
| Page | Measures | The page cannot be built yet |
| Measure | Page | Nobody asked for it, or a page is missing |
| Definition in `AGENTS.md` | Measures | An approved rule was forgotten |

Record it in section 4 of `bus-matrix.md`.

## The Excel for the business

Generate it after **every** change to the CSV or the matrix, and commit the three files together:

```bash
python .claude/skills/bus-matrix/generate_excel.py --project "<Project name>" --source "<Minutes, date and who approved them>"
```

| Sheet | For |
|---|---|
| `Read me` | What this is, where the rules come from, how many measures in each status |
| `Measures` | The business: definitions, questions and owners, with no DAX |
| `Open items` | The next meeting: what is pending or depends on something to be created |
| `Bus matrix` | What can be filtered by what |
| `Technical detail` | The BI team: all the columns |

- It needs `openpyxl`, from `scripts/requirements.txt`. Other options: `--folder` and `--delimiter`.
- An error in the script is an error in the CSV. Fix it there.
- Comments that people write in their copy come back to the CSV by hand. Then generate it again.

## Gate: how to deliver

1. Write the files, run the script, and compare the number of measures it prints with the rows of the CSV.
2. In the chat, show the matrix and a short list: **ID, Measure, Definition, Page, Status**.
3. Under **"I need your confirmation"**, list what is pending, what is ambiguous and which columns do not exist.
4. On an update, say what was added, changed and removed. **For a changed definition of a measure that already exists, name the DAX to redo and the pages where the number will move.**
5. After the approval, and only then: `Approved` in the CSV, new Excel.
6. Suggest the commit: `:brain: knowledge: add bus matrix and measure catalog`.
