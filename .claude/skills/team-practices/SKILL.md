---
name: team-practices
description: How work is done in this repository, from the request to the evidence. Agrees on a short spec, waits for the review, builds on a branch, tests, documents and closes with a report of what was and was not verified. Use at the start of any development on a semantic model or report (feature, change, bug fix, refactor), to write or update a spec, to implement one, to check whether a task is finished, or to settle the team conventions of a new project. Load it before the other skills.
---

# Team practices

The other skills know **how** to build. This one decides **what happens, in which order, and when it is finished**.

**Who wins when two texts disagree:** `AGENTS.md` and `CONVENTIONS.md`, then this skill, then any other, including those loaded later.

## What we do not negotiate

| | In practice |
|---|---|
| **Agree first** | The spec says what will change. If the work goes another way, the spec changes first, and someone agrees |
| **Look, then ask** | The files answer most questions. Ask about decisions, not about what you can read |
| **Do not invent the business** | A missing definition, key or access rule is an open question |
| **Small and complete** | Everything the request needs, and nothing else. In the style that is already there |
| **Leave the rest alone** | Changes that were already in progress, and old problems, are mentioned and not touched |
| **Show it** | "Saved without errors" proves that it was saved |

## Which skill for which work

| Work | Skill |
|---|---|
| Adapt this scaffold to the project | `scaffold-setup` |
| Meeting transcript, briefing or document → approved rules | `transcript-to-minutes` |
| Metric definitions, catalog, traceability | `bus-matrix` |
| Tables, relationships, columns, security, sources | `data-modeling` |
| Calendar table | `calendar-table` |
| Measures, calculated columns, calculation groups | `dax-measures` |
| Checking that numbers are right | [testing rules](./references/testing-and-delivery-rules.md) + `semantic-model-authoring` (Microsoft) |
| Slow measures, queries or visuals | `dax-performance` |
| Renaming or deleting, "who uses this?" | `impact-analysis` |
| Copilot, data agents, natural-language questions | [ai-readiness](../data-modeling/references/ai-readiness.md) of `data-modeling` + `semantic-model-authoring` (Microsoft) |
| Deciding what a report should look like | [report rules](./references/report-rules.md) and [patterns](./references/report-patterns.md) + `powerbi-report-cli` (Microsoft) |
| Colors, fonts, theme file | `report-theme` |
| HTML cards and tables, SVG in native tables, simple Deneb charts from templates | `html-deneb-visuals` |
| Custom executive visuals in Deneb with Vega | `dashboard-premium-powerbi` |
| Editing PBIR pages, visuals, filters, bookmarks | [report rules](./references/report-rules.md) + `powerbi-report-cli` (Microsoft) |
| Quality review of model and report | `model-audit` |
| Publishing, refreshing, CI/CD | [delivery rules](./references/testing-and-delivery-rules.md) + `fabric-cli-core` and `fabric-cli-powerbi` (Microsoft) |
| Project documentation | `model-documentation` |

The skills marked (Microsoft) are installed separately: see [microsoft-skills](./references/microsoft-skills.md). Optional tools from the community: [community-skills](./references/community-skills.md).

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

## From the request to the end

```mermaid
flowchart LR
    R[Request] --> S[Spec: Draft]
    S -->|a person approves| B[Build: In progress]
    B --> T[Check and test]
    T -->|something fails| B
    T --> D[Document]
    D --> I[Implemented]
    B -.->|the plan changes| S
```

**Too small for a spec?** A typo, a color, a description. If the person agrees, skip it and write "waived" in the final report.

### The spec

A spec is one page that someone can approve in five minutes.

1. **Is there one already?** Look in `docs/specs/`. Update it if the intention is the same. If the intention is different, it is a new spec.
2. **Read the code.** The model and the report affected, what depends on them, and which rules apply. Only read: nothing is edited, refreshed or published in this phase.
3. **Ask what is missing,** two or three questions at a time:
   - What will someone be able to do or decide that they cannot today?
   - Where does the data come from, and which rules apply to it?
   - What cannot change?
   - Which result would convince you that it works?
4. **Write it** with the [template](./references/spec-template.md), in `docs/specs/<short-feature-name>-<yyyymm>.md`.
5. **Stop.** Give the link, the summary and the open questions, and say that nothing was built yet. Building needs a yes.

A good spec:

- names real files, tables and measures;
- separates what you confirmed from what you suppose;
- numbers its open questions (`O1`, `O2`), so that people can answer "O2: yes";
- admits its exceptions to the team rules, with the reason;
- has a few acceptance checks with concrete values, **one of them about something that must stay the same**;
- has no code and no list of tasks.

### The build

1. **Is it approved?** If it is a draft, or an open question changes the solution, ask before starting. Then `Status: In progress`.
2. **Take note of the current state:** changes that are not yours, and the numbers that must stay the same.
3. **Work on a branch, in the files.** The repository is the truth, and the workspace is a copy. If a tool keeps changes in memory, make sure they reach the files.
4. **Check:** the BPA scripts if the project has them, and `model-audit` for what you changed. Fix what is yours, report what is old.
5. **Test** with the [testing rules](./references/testing-and-delivery-rules.md).
6. **Document** with `model-documentation`: what it does, not what it was supposed to do.
7. **Close the spec:** `Implemented` only if every acceptance check passed or really does not apply. Anything else is still `In progress`, with the reason.

**A check that fails is information.** Never turn off the rule, relax the test or edit the expected value to make it pass.

### Keeping the spec true

Change it, with a line in its change log, when it is approved, started, finished or abandoned; when the scope, the solution or a check changes; when a question is answered or appears; and when a test shows something that nobody expected.

## Definition of done

Finish every task with this, even the small ones. "Not run" is an acceptable answer. A check that you skipped and did not mention is not.

```markdown
**Result:** <what is different now, in one sentence>
**Changed:** <files and objects, or "nothing, only read">
**It is now in:** <files / open in Desktop / published in which workspace>
**Spec:** <link and status, or "waived">

| Check | Passed / failed / not run / n/a | How I know |
|---|---|---|
| Only what was planned changed | | <Git diff> |
| It opens, and nothing is in error | | |
| The numbers match a source outside the model | | <measure, filter, both values> |
| What had to stay the same did | | |
| It follows the team rules | | <which ones> |

**Not verified:** <what, and why>
**I also noticed:** <problems found and not touched>
**Needs an answer:** <open questions and assumptions>
```
