# Commit messages for Power BI projects

> **Choose one option at kickoff, delete the other** and record the decision in `CONVENTIONS.md`. `scaffold-setup` asks for it.

| | Option A: by project part | Option B: Conventional Commits |
| --- | --- | --- |
| **The type says** | What changed: `model`, `measures`, `report`... | What was done: `feat`, `fix`, `docs`... |
| **Example** | `:abacus: measures(revenue): add Average Ticket` | `:sparkles: feat(dax): add Average Ticket` |
| **In favor** | The history shows at a glance which part of the project changed. The skills already suggest it | A known standard. Works with automatic versioning and changelog tools |
| **Against** | Those tools do not recognize the types | The part of the project is only visible in the scope. The messages in the skills must be converted |

Both use the same format:

```text
:emoji: type(optional scope): description

Optional body: why, and the impact on existing measures, numbers and reports.

Optional footer: Spec: docs/specs/<file>.md, Refs #123
```

## Option A: by project part

| Type | Emoji | What changed | Example |
| --- | --- | --- | --- |
| `setup` | 🎉 `:tada:` | The scaffold, adapted to the project | `:tada: setup: adapt scaffold to <project>` |
| `knowledge` | 🧠 `:brain:` | `context/`: minutes, bus matrix, catalog, open topics | `:brain: knowledge: add minutes of the 2026-12-03 meeting` |
| `agents` | 🤖 `:robot:` | `AGENTS.md`, `CONVENTIONS.md` and the skills | `:robot: agents: update revenue rules` |
| `spec` | 📐 `:triangular_ruler:` | `docs/specs/` | `:triangular_ruler: spec: approve returning customers` |
| `model` | 🧱 `:bricks:` | Tables, columns, relationships, roles, Power Query | `:bricks: model(calendar): add local holidays` |
| `measures` | 🧮 `:abacus:` | Measures, calculation groups, DAX functions | `:abacus: measures(targets): fix the open month` |
| `report` | 📊 `:bar_chart:` | Pages, visuals, filters, theme | `:bar_chart: report(finance): add receivables chart` |
| `test` | 🧪 `:test_tube:` | Data tests and BPA rules | `:test_tube: test: check revenue against the accounting close` |
| `docs` | 📚 `:books:` | `docs/project/` and the README | `:books: docs: update model documentation` |
| `deploy` | 🚀 `:rocket:` | Scripts, workflows, `parameter.yml`, environments | `:rocket: deploy: add the production environment` |
| `chore` | 🔧 `:wrench:` | Maintenance that fits nowhere else | `:wrench: chore: ignore Power BI cache files` |

The description starts with a verb:

| Verb | When |
| --- | --- |
| **add** | Something new |
| **fix** | A wrong number, a broken visual, an error |
| **change** | A different rule or behavior. Say in the body who approved it |
| **refactor** | Reorganized, with the same results |
| **speed up** | Performance |
| **rename**, **remove** | Can break what depends on it: see below |
| **update**, **approve** | Context, specs and documentation |
| **revert** | Undoes an earlier commit |

## Option B: Conventional Commits

| Type | Emoji | Use it for | Example |
| --- | --- | --- | --- |
| `init` | 🎉 `:tada:` | The first commit, or the scaffold setup | `:tada: init: adapt scaffold to <project>` |
| `feat` | ✨ `:sparkles:` | Something new | `:sparkles: feat(report): add Finance page` |
| `fix` | 🐛 `:bug:` | Correcting an error | `:bug: fix(dax): exclude fees from Items Sold` |
| `docs` | 📚 `:books:` | Documentation, context and rules | `:books: docs(context): add minutes of the 2026-12-03 meeting` |
| `test` | 🧪 `:test_tube:` | Tests | `:test_tube: test(model): check revenue against the accounting close` |
| `perf` | ⚡ `:zap:` | Performance | `:zap: perf(model): remove high-cardinality columns` |
| `refactor` | ♻️ `:recycle:` | Reorganizing, with the same results | `:recycle: refactor(dax): reuse base measures` |
| `style` | 👌 `:ok_hand:` | Code formatting only | `:ok_hand: style(dax): format measures` |
| `build` | 📦 `:package:` | Dependencies | `:package: build(scripts): update fabric-cicd` |
| `ci` | 🧱 `:bricks:` | Workflows and pipelines | `:bricks: ci: run BPA on pull requests` |
| `chore` | 🔧 `:wrench:` | Settings and maintenance | `:wrench: chore: ignore Power BI cache files` |
| `raw` | 🗃️ `:card_file_box:` | Data, configuration files and parameters | `:card_file_box: raw: update holidays file` |
| `cleanup` | 🧹 `:broom:` | Removing unnecessary code | `:broom: cleanup(dax): remove commented-out code` |
| `remove` | 🗑️ `:wastebasket:` | Deleting files or features | `:wastebasket: remove(report): delete old Overview page` |
| `revert` | 💥 `:boom:` | Undoing an earlier commit | `:boom: revert: undo new calendar` |
| `security` | 🔒️ `:lock:` | Security | `:lock: security(model): restrict stores by role` |

Always use the scope to say which part changed: `model`, `dax`, `report`, `theme`, `context`, `agents`, `skills`, `scripts`.

## Rules

- **Breaking change: add `!`.** For anything that can break a report or a query, such as renaming or deleting a table, column or measure. List the affected reports in the body. Example: `measures!: rename Revenue to Invoiced Revenue` (option A) or `refactor(dax)!: rename Revenue to Invoiced Revenue` (option B)
- **When numbers change, say so in the body**, with the value before and after. Aggregated values only.
- **One subject per commit.** Model, measures and report in separate commits whenever each one works on its own.
- Short first line. Details go in the body.
- The emoji is optional: decide as a team.
- Never include secrets or personal data.

## Source

Option B comes from [Conventional Commits](https://www.conventionalcommits.org) and [padroes-de-commits](https://github.com/iuricode/padroes-de-commits) (MIT License), with Power BI examples. Option A keeps the same format and replaces the types.

To check messages automatically, see the `commit-msg` hook in [`.claude/hooks/`](../.claude/hooks/README.md).
