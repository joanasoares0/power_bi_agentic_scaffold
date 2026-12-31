# Testing and delivery rules

The team's rules for proving and publishing work. The technical how-to is in Microsoft's `semantic-model-authoring` and `fabric-cli-core`.

## Testing

- **Before changing a measure, relationship or table, save a baseline** of the affected measures, by a relevant dimension and at the total. Repeat it afterwards: the request must explain every difference.
- **Always check the acceptance criterion** in `AGENTS.md`.
- Compare with something independent: a source query, a simpler calculation or a figure the business trusts.
- **Never adjust a measure until it matches a number nobody verified.** Never weaken a test to make it pass.
- Queries are aggregated. No rows about people.
- Security: test each role and a user with no role, who must see nothing.
- If the project has data tests (`Tests.Run`), every new measure gets one. How to write them: `scripts/tests/README.md`.
- Show the result as **Measure | Filter | Expected | Obtained | Match?**, and list what was not tested.

## Performance

- Measure before and after, and prove that the results are identical. A faster measure with different numbers is a regression.

## Publishing

- Only on explicit request, and to the development workspace set in `CONVENTIONS.md`. Production only through the agreed pipeline.
- Order: quality check → model → report → refresh → tests → open the report.
- Do not overwrite an existing item without confirming, unless `CONVENTIONS.md` allows it. Never delete an item to get past an error.
- Use the project's scripts if they exist, and do not change them.
- Never show or save passwords, tokens or the contents of `.env`.
- Give the link to what was published, the commit, and what is left for a person (credentials, permissions, schedule).
