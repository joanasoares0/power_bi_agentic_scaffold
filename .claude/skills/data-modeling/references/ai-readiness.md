# A model that Copilot and data agents can use

Copilot reads the names, the descriptions and the relationships, and guesses the rest. A model that a new colleague would misread, it misreads too, with more confidence.

Read this only if `CONVENTIONS.md`, row "Copilot and data agents", says they are used. The technical how-to is in Microsoft's `semantic-model-authoring`. Based on Microsoft's guidance to [evaluate a model](https://learn.microsoft.com/power-bi/create-reports/copilot-evaluate-data) and to [prepare data for AI](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai).

## 1. Start with the questions

Ask the team for 10 to 20 questions that people really ask. For each one, write the measure, the grouping, the date, the filters and **the confirmed answer**. Include ambiguous ones ("How are sales going?"), and agree on what they mean by default.

Without this list there is nothing to test, and nobody knows whether the preparation helped.

## 2. Fix the model first

Instructions do not repair a model. In this order:

- [ ] The star schema, the relationships and the hidden keys follow [modeling-standards](./modeling-standards.md).
- [ ] What people ask often is a **measure**, approved in the catalog. Otherwise Copilot invents the calculation, and with it the definition.
- [ ] Names have no abbreviations and no double meaning: `Invoiced Revenue`, not `Rev`.
- [ ] Measures, tables and columns have a description that starts with the meaning, the unit and what is left out. **Copilot uses only the first 200 characters.**
- [ ] A calculation group explains its items in the description of its **column**: Copilot does not see the items.

## 3. Then use "Prep data for AI"

| Feature | Use it to | Know that |
|---|---|---|
| **AI data schema** | Choose the fields that Copilot should use | It needs Q&A turned on in the model. It is **not security**: for that, see [security-patterns](./security-patterns.md) |
| **AI instructions** | Explain terms, default measures and dates, the fiscal year | Up to 10,000 characters. Copy the approved definitions of `AGENTS.md`, and update them together |
| **Verified answers** | Tie a frequent question to a visual that someone confirmed | They are saved in the model, not in the report |

They are written in Desktop or in the Service. If someone does it in the Service, bring the change back to `src/`.

**After a deployment through Git or a pipeline, refresh the model in the Service.** Until then, Copilot can keep using the old preparation. In DirectQuery and Direct Lake models, that refresh only counts once a day.

## 4. Test, and say what the test is worth

1. Ask each question of the list, more than once. **The same question can have different answers.**
2. Compare with the confirmed answer: **Question | Expected | Obtained | Right in how many tries**.
3. A wrong answer? Look at the query it generated. Correct names, descriptions and measures before adding an instruction.
4. Repeat after every change to the model.

Test also with an account that has row-level security, and with a question that the model **cannot** answer: it should say so.
