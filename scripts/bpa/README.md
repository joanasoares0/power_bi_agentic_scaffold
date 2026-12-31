# Best practice checks

`bpa.ps1` checks every semantic model with Tabular Editor and every report with FAB Inspector. Windows only.

| File | Rules for | Written for |
| --- | --- | --- |
| `bpa-rules-semanticmodel.json` | Semantic models | [Tabular Editor 2](https://docs.tabulareditor.com/en/features/Best-Practice-Analyzer.html) |
| `bpa-rules-report.json` | Reports (PBIR) | [FAB Inspector](https://github.com/NatVanG/fab-inspector) |

## What fails and what warns

| | Fails the run | Only shown |
| --- | --- | --- |
| **Model rules** | `"Severity": 3`. **None by default** | `"Severity": 1` or `2` |
| **Report rules** | `"logType": "error"`. **None by default** | `"logType": "warning"`, or no `logType` |

A warning appears in the pull request and does not stop the merge.

### Recommended to block

**Nothing blocks until the team decides.** Every rule starts as a warning, and the lists below say which ones we recommend blocking. `scaffold-setup` asks about them at the start of the project, and the answer goes to `CONVENTIONS.md`, row "BPA rules". A rule the team does not want to block, or has not decided about, becomes a warning. It is not disabled or deleted.

**Model rules: we recommend blocking these 12.** To make one block, change its `Severity` from `2` to `3` in `bpa-rules-semanticmodel.json`. Keep this list as it is, even after deciding: it is the record of what was recommended.

| Why: if it only warns | Rules |
| --- | --- |
| **The model can fail** when it is published, refreshed or used | `DATA_COLUMNS_MUST_HAVE_A_SOURCE_COLUMN`, `EXPRESSION_RELIANT_OBJECTS_MUST_HAVE_AN_EXPRESSION`, `AVOID_INVALID_NAME_CHARACTERS`, `AVOID_INVALID_DESCRIPTION_CHARACTERS`, `SET_ISAVAILABLEINMDX_TO_TRUE_ON_NECESSARY_COLUMNS`, `AVOID_THE_USERELATIONSHIP_FUNCTION_AND_RLS_AGAINST_THE_SAME_TABLE` |
| **Numbers can be wrong,** with no error | `RELATIONSHIP_COLUMNS_SAME_DATA_TYPE`, `MODEL_SHOULD_HAVE_A_DATE_TABLE` |
| **The model works,** but is slower or harder to read | `DAX_COLUMNS_FULLY_QUALIFIED`, `DAX_MEASURES_UNQUALIFIED`, `OBJECTS_SHOULD_NOT_START_OR_END_WITH_A_SPACE`, `AVOID_USING_MANY-TO-MANY_RELATIONSHIPS_ON_TABLES_USED_FOR_DYNAMIC_ROW_LEVEL_SECURITY` |

**Report rules: we recommend starting with none.** To make one block, change its `logType` from `warning` to `error` in `bpa-rules-report.json`.

| | Rules |
| --- | --- |
| **Good candidates to block:** clear, and quick to fix | `CUSTOM_THEME_REGISTERED`, `REMOVE_UNUSED_CUSTOM_VISUALS`, `REDUCE_VISUALS_ON_PAGE`, `REDUCE_PAGES`, `HIDE_TOOLTIP_DRILLTROUGH_PAGES`, `ENSURE_PAGES_DO_NOT_SCROLL_VERTICALLY` |
| **Better as warnings:** they often have a good reason | `ENSURE_THEME_COLOURS`, `REDUCE_OBJECTS_WITHIN_VISUALS`, `REDUCE_TOPN_FILTERS`, `REDUCE_ADVANCED_FILTERS`, `AVOID_SHOW_ITEMS_WITH_NO_DATA` |

Do not delete the line to make a rule block: without `logType`, FAB Inspector 4.2.0 also only warns.

## What these rules cannot see

Five model rules need numbers that are not in the files, such as how many rows a table has. Here **they never find anything**, and that is not a pass:

`AVOID_BI-DIRECTIONAL_RELATIONSHIPS_AGAINST_HIGH-CARDINALITY_COLUMNS`, `REDUCE_USAGE_OF_LONG-LENGTH_COLUMNS_WITH_HIGH_CARDINALITY`, `SPLIT_DATE_AND_TIME`, `LARGE_TABLES_SHOULD_BE_PARTITIONED` and `FIX_REFERENTIAL_INTEGRITY_VIOLATIONS`.

To use them, open the model with its data in Tabular Editor and first run a script that saves the VertiPaq statistics as annotations. Without that, check the same points with `model-audit` (MOD07, MOD09, MOD14, COL08).

## Change or add a rule

Settle the known conflicts with `scaffold-setup` first. After the setup, `scripts/` is protected (golden rule 9): a new rule is a request to whoever looks after it.

1. **Is a rule the right tool?** It can only see the files. "Is this number right?" belongs in `Tests.Run`, and "does this follow our definition?" in `model-audit`.
2. **Copy the most similar rule** and give the copy a new `ID` / `id`. Never reuse an old one: people search for it.
3. **Say why in the description.** Whoever sees the message needs to know what to do, not only that it failed.
4. **Start as a warning.** Run it on a real project, remove the false alarms, and only then make it fail.
5. **Prove both sides:** one object that must fail, and one that must pass.

## Where the rules come from

- **Model rules:** a selection from the [Best Practice Rules](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules) of Microsoft. Changed here: no rule has `Severity` 3, so all of them only warn until the team decides, and the date format of `DATECOLUMN_FORMATSTRING`. `VISIBLE_OBJECTS_NEED_A_DESCRIPTION` was written for this scaffold.
- **Report rules:** the [base rules](https://github.com/NatVanG/fab-inspector/blob/main/Rules/Base-rules.json) of FAB Inspector. Changed here: every rule has a `logType`, and all of them only warn. `CUSTOM_THEME_REGISTERED` was written for this scaffold.

Both are used under the MIT License:

> Copyright (c) 2016 Microsoft (Best Practice Rules)
>
> Copyright (c) 2024 Nat Van Gulck (FAB Inspector base rules)
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
