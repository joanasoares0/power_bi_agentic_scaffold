# Reusable Guide: Process Matrix and Metrics Catalog

This guide describes a general approach to documenting business processes, dimensions, metrics, and dependencies before implementing analytical calculations. 
Adapt names, fields, and steps to each project's context.

## Principles

- Define each metric and connect it to a business question before implementing it.
- Use approved sources as the reference. Do not invent rules; record gaps as items requiring confirmation.
- Use a versionable text catalog as the source of truth. Generate reader friendly versions from it, and do not edit generated files by hand.
- Preserve traceability among definitions, calculations, source data, visualizations, and validation.
- Distinguish base metrics, derived metrics, time intelligence calculations, and row level calculated attributes.
- Treat business definitions as approval gates: implementation should begin only after the definition is approved and tied to a business question.

## Source review order

1. Approved requirements and definitions, including acceptance criteria and each metric's intended destination.
2. Decision records, meeting notes, and requests, for context and ownership of the rules.
3. The data model and its relationships, to confirm table and field names and availability.
4. The existing catalog, which should be updated while preserving identifiers and history rather than recreated.

When sources conflict or a rule is incomplete, document the conflict or open question and request confirmation before treating it as approved.

## 1. Identify processes and grain

A business process is an event or activity the organization wants to measure. For each process, record:

- process name;
- source table or dataset;
- grain: the lowest level of detail at which records exist and the metric makes sense;
- the date that places the process in time;
- relevant exceptions, if any.

Add newly identified processes and flag those whose definitions have not yet been approved.

## 2. Build the process and dimension matrix

Put processes in rows and dimensions in columns. Mark whether each process can be analyzed by each dimension. Record why a combination is invalid and document exceptions.

```markdown
| Process | Grain | Dimension A | Dimension B | Dimension C |
|---|---|---|---|---|
| Process 1 | Applicable grain | Yes | Yes | No |
| Process 2 | Applicable grain | Yes | No | Yes |
```

Make the following explicit:

- analysis limitations by dimension;
- differences in grain among processes;
- date rules and use of alternative relationships, when applicable;
- shared dimensions that allow comparisons across processes.
- dimensions that are conformed across processes and therefore support valid cross process comparisons.

Add notes for every invalid combination and exception. Do not suggest comparisons the data model cannot support.

## 3. Identify metrics

Start with base metrics, calculated directly from source data. Then document derived metrics and their dependencies.

Look for metrics in:

1. Approved definitions and requirements.
2. Every visualization, report, or analytical product: each displayed value needs a traceable definition.
3. Requested comparisons and analyses, such as prior periods, changes, percentages, and targets.
4. Attributes that depend on individual records and may require row level columns or calculations.
5. Every comparison explicitly requested, including the comparison period and rules for aligning periods (for example, comparing equal elapsed portions of two periods).

Use clear names that are consistent with the adopted glossary. Distinguish similar terms when they represent different rules.

## 4. Catalog structure

Keep one row per metric or calculated attribute. Depending on the project's needs, a catalog may include these fields:

| Field | Purpose |
|---|---|
| Identifier | Stable code that is never reused |
| Name | Exact name used in the model or product |
| Type | Calculation category |
| Process | Associated business process |
| Group | Display folder or grouping |
| Business definition | Meaning in clear language |
| Calculation | Step by step description of the rule |
| Draft expression | Technical draft, if useful |
| Source data | Required tables and columns |
| Dependencies | Metrics or objects used by this calculation |
| Grain | Lowest level at which the metric makes sense |
| Valid dimensions | Dimensions that can filter the metric |
| Invalid dimensions | Dimensions that do not apply, and why |
| Additivity | Additive, semi additive, or non additive |
| Time rule | Date used and applicable relationship |
| Filters and exceptions | What is included, excluded, and handled specially |
| Format | Display format |
| Business question | Question the metric answers |
| Destination | Report, page, product, or intended use |
| Owner | Person or role that approves the definition |
| Source | Origin of the rule or decision |
| Validation reference | Control value, when available |
| Status | For example: pending, approved, implemented, or validated |
| Notes | Additional information |

