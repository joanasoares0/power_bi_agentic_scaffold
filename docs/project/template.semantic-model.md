# <Model name>

> **Template.** `model-documentation` fills it in, in one file (`<name>.semantic-model.md`) or split into `model.md` and `measures.md`.

<What business processes it covers, and what it does not answer.>

- **Folder:** `src/<name>.SemanticModel`
- **Storage mode:** <Import / DirectQuery / Direct Lake>
- **Used by:** <reports>
- **State:** <only in the files / deployed to which workspace, when>

## Tables

<Mermaid diagram: tables and relationships only>

| Table | Role | One row is | Rows | Source |
|---|---|---|---|---|
| <table> | Fact / Dimension / Measures | <grain> | <count, or "–"> | <system or file> |

## Relationships that need explaining

- <inactive ones, secondary dates, or a path left out on purpose, with the reason>

## Columns that need explaining

| Column | Meaning |
|---|---|
| `<table>[<column>]` | <calculated columns and columns with a business rule> |

## Measures

### <Folder>

#### <Measure> (<catalog ID>)

- **Means:** <business definition>
- **Do not slice by:** <dimensions, and why>
- **Watch out:** <exceptions, blanks, totals>

```dax
<the expression in the model>
```

## Security

<Roles and what each one filters, or "None". Never the members.>

## Data and refresh

<Sources, parameters, refresh policy. Never credentials.>

## Differences between catalog and model

<Or "None".>

## What was checked

| Check | Result | Date and environment |
|---|---|---|
| <check> | <passed / failed / not run> | <when, where> |
