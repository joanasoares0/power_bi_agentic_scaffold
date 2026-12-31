# Data tests

`scripts/test-data.py` checks every deployed model, in this order:

| Check | What you write | If it fails |
| --- | --- | --- |
| Every measure evaluates without an error | Nothing: it is automatic | The run fails, and says which measure |
| The numbers are right | A DAX function called `Tests.Run`, in the model | The run fails, and says which test |

A model without `Tests.Run` only gives a **warning**. When the whole team has tests, set `REQUIRE_TESTS` to `true` (in `.env`, and under `env:` in `deploy.yml` and `test-data.yml`) to make it an error.

## What `Tests.Run` is

A DAX function saved in the model that returns a table, with one row per test and the columns `TestName`, `Expected`, `Actual` and `Passed`. It is a convention of this scaffold, not a Power BI feature: Power BI never runs it on its own.

## Create it

1. **Check the compatibility level** in `definition/database.tmdl`. DAX functions need **1702 or higher**. An upgrade cannot be undone: ask first.
2. Copy [`functions.template.tmdl`](functions.template.tmdl) to `src/<model>.SemanticModel/definition/functions.tmdl`. If that file already exists, add the two functions to it.
3. Replace `dim_table`, `fact_table`, `key_column`, `measure_name` and the reference value with the real ones. Remove the tests that do not apply.
4. Add at least one test for each new measure, with an expected value from **outside** the model: the accounting close, the source system or a manual count. Never copy the measure's own result.

For more types of assertion, see [PQL.Assert](https://daxlib.org/package/PQL.Assert).

## Good to know

- **Fixed values need closed periods.** The current month changes with each refresh.
- **Aggregated only:** the results appear in the pipeline log. No names, IDs or values about one person.
- **Row-level security:** a service principal cannot query a model with RLS through this API, so the tests fail in the pipeline. Run them with a user account (`AUTH=CLI`, after `az login`), and change `test: true` to `false` in `pr-validation.yml`.
- **Without DAX functions**, the automatic check still runs.
