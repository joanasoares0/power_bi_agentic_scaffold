# Best practice checks

`bpa.ps1` checks every semantic model with Tabular Editor and every report with FAB Inspector. Windows only.

| File | Rules for | Written for |
| --- | --- | --- |
| `bpa-rules-semanticmodel.json` | Semantic models | [Tabular Editor 2](https://docs.tabulareditor.com/te2/Best-Practice-Analyzer.html) |
| `bpa-rules-report.json` | Reports (PBIR) | [FAB Inspector](https://github.com/NatVanG/fab-inspector) |

## What fails and what warns

| | Fails the run | Only shown |
| --- | --- | --- |
| **Model rules** | `"Severity": 3` | `"Severity": 1` or `2` |
| **Report rules** | `logType` missing or `error` | `"logType": "warning"` |

## Change or add a rule

Settle the known conflicts with `scaffold-setup` first. After the setup, `scripts/` is protected (golden rule 9): a new rule is a request to whoever looks after it.

1. **Is a rule the right tool?** It can only see the files. "Is this number right?" belongs in `Tests.Run`, and "does this follow our definition?" in `model-audit`.
2. **Copy the most similar rule** and give the copy a new `ID` / `id`. Never reuse an old one: people search for it.
3. **Say why in the description.** Whoever sees the message needs to know what to do, not only that it failed.
4. **Start as a warning.** Run it on a real project, remove the false alarms, and only then make it fail.
5. **Prove both sides:** one object that must fail, and one that must pass.

## Where the rules come from

- **Model rules:** a selection from the [Best Practice Rules](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules) of Microsoft. Changed here: the severity of `RELATIONSHIP_COLUMNS_SAME_DATA_TYPE` and `PROVIDE_FORMAT_STRING_FOR_MEASURES`, and the date format of `DATECOLUMN_FORMATSTRING`. `VISIBLE_OBJECTS_NEED_A_DESCRIPTION` was written for this scaffold.
- **Report rules:** the [base rules](https://github.com/NatVanG/fab-inspector/blob/main/Rules/Base-rules.json) of FAB Inspector. Changed here: `ENSURE_THEME_COLOURS` only warns. `CUSTOM_THEME_REGISTERED` was written for this scaffold.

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
