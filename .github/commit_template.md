# Commit messages

Based on [Conventional Commits](https://www.conventionalcommits.org) and adapted from [padroes-de-commits](https://github.com/iuricode/padroes-de-commits) (MIT License) for Power BI projects.

## Format

```text
:emoji: type(optional scope): short description

Optional body: what changed, why, and its impact on existing measures and reports.

Optional footer: Refs #123, Reviewed-by: Name
```

| Part | Rule |
| --- | --- |
| `:emoji:` | Recommended. The code (`:sparkles:`) or the emoji itself (✨) |
| `type` | One of the types below |
| `(scope)` | Optional. The area affected: `model`, `dax`, `report`, `theme`, `context`, `agents`, `skills`, `scripts` |
| `!` | Optional, before the colon. A breaking change, e.g. a renamed or deleted measure that reports use |
| `description` | A short summary of what was done. Details go in the body |

Example: `:sparkles: feat(dax): add Average Ticket measure`

## Types

| Type | Emoji | Use it for | Power BI example |
| --- | --- | --- | --- |
| `init` | 🎉 `:tada:` | The first commit of the project | `:tada: init: initial commit` |
| `feat` | ✨ `:sparkles:` | Something new | `:sparkles: feat(report): add Finance page` |
| `fix` | 🐛 `:bug:` | Correcting an error | `:bug: fix(dax): exclude fees from Items Sold` |
| `docs` | 📚 `:books:` | Documentation, context and rules only | `:books: docs(context): add minutes of the steering meeting` |
| `test` | 🧪 `:test_tube:` | Adding or changing tests | `:test_tube: test(model): check revenue against the accounting close` |
| `perf` | ⚡ `:zap:` | Performance | `:zap: perf(model): remove high-cardinality columns` |
| `refactor` | ♻️ `:recycle:` | Restructuring without changing any result | `:recycle: refactor(dax): reuse base measures` |
| `style` | 👌 `:ok_hand:` | Code formatting only, such as DAX indentation | `:ok_hand: style(dax): format measures` |
| `build` | 📦 `:package:` | Dependencies | `:package: build(scripts): update fabric-cicd` |
| `ci` | 🧱 `:bricks:` | Workflows and pipelines | `:bricks: ci: run BPA on pull requests` |
| `chore` | 🔧 `:wrench:` | Settings and maintenance | `:wrench: chore: ignore Power BI cache files` |
| `raw` | 🗃️ `:card_file_box:` | Data, configuration files and parameters | `:card_file_box: raw: update holidays file` |
| `cleanup` | 🧹 `:broom:` | Removing commented-out or unnecessary code | `:broom: cleanup(dax): remove commented-out code` |
| `remove` | 🗑️ `:wastebasket:` | Deleting files or features no longer used | `:wastebasket: remove(report): delete the old Overview page` |
| `revert` | 💥 `:boom:` | Undoing an earlier commit | `:boom: revert: undo the new calendar` |
| `security` | 🔒️ `:lock:` | Security | `:lock: security(model): restrict stores by role` |

**Other useful emojis:** 💄 `:lipstick:` report visuals and theme (`feat`) · ♿ `:wheelchair:` accessibility · 🚚 `:truck:` moving or renaming (`chore`) · 🚀 `:rocket:` deployment · 🚧 `:construction:` work in progress · 🔖 `:bookmark:` version tag.

## Recommendations

- One type per commit. If two apply, consider two commits.
- Keep the first line very short: the original guide suggests up to 4 words after the type. Put the details in the body.
- Use full links, never shortened ones.
- Never include secrets or personal data.

## Checking messages automatically (optional)

The original repository has a [`commit-msg` hook](https://github.com/iuricode/padroes-de-commits#-validando-commits-com-o-hook-commit-msg) (in Portuguese) that rejects messages outside this format. It is not included here: each team decides whether to install it.
