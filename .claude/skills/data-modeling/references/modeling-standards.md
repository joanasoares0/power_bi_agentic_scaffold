# Modeling standards

Defaults for new models, and the reference for reviews. On an existing model, its own conventions win, unless they produce wrong results. The choices in `CONVENTIONS.md` always win.

## Shape

- Star schema by default. Snowflakes, fact-to-fact relationships and one wide flat table need a concrete reason.
- Write the grain in the description of every fact: "one row = ...".
- Facts that are compared share the same dimensions, with compatible keys.
- Do not imply detail the data does not have (e.g. splitting a monthly target by product).
- Only the tables and columns the scenario needs.
- Bridge tables only for genuine many-to-many cases.

## Storage mode

Decide before building; it is hard to change later.

| Mode | When |
|---|---|
| **Import** | The default for most cases |
| **Direct Lake** | Data already in Delta tables in OneLake, with Fabric capacity |
| **DirectQuery** | Only with a stated reason: freshness, volume or security at the source |

- **Import:** choose the refresh frequency and the history. Consider incremental refresh for large facts, and confirm that the filter reaches the source.
- **Direct Lake:**
  - No Power Query on its tables: prepare the data upstream.
  - "Refresh" is framing: it points to the latest version of the data. Do it before testing new tables.
  - Duplicate keys only fail at query time. Check uniqueness first.
  - A query that returns data does not prove that it ran in Direct Lake.
  - There are two kinds, on SQL endpoint and on OneLake, with different limits: see [advanced-features](./advanced-features.md).
- **DirectQuery:** slower visuals, and limits in DAX and Power Query.
- Limits change often. Check Microsoft Learn before promising a feature.

## Columns

- Keep the meaning of the source: identifiers with leading zeros stay text.
- Integer for whole numbers and numeric keys, fixed decimal for money, date for dates. Avoid `Double` where exact values matter.
- Hide keys, sort columns and technical columns.
- Each displayed value has exactly one sort value. Sort year-month labels by a year-month number, not by the month alone.
- Set the data category for geography, URLs and images.
- Remove or question high-cardinality columns: GUIDs, free text, transaction IDs, times nobody uses.
- **Calculated columns are the last resort:** source first, then Power Query, then DAX. Logic that depends on filters is a measure.

## Relationships

- One-to-many, single direction. The key on the "one" side is unique and not blank: prove it with a query, not a sample.
- Both keys have the same data type.
- Bidirectional and many-to-many are never a way to make a visual show rows. If one is deliberate, document why and test totals, ambiguity and security.
- **Secondary dates**, according to `CONVENTIONS.md`:
  - inactive relationship + `USERELATIONSHIP`, when only a few measures need it;
  - a second active date dimension, when people filter by both dates at once.
- Row-level security does not flow through an inactive relationship, even with `USERELATIONSHIP`.
- Missing or duplicate keys are fixed at the source, not hidden.

## Security

- Prefer simple filters on dimensions, which flow to the facts. Use a mapping table when needed. The code for each case is in [security-patterns](./security-patterns.md).
- **Fail closed:** a user with no mapping sees nothing. A filter such as `IF ( <condition>, <filter>, TRUE () )` does the opposite: whoever falls outside the condition sees **everything**. End with `FALSE ()`.
- Roles **add** access: someone in two roles sees the union of both.
- RLS does not restrict people with edit permission in the workspace.
- Hiding, perspectives and AI scope are **not** security. To restrict columns or tables, use object-level security.
- Test every role, and someone with no role (testing rules in `team-practices`). Members are assigned in the service.
- Never print role members or identities in documentation.

## Naming

**Table names are decision K3 in `CONVENTIONS.md`**: with prefix (`fact_sales`, `dim_store`) or business names (`Sales`, `Store`). If it is still open, ask.

For everything else, if `CONVENTIONS.md` does not say otherwise:

- Business language, in the language of the users, with spaces, in columns and measures: `Order Date`, not `order_date`.
- With business names: facts in the plural or after the process (`Sales`), dimensions in the singular (`Product`).
- Measures named after the metric: `Revenue`, not `Sum of Amount`.
- Variants with a single pattern across the whole model: `Revenue (YTD)`, `Revenue (LY)`, `Margin (%)`.
- One display folder per business subject.
- Do not rename partitions, parameters, expressions, functions or roles without a request: scripts and refreshes may depend on them.

## Reusable logic

- **Calculation groups** when the same transformation applies to many measures. They affect every measure in scope: check the precedence, the formats and the measures that should not change. For a few measures, ordinary measures are simpler.
- **Field parameters:** check whether one already exists. An edit rewrites the whole list. Use the dedicated tool or copy one that works; never write the metadata from memory.
- **DAX functions:** need compatibility level 1702 or higher. An upgrade cannot be undone.
- Traps of calculation groups and functions: [advanced-features](./advanced-features.md).

## Linked to Fabric IQ (decision K1)

- An ontology can be generated from the model, and its tables become entities. Each visible table should be a real business concept.
- No `_Measures` table: measures live in the tables they describe.
- With prefixes in the table names (`fact_`, `dim_`), plan to rename the entities afterwards.
- Relationships and unique keys are defined. After generating, a person reviews entities, keys and relationships.
- The feature is in preview: check the current [requirements](https://learn.microsoft.com/fabric/iq/ontology/how-to-generate-from-semantic-models).

## Data sources

- Server, database and folder in parameters, never repeated in each query.
- Never put passwords or tokens in parameters or in the model.
- Each environment gets its values at deployment.

## Descriptions

- On every visible table, column and measure whose meaning is not obvious: what it is, the unit, the rule and when to use it.
