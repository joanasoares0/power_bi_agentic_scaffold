---
name: team-practices
description: Runs Power BI development as spec, review, implement, test and document, with a short development spec as the contract and an evidence-based report at the end. Use to start or plan a feature, change, bug fix or refactor of a semantic model or report, to write or update a spec, to implement an approved spec, or to close a task with a definition of done. Also use at the start of a project to settle the team conventions. Load it before the domain skills.
---

# Team practices

Power BI work starts from a reviewed spec, is built within the team rules, is proven by tests, and leaves the documentation up to date.

- This skill owns the **process**. The domain skills own the **how**.
- `CONVENTIONS.md` (how the team builds) and `AGENTS.md` (business rules and way of working) take precedence over conflicting advice in any skill, including skills loaded later.

## Working principles

- **The spec is the contract.** If the work has to diverge, update the spec and get agreement before building the divergence.
- **Discover before asking.** Inspect the repository, the model metadata and the report definition yourself. Ask only for business decisions and details you cannot retrieve.
- **Never invent business definitions.** Sources, join keys, security rules and metric definitions come from people or data. Record unknowns as open questions.
- **Smallest complete change.** Change only what the request needs, and match the conventions already in place.
- **Preserve unrelated work.** Existing uncommitted changes and pre-existing problems are reported, not touched.
- **Evidence over claims.** A successful save, deploy or script run is not proof that the result is right.

## Which skills to load

| Work | Skill |
|---|---|
| Adapt this scaffold to the project | `scaffold-setup` |
| Meeting transcript, briefing or document → approved rules | `transcript-to-minutes` |
| Metric definitions, catalog, traceability | `bus-matrix` |
| Tables, relationships, columns, security, sources | `data-modeling` |
| Calendar table | `calendar-table` |
| Measures, calculated columns, calculation groups | `dax-measures` |
| Checking that numbers are right | [testing rules](./references/testing-and-delivery-rules.md) + `semantic-model-authoring` (Microsoft) |
| Slow measures, queries or visuals | `semantic-model-authoring` (Microsoft) |
| Copilot, data agents, natural-language questions | `semantic-model-authoring` (Microsoft) |
| Deciding what a report should look like | [report rules](./references/report-rules.md) + `powerbi-report-cli` (Microsoft) |
| Colors, fonts, theme file | `report-theme` |
| HTML cards and tables, simple Deneb charts from templates | `html-deneb-visuals` |
| Custom executive visuals in Deneb with Vega | `dashboard-premium-powerbi` |
| Editing PBIR pages, visuals, filters, bookmarks | [report rules](./references/report-rules.md) + `powerbi-report-cli` (Microsoft) |
| Quality review of model and report | `model-audit` |
| Publishing, refreshing, CI/CD | [delivery rules](./references/testing-and-delivery-rules.md) + `fabric-cli-core` and `fabric-cli-powerbi` (Microsoft) |
| Project documentation | `model-documentation` |

The skills marked (Microsoft) are installed separately: see [microsoft-skills](./references/microsoft-skills.md).

## Project kickoff: settle the conventions

Do this once, before the first table, measure or page.

- [ ] **1.** If `AGENTS.md` or `CONVENTIONS.md` does not exist, propose running `scaffold-setup`, or creating it from the template.
- [ ] **2. Ask the kickoff decisions** in `CONVENTIONS.md`, one at a time, with the options and what each implies:
  - **K1** Will the project be linked to Fabric IQ?
  - **K2** Where measures live. Do not ask: it follows from K1. Yes → in the tables they describe. No → `_Measures`.
  - **K3** Table names: with prefix (`fact_`, `dim_`) or business names.
  - **K4** Will the reports be embedded?
  - **K5** Slicers, filter pane or mixed. If K4 is yes, do not ask: slicers, with no filter pane.
- [ ] **3.** On an existing model or report, first show what it already uses, and propose keeping it.
- [ ] **4.** Record the decision, who made it and the date. If nobody can decide yet, leave `<to decide>` and say which work is blocked.

