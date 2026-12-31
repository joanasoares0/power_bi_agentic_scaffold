# Attributions

This scaffold builds on work shared by the Power BI community. Thank you to everyone listed here.

## Inspiration and source material

| Author | Source | What this scaffold takes from it |
| --- | --- | --- |
| **Rui Romano** | [pbi-dev-factory](https://github.com/RuiRomano/pbi-dev-factory/tree/main) | Ideas: the spec → review → implement → test way of working, and automating checks and deployment (see below) |
| **Ana Leticia Sampaio** | [workshop_Powerbi_IA](https://github.com/analeticiasampaio/workshop_Powerbi_IA/tree/main) | Ideas: the bronze → silver → `AGENTS.md` flow, and what most of the skills cover (see below) |
| **Data Learners** (Antonio Bennati) | [Members area](https://datalearners.com.br/area-de-membros) (in Portuguese, login required) | Ideas: what the custom visual skills and the DAX patterns cover (see below) |
| **Kurt Buhler** (data-goblin) | [power-bi-agentic-development](https://github.com/data-goblin/power-bi-agentic-development) (GPL-3.0) | Ideas for performance, impact analysis, audit rules and visuals (see below) |
| **iuricode** | [padroes-de-commits](https://github.com/iuricode/padroes-de-commits) (MIT License) | The format, types and emojis in `.github/commit_template.md`, translated to English, with an alternative set of types for Power BI |

### From power-bi-agentic-development

Techniques and known problems, **rewritten in our own words** and, for the main time-sensitive ones, checked against the official documentation. No text or code was copied: the original is licensed under GPL-3.0. Based on commit `c015c84` (2026-12-20).

| In this scaffold | Ideas from the original skill |
| --- | --- |
| `dax-performance` | `dax`, `review-report` |
| `impact-analysis` | `lineage-analysis`, `pbip` |
| `data-modeling`: `advanced-features.md`, additions to the other references | `semantic-model`, `power-query`, `tmdl`, `pbip` |
| `html-deneb-visuals`: `svg-measure.md`, R and Python retirement | `svg-visuals`, `script-visuals` |
| `dashboard-premium-powerbi`: Deneb 2.0 | `deneb-visuals` |
| `model-audit`: rules MOD15, MOD16, SEC05, DAX21, REP17 to REP22, and report usage | `review-report`, `semantic-model`, `bpa-rules` |
| `report-theme`: which formatting wins | `modifying-theme-json`, `pbir-format` |
| `team-practices`: `report-patterns.md`, refresh rules | `pbi-report-design`, `create-pbi-report`, `refresh-semantic-model` |

### From pbi-dev-factory

Ideas, **written again for this scaffold** with our own words, code and examples. The original repository has no license, so none of its text or code is meant to be here.

| In this scaffold | Idea from the original |
| --- | --- |
| `team-practices`, `docs/specs/` | Spec first, a review before building, evidence at the end |
| `AGENTS.template.md` | One file with the business context, the rules and the tools, for every agent |
| `scripts/`, `.github/workflows/` | Check, publish, refresh and test the PBIP project from code, locally and in each pull request |
| `scripts/test-data.py` | The convention of a `Tests.Run` function inside the model |
| `docs/project/` | One document for each model and report |

### From workshop_Powerbi_IA

Ideas, **written again for this scaffold** with our own structure, words, code and examples. The original repository has no license, so none of its text or code is meant to be here.

| In this scaffold | Original skill it was inspired by |
| --- | --- |
| `transcript-to-minutes` | `transcricao-para-ata` |
| `bus-matrix` | `bus-matrix` |
| `data-modeling` | `modelagem-de-dados` |
| `calendar-table` | `tabela-calendario` |
| `dax-measures` | `medidas-dax` |
| `report-theme` | `tema-relatorio` |
| `model-audit` | `auditoria-modelo` |
| `model-documentation` | `documentacao-modelo` |

The bronze → silver → `AGENTS.md` flow and the measure catalog also come from the workshop. The example company, Farol Cinemas, was invented here.

### Best practice rules

The rule files in `scripts/bpa/` are **copies with small changes**, under the MIT License. The notices and the list of changes are in [`scripts/bpa/README.md`](scripts/bpa/README.md).

| File | Origin |
| --- | --- |
| `bpa-rules-semanticmodel.json` | [Best Practice Rules](https://github.com/microsoft/Analysis-Services/tree/master/BestPracticeRules), Microsoft |
| `bpa-rules-report.json` | Base rules of [FAB Inspector](https://github.com/NatVanG/fab-inspector), Nat Van Gulck |

### From Data Learners

Ideas, **written again for this scaffold** with our own structure, words, DAX and Vega specifications. The original material is for members, so none of its text or code is meant to be here.

| In this scaffold | What was inspired by the original |
| --- | --- |
| `html-deneb-visuals` | Which visuals are worth a template: card, table with trend, target, ring, trend |
| `dashboard-premium-powerbi` | Designing a custom visual in steps, from the question to the validated numbers |
| `dax-measures`: `dax-patterns.md` | Which questions need a pattern |

### From padroes-de-commits

Used under the MIT License:

> Copyright (c) 2021-2026 Iuri Silva
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Tools you can use

| Tool | Author | Use it for | In this scaffold |
| --- | --- | --- | --- |
| [Tabular Editor](https://tabulareditor.com/) | Tabular Editor | Best Practice Analyzer (BPA) rules against semantic models | Run by `scripts/bpa/bpa.ps1` |
| [FAB Inspector](https://github.com/NatVanG/fab-inspector) | [Nat Van Gulck](https://www.linkedin.com/in/natvangulck/) | Best Practice Analyzer (BPA) rules against Power BI reports | Run by `scripts/bpa/bpa.ps1` |
| [PQL.Assert](https://daxlib.org/package/PQL.Assert) | [John Kerski](https://www.linkedin.com/in/john-kerski/) | Assertion-based data tests in the semantic model | Not included. Add it to your model to write the `Tests.Run` function that `scripts/test-data.py` calls |
| [PBIR A11y](https://github.com/Juls-BI/pbir-a11y) | [Juliana Smith](https://www.linkedin.com/in/juliana-smith-citp/) | Accessibility checks on Power BI reports | Not included. Optional |

Each tool and repository keeps its own license and terms. Check them before you redistribute anything.