For catalogs with detailed technical needs, also capture the exact fact/source table, the exact source columns, related measures used, the date relationship (including whether an inactive or alternate relationship is required), additive behavior, and a reference value for validation. A field for each of these may be added when it improves review or implementation.

### Catalog entry rules

- Confirm table and column names against the model. If an object does not yet exist, identify it as required and record the open item.
- List only columns that exist in the model as existing source columns. If a column or model object must be created, label it as a planned object and call it out in the notes and open items.
- Clarify ambiguous terms in metric names.
- Use the approved business glossary and avoid unexplained abbreviations. Where a broad term can mean different things, name the distinction explicitly in the metric (for example, gross versus collected revenue, or forecast versus actual).
- For non additive metrics, such as averages, percentages, and distinct counts, state that the total is not the sum of the rows.
- Use reference values only when approved; do not make up validation numbers.
- Do not include personal data in the catalog. Record only the necessary rules, following the project's data policies.
- Describe the business rule, calculation, inclusions, exclusions, date basis, and grain in enough detail that a reviewer can determine what the measure means without reading its implementation expression.

## 5. File formats and maintenance

- Choose a versionable text format as the source of truth and document its delimiter, encoding, quoting conventions, and sort order.
- Set text-file conventions for the intended tools and locale. For a delimited file opened in spreadsheet software, explicitly choose a delimiter and encoding; quoting all text fields and consistently escaping embedded quotes can reduce import errors. Use a byte order mark only when needed for compatibility with the target tools.
- Keep stable identifiers unique and never reuse an identifier after removal. Use a deterministic sort order, such as identifier order.
- Document the expression language and argument separator expected by the target platform so drafts are interpreted consistently.
- Generate spreadsheets or reader friendly documents from the text source. Keep generation repeatable and avoid editing the output manually.
- Include only audience appropriate fields in the reader version. Keep technical expressions and source details in the technical view.
- A useful generated workbook can include: a read me sheet with purpose, sources, generation date, edit guidance, and status counts; a business facing view; an open items or pending approvals view; the process and dimension matrix; and a technical detail view containing the full catalog.
- Keep the business facing view focused on meaning, questions answered, calculation, filters, ownership, status, and approved validation references. Omit implementation expressions and low level column names from that view when they would distract its audience.
- Make pending or blocked metrics easy to review, including items that depend on missing fields or other objects.
- Use consistent presentation defaults where appropriate, such as readable typography, filters, frozen headers, wrapped long text, clear status indicators, and print settings suited to the table width. Treat colors and layout as generator configuration.
- If generation fails, fix the source or generation process; do not work around it by manually creating a conflicting output.
- Record comments received in reader files back in the source of truth.
- Regenerate outputs whenever the source or matrix changes so the files remain synchronized.
- Make layout changes in the generator, not in the generated file.
- Check that the generated record count matches the source catalog and that every expected section or sheet was produced.

## 6. Traceability and review

Before delivery, check both directions:

- each page, report, or analytical product has the metrics it needs;
- each metric has a destination or a reason for being unused;
- each approved definition is represented in the catalog;
- each metric points to the correct sources and dependencies;
- grain, valid dimensions, dates, filters, and exceptions are consistent with the model.
- each metric's calculation and source fields can support its stated business definition;
- reference values used for validation have an approved source and are not being treated as business definitions.

## 7. Approval and delivery workflow

1. Create or update the process and dimension matrix and the text catalog. Read the existing catalog first and update it rather than rebuilding it from scratch.
2. Generate reader versions after any change to the catalog or matrix. Confirm the record count matches the source and verify the generated sections, status totals, and pending items.
3. Present a short summary of the matrix and a concise metric table, such as identifier, name, business definition, destination, and status.
4. List all items requiring confirmation: pending metrics, ambiguous rules, missing model objects or columns, and unsupported or invalid dimension combinations.
5. When updating a catalog, summarize added metrics, changed definitions, and removed items. A changed definition for an already implemented metric should be handled as a change request and identify dependent calculations that need review or rebuilding.
6. Keep unapproved items visibly pending. After approval, update their status in the source catalog, regenerate reader versions, and release only approved items for implementation.
7. Record the change in version control with a descriptive commit message.
