# KPI gap analysis

> **Template.** `model-documentation` fills it in, from the measure catalog, the bus matrix, the model and the report pages. Finished example: [`example/kpi_gap_analysis.md`](example/kpi_gap_analysis.md).
>
> **The KPIs in sections 3 and 4 are proposals.** Nobody approved them. An accepted one goes to `bus-matrix`, as `Pending`, before any DAX.

<Two or three sentences: which category is best covered, which is weakest, and what to add first.>

## 1. The KPIs we have

Each KPI has one category: the one that matches the question it answers.

| Category | The question | Typical KPIs |
|---|---|---|
| **Productivity** | How much do we get from each unit we use? | Value per customer, per hour, per employee |
| **Quality** | How often does it go wrong? | Returns, errors, delays, cancellations |
| **Capacity** | How much can we do, and how much of it is used? | Places, stock or hours available, occupancy |
| **Strategic** | Are we getting where we want to go? | Revenue, growth, % of target, active customers |

| ID | KPI | Category | Why this category | Page | Status |
|---|---|---|---|---|---|
| <catalog ID, or "–"> | <measure> | <category> | <only if it could be another one> | <page> | <status in the catalog> |

## 2. Where the gaps are

| Category | KPIs | Pages | What nobody can answer today |
|---|---|---|---|
| Productivity | <number> | <pages> | <question> |
| Quality | <number> | <pages> | <question> |
| Capacity | <number> | <pages> | <question> |
| Strategic | <number> | <pages> | <question> |

An empty category is not always a gap. If the project does not need it, say why.

## 3. Proposed KPIs, with the data we have

Every table and column used here exists in the model.

| # | KPI | Category | Calculation | Uses | Slice by | Page | Priority |
|---|---|---|---|---|---|---|---|
| P1 | <name> | <category> | <in words> | <tables, columns and measures> | <dimensions that every table used has> | <page> | <High / Medium / Low> |

**Priority:** High answers a question the readers already asked. Medium explains a KPI that is already on a page. Low is useful, but nobody asked for it.

### P1. <Name>

- **Decision it helps with:** <who does what differently>
- **Watch out:** <what can make the number wrong>
- **To confirm:** <question, and who answers it>

## 4. Useful, but the data is missing

| KPI | Category | What is missing | Who could have it |
|---|---|---|---|
| <name> | <category> | <table or column> | <team or system> |

## 5. Considered and left out

- **<KPI>:** <repeats another one, out of scope, or no decision depends on it>

## 6. Next steps

- [ ] <decision> · <owner>
