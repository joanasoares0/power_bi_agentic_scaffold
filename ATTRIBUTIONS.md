# Attributions

This scaffold builds on work shared by the Power BI community. Thank you to everyone listed here.

## Inspiration and source material

| Author | Source | What this scaffold takes from it |
| --- | --- | --- |
| **Rui Romano** | [pbi-dev-factory](https://github.com/RuiRomano/pbi-dev-factory/tree/main) | Examples and boilerplate code (see below), and the spec → review → implement → test way of working |
| **Ana Leticia Sampaio** | [workshop_Powerbi_IA](https://github.com/analeticiasampaio/workshop_Powerbi_IA/tree/main) | The bronze → silver → `AGENTS.md` flow, and the basis for most of the skills (see below) |
| **Data Learners** (Antonio Bennati) | [Members area](https://datalearners.com.br/area-de-membros) (in Portuguese, login required) | The custom visual skills (see below) |
| **iuricode** | [padroes-de-commits](https://github.com/iuricode/padroes-de-commits) (MIT License) | The format, types and emojis in `.github/commit_template.md`, translated to English, with an alternative set of types for Power BI |

### From pbi-dev-factory

- **Copied, with small changes** (workspace name, links, severity of two BPA rules): `scripts/`, `.github/workflows/`, `.env.example`, `src/parameter.yml`, and the examples in `docs/project/example/` and `docs/specs/example/`.
- **Extended here:** `scripts/test-data.py`, `bpa.yml` and `pr-validation.yml`. The `Tests.Run` convention comes from the original; `scripts/tests/` was written for this scaffold.
- **Adapted:** `.gitignore`, the `team-practices` skill, the documentation and spec templates in `docs/`, and parts of `AGENTS.template.md`.

### From workshop_Powerbi_IA

**Example translated to English and adapted:** the Golden Labs scenario in `context/bronze/example/` and `context/silver/example/` (meeting transcript, minutes, bus matrix, an extract of the measure catalog) and `AGENTS.example.md`. The sources in the minutes were added here.

**Skills** translated to English, generalized and extended:

| Skill in this scaffold | Original skill |
| --- | --- |
| `transcript-to-minutes` | `transcricao-para-ata` |
| `bus-matrix` | `bus-matrix` |
| `data-modeling` | `modelagem-de-dados` |
| `calendar-table` | `tabela-calendario` |
| `dax-measures` | `medidas-dax` |
| `report-theme` | `tema-relatorio` |
| `model-audit` | `auditoria-modelo` |
| `model-documentation` | `documentacao-modelo` |

### From Data Learners

- **Skills:** `html-deneb-visuals` and `dashboard-premium-powerbi`, including their `references/` folders.

### Origin to confirm

- `.claude/skills/dax-measures/references/dax-patterns.md`: source not confirmed yet. Confirm it before making this repository public.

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
