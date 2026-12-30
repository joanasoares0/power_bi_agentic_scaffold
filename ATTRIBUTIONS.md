# Attributions

This scaffold builds on work shared by the Power BI community. Thank you to everyone listed here.

## Inspiration and source material

| Author | Source | What this scaffold takes from it |
| --- | --- | --- |
| **Rui Romano** | [pbi-dev-factory](https://github.com/RuiRomano/pbi-dev-factory/tree/main) | Examples and boilerplate code (see below), and the spec → review → implement → test way of working |
| **Ana Leticia Sampaio** | [workshop_Powerbi_IA](https://github.com/analeticiasampaio/workshop_Powerbi_IA/tree/main) | The bronze → silver → `AGENTS.md` flow, and the basis for most of the skills (see below) |
| **Data Learners** (Antonio Bennati) | [Members area](https://datalearners.com.br/area-de-membros) (in Portuguese, login required) | Reference for data visualization skills |

### From pbi-dev-factory

- **Copied as they are:** `scripts/`, `.github/workflows/`, `.env.example`, `src/parameter.yml`, and the examples in `docs/project/example/` and `docs/specs/example/`.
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

## Tools you can use

| Tool | Author | Use it for | In this scaffold |
| --- | --- | --- | --- |
| [Tabular Editor](https://tabulareditor.com/) | Tabular Editor | Best Practice Analyzer (BPA) rules against semantic models | Run by `scripts/bpa/bpa.ps1` |
| [FAB Inspector](https://github.com/NatVanG/fab-inspector) | [Nat Van Gulck](https://www.linkedin.com/in/natvangulck/) | Best Practice Analyzer (BPA) rules against Power BI reports | Run by `scripts/bpa/bpa.ps1` |
| [PQL.Assert](https://daxlib.org/package/PQL.Assert) | [John Kerski](https://www.linkedin.com/in/john-kerski/) | Assertion-based data tests in the semantic model | Not included. Add it to your model to write the `Tests.Run` function that `scripts/test-data.py` calls |
| [PBIR A11y](https://github.com/Juls-BI/pbir-a11y) | [Juliana Smith](https://www.linkedin.com/in/juliana-smith-citp/) | Accessibility checks on Power BI reports | Not included. Optional |

Each tool and repository keeps its own license and terms. Check them before you redistribute anything.