- **Later, in any task:** if the work depends on a decision still open, ask before starting. If not, go ahead.

## Workflow A: write or update a spec

- [ ] **1. Find an existing spec.** Look in `docs/specs/`. If one covers the request, update it. If several could match, ask which one.
- [ ] **2. Interview.** Start from the request and ask only for what is missing, in small rounds:
  - What outcome is wanted, and which model or report is affected?
  - Which data source, business rules or constraints matter?
  - What must stay unchanged, and how will they know the change works?
- [ ] **3. Understand the code.**
  - Read `AGENTS.md` and `CONVENTIONS.md`, then the affected models and reports and their dependencies.
  - Keep it read-only: no edits, no refresh, no deploy.
  - Compare the current state with the team rules. Existing deviations are context, not part of the change.
  - Record what could not be verified (tool or connection unavailable).
- [ ] **4. Write the spec** from [the template](./references/spec-template.md), at `docs/specs/<short-feature-name>-<yyyymm>.md`, with `Status: Draft`.
- [ ] **5. Hand off.** Link the spec, summarize the change and the open questions, say that nothing has been implemented, and **stop**. Implementation needs a separate go-ahead.

Content rules:

- About one page, in plain language, with real paths and object names.
- Separate confirmed facts from open questions. Resolve the questions that change the approach before finalizing.
- Number the open questions (`O1`, `O2`...) so they can be referenced in comments.
- List any planned deviation from the team rules with its reason, so it can be approved.
- Include a few acceptance checks that prove it works, and **at least one that existing behavior still holds**.
- No code, no task backlog, no extra sections.
- When updating: edit only what changed, update the date and add a change log entry. Never overwrite a spec with a different intent.

## Workflow B: implement an approved spec

- [ ] **1. Review the spec.**
  - No spec? Offer to write one. For a trivial change the person can waive it; record that in the final report.
  - Still Draft, or with open questions that change the approach? Confirm before building.
  - Set `Status: In progress`.
- [ ] **2. Load the domain skills** for the artifacts in scope.
- [ ] **3. Work on a branch**, against the files in the repository. The repository is the source of truth, not the workspace.
  - Make sure changes are persisted to the files and do not stay only in the tool's memory.
- [ ] **4. Quality checks.** Run the project's Best Practice Analyzer, if it has one, and check every new or changed object against the team rules (`model-audit`).
  - Fix the problems you introduced. Report the ones that already existed.
  - **Never suppress a rule, weaken an assertion or change an expected result just to pass.**
- [ ] **5. Test** according to the [testing rules](./references/testing-and-delivery-rules.md), in the development environment when live data is needed.
- [ ] **6. Document** what changed (`model-documentation`). Never describe intended behavior as verified behavior.
- [ ] **7. Update the spec.** Set `Status: Implemented` only when every acceptance check passed or genuinely does not apply. Otherwise leave it In progress, with the blocker written down.

## When to update the spec, not just the code

- It is approved, starts, finishes or is abandoned (say why).
- Scope, approach or acceptance checks change.
- An open question is answered, or a new one appears.
- Tests show a result the spec did not expect.

## Definition of done

End every task with this report. Each check is **passed, failed, not run or n/a**. Never report a skipped check as passed.

```markdown
**Changed:** <files or objects and what changed, or "nothing (read-only)">
**Where it lives:** <e.g. saved to PBIP, not reloaded in Desktop, not deployed>
**Spec:** <link and status, or "waived">

| Check | Result | Evidence |
|---|---|---|
| Scope: only the intended objects changed | | <diff reviewed> |
| Valid: it loads, every reference resolves, no object in error | | |
| Correct: tested against an independent reference | | |
| Usable: formats, descriptions, names, hidden keys | | |
| Team rules | | <rules checked> |

**Not verified:** <what and why, or "none">
**Noticed, not changed:** <side findings, or "none">
**Assumptions and open questions:** <list, or "none">
```
