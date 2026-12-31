---
name: scaffold-setup
description: Adapts this generic Power BI scaffold to a real project. Reads the whole repository, interviews the team in short rounds, proposes what to keep, adapt or remove, and then customizes the templates, skills, scripts and workflows with approval. Use when starting a project from this scaffold, when the request mentions setup, onboarding, "adapt the scaffold", "customize the skills" or "fill in the templates", or to resume a setup that was left halfway.
---

# Scaffold setup

This repository is a generic base. This skill turns it into **this team's** base: it reads what is here, asks the team what only they know, and adapts each item.

- **The team chooses.** Nobody needs everything. An item nobody will use is removed, not adapted.
- **Never invent an answer.** What the team does not know yet stays marked as `<to decide>` and goes to `context/open_topics.md`.
- **Nothing changes before the plan is approved**, and nothing is deleted without a separate confirmation.
- This skill adapts the scaffold. It does not build the model or the report: that starts afterwards, with `team-practices`.

## Step 1: read the repository

Before asking anything, read the current state:

1. `README.md`, `AGENTS.template.md`, `CONVENTIONS.template.md`, and `AGENTS.md` and `CONVENTIONS.md` if they already exist.
   `AGENTS.example.md` shows what a finished `AGENTS.md` looks like. Its rules belong to a fictional company: never copy them.
2. Every `SKILL.md` in `.claude/skills/`, with its `references/`.
3. `scripts/`, `.github/` and `.env.example`. **Never open `.env`.**
4. `context/bronze/` and `context/silver/`, except the `example/` folders. Answers may already be there.
5. `src/`, if there is already a model or report: names, language, theme, storage mode and where measures live.

Make a list of everything generic that needs a decision:

- placeholders: `<...>`, `[...]`, `<to decide>`;
- rows marked *(example)*;
- example names in the skills (`fact_sales`, `dim_store`, `Invoiced Revenue`...);
- values that belong to another project (workspace names, theme names).

If `AGENTS.md` already exists, this is a **resumed setup**: show what is done and what is missing, and continue from there.

## Step 2: interview the team

- Ask in **short rounds**, one block at a time, with at most four questions each.
- **Do not ask what the files already answer.** Show what you found and ask for confirmation.
- Give options and say what each one implies. Recommend one when there is a clear default.
- "I don't know yet" is a valid answer. Record who can decide.
- Skip a block when an earlier answer makes it irrelevant.

| Block | What to find out | What it customizes |
|---|---|---|
| **1. Scope** | What will the team use from this repository, and what goes: skills, hooks, GitHub, scripts (see block 1 below)? | What is removed, and which of the next blocks are skipped |
| **2. Project** | Company, business, goal, who asked for it, who builds it. New project or existing model? | `AGENTS.md` |
| **3. Tools** | Which AI agent? Who has Power BI Desktop, and on Windows? Is there a Fabric workspace? Which MCP server: local (default), remote or none (see block 3 below)? | `.mcp.json`, `CONVENTIONS.md`, `AGENTS.md` |
| **4. Conventions** | The kickoff decisions K1 to K5, language, formats, page size, way of working, who approves. Will people ask questions with Copilot or a data agent? Commit messages: option A (by project part) or B (`feat`, `fix`...) of `.github/commit_template.md`? | `CONVENTIONS.md`, `commit_template.md`, commit messages in the skills |
| **5. BPA rules** | Which rules block a merge, and which only warn? For each conflict below: does the rule change, or does the team's choice? | `scripts/bpa/*.json`, `CONVENTIONS.md`, `model-audit` |
| **6. Privacy and security** | Is there personal data? Which law applies? Minimum group size? Row-level security? Is the repository public? | Golden rules, `.gitignore`, what may go in bronze |
| **7. Business rules** | Is there a briefing, a transcript or a document? If so, use `transcript-to-minutes` instead of asking for definitions one by one | `AGENTS.md` |
| **8. Report** | Brand, pages, audiences, common filters. Are custom visuals (HTML Content, Deneb) allowed, and does the administrator permit them? Which visual style? Which limits count as good, attention and bad for each KPI? | `AGENTS.md` ("Status thresholds"), `CONVENTIONS.md` ("Custom visuals", "Visual style"), `report-theme`, `html-deneb-visuals`, `dashboard-premium-powerbi` |
| **9. Quality and delivery** | Data tests? Which environments? Which CI/CD option (see block 9 below)? | `CONVENTIONS.md`, `scripts/`, `src/parameter.yml`, `.github/workflows/` |
| **10. Guardrails** | Which hooks and permission rules from `.claude/hooks/README.md`? Recommend priority 1. Which operating systems does the team use? | `.claude/settings.json`, `.claude/hooks/` |

### Block 1: choose what the team will use

Always the first block. Nobody should answer questions about something they are going to delete.

First show what exists, in plain words: one line per item, using "Usually needed when" from Step 3. Then ask about the four groups:

| Group | Ask | If the answer is no |
|---|---|---|
| **Skills** | Which of these tasks will the team do with the agent? Show them by phase, as in "Skills" of `README.md` | Remove the skills nobody will use. `team-practices` stays, and `scaffold-setup` stays until the end |
| **Hooks** | Should some rules be enforced, or is it enough to have them written? All, some or none of `.claude/hooks/README.md` | None: remove `.claude/hooks/`, and skip block 10. Some: remove only the others |
| **GitHub** | Is the code on GitHub? If so, does the team want its workflows to come from this repository? | Not on GitHub: remove `.github/`, but first move `commit_template.md` to `docs/`, because it works with any Git platform. On GitHub without these workflows: remove `workflows/`, `actions/` and `dependabot.yml`, and keep the two templates. In both cases, `docs/pr-validation.md` goes too |
| **Scripts** | Which will the team run, by hand or in a pipeline: quality check (`bpa/`), deployment and refresh, data tests? | Remove those nobody will run. Without `scripts/bpa/`, skip block 5. Without any, remove `scripts/` |

- **Scripts and GitHub are separate choices.** The scripts also run by hand or from another platform. The workflows do not run without the scripts they call.
- **Check what depends on each removal,** and show it before the team confirms:
  - `bus-matrix` goes: `dax-measures` needs another approved source for the measures, such as the spec.
  - `deploy.py`, `refresh.py`, `test-data.py`, `fab_client.py` or a workflow goes: see block 9.
  - Any other skill goes: search for its name in the skills that stay.
- **Some answers only come later:** custom visuals in block 8, CI/CD in block 9. Mark those items as "to confirm in block N", and do not guess.
- "I don't know yet" means **keep**, recorded as open.

Close the block with the list **Keep / Remove / To confirm**, and ask if it is right. Nothing is deleted yet: the list goes into the plan of Step 3, and the removals are the first group of Step 4. From here on, skip every question about an item that goes.

### Block 3: choose the MCP server

Read `docs/mcp-setup.md` first. Do not assume the team knows what an MCP server or a plugin is: explain it in one or two sentences, show the "Local or remote" table and ask:

1. Where will the model be changed: in Desktop or the PBIP files, or directly in Fabric?
2. Does anyone work on a Mac? The local server does not support it.
3. Does the company allow MCP servers, and the model's data to reach the AI model?
4. Which Microsoft plugins will be installed? `fabric-skills` brings the remote server with it.

Then, with the answers:

- **Recommend local**, the default, unless the answers point elsewhere. Choose one, not both.
- **Record the choice** in `CONVENTIONS.md`, row "MCP server", with any exception (e.g. who is on a Mac).
- **Remote or none:** change or remove `.mcp.json` as described in `docs/mcp-setup.md`, and adjust "Tools" and "Tool routing" in `AGENTS.md`.

### Block 5: settle the BPA rules before building

The rules in `scripts/bpa/` are the general ones of Microsoft and FAB Inspector, and some contradict the skills and the conventions. Its `README.md` says which were changed here. Left alone, they flag work that follows the team's own rules. Settle them now, right after the conventions, before the first table or page exists. Skip this block only if the team removes both `scripts/bpa/` and `bpa.yml`.

| Rule | Where it conflicts | Ask | If the team keeps its choice |
|---|---|---|---|
| `ENSURE_PAGES_DO_NOT_SCROLL_VERTICALLY` | Flags pages taller than 720. `CONVENTIONS.md` also offers 1920 × 1080 | Which page size? | Replace `720` with the chosen height |
| `INTEGER_FORMATTING` | Accepts only `#,0`, `#,0.0`, or formats with `$` or `%`. The skills also use `#,0.00` | Which format for money? | Add the approved format to the rule |
| `VISIBLE_OBJECTS_NEED_A_DESCRIPTION` | Flags every visible object with no description. `model-audit` (COL07) asks only where the meaning is not obvious. A **warning** | Describe everything, or only what is not obvious? | Everything: change COL07. Only what is not obvious: accept the warnings |
| `PERCENTAGE_FORMATTING` | Accepts only `#,0.0%;-#,0.0%;#,0.0%`. The skills use `0.0%` | Which format for percentages? | Replace the accepted format |
| `FIRST_LETTER_OF_OBJECTS_MUST_BE_CAPITALIZED` | Flags `fact_` and `dim_` | Follows from K3. Only option A conflicts | Leave tables with those prefixes out of the rule |
| `ENSURE_TABLES_HAVE_RELATIONSHIPS` | Flags `_Measures` | Follows from K2. Only a `_Measures` table conflicts | Leave `_Measures` out of the rule |
| `ENSURE_THEME_COLOURS` | Flags any fixed color (`#hex`) in a visual. The Deneb templates have some. It is a **warning**: it shows up, and does not fail the pull request | Are Deneb visuals used? | Keep it as a warning and accept those findings. If no custom visuals are used, change `logType` to `error` |
| `PROVIDE_FORMAT_STRING_FOR_MEASURES` | Flags measures with no format. Color, status and HTML measures (`Type = Presentation`) return text and have none. Also a **warning** (`Severity` 2) | Are there Presentation measures? | Keep it as a warning. If there are none, change `Severity` to `3` |
| `ENSURE_ALTTEXT` | Disabled, while `model-audit` (REP09) asks for alt text | Is alt text required? | If yes, enable the rule. If not, remove REP09 |

- **Ask what should block a merge, in a round of its own.** Every rule starts as a warning. Show the lists in "Recommended to block" of `scripts/bpa/README.md`, and ask one question per group:
  1. **Model rules:** for each of the three groups recommended, block or only warn? Say what a warning would let through.
  2. **Report rules:** should any of the candidates block?

  To make a rule block: `Severity` `3` in the model rules, `logType` `error` in the report rules. **Only what the team chose may block.** The others stay as warnings, never disabled or deleted, and a rule with no answer is also recorded as open. Do not change the recommended list: it is the record of what was proposed.
- This table lists the known conflicts. **Compare the remaining rules** with `CONVENTIONS.md` and the skills too, and add what you find.
- Only include the rows that really conflict with the answers already given.
- Record each decision in `CONVENTIONS.md`, row "BPA rules", with the reason. Apply it in Step 4, in the rule **and** in `model-audit` if it has the same check.
- Changing a rule here is a team decision about its standard. It is never a way to get past an error later.

### Block 9: choose the CI/CD

None is mandatory. The scripts and the GitHub workflows here are **one example to start from**, not a recommendation: the right process depends on the architecture, the platform and the tools of the team. Say this before asking, and never present them as ready to use.

Show the four options in "CI/CD options" of `README.md`, plus manual publishing, and ask:

1. Which option, or combination?
2. Which tool deploys: deployment pipelines, Git integration, `fabric-cicd` or the Fabric APIs? From GitHub, Azure DevOps or neither?
3. Which values change between environments, and where: deployment rules, `src/parameter.yml` or a variable library?

Then, with the answers:

- **Record the choice** in `CONVENTIONS.md`, row "CI/CD".
- **`src/parameter.yml`:** it only works with `fabric-cicd`. Put it in the plan as **Remove** if the team does not deploy with `fabric-cicd`, or if no value changes between environments. Otherwise, adapt it.
- **`deploy.py`, `refresh.py` and `.github/workflows/`:** in the plan, remove those the choice makes unnecessary. `scripts/fab_client.py` goes only when `deploy.py`, `refresh.py` and `test-data.py` have all gone. `.github/actions/fabric-setup/` goes only when no workflow uses it. `pr-validation.yml` calls `bpa.yml` and `deploy.yml`. If one of them goes, remove its job there too, with every `needs` and line of the `result` job that points to it: otherwise GitHub rejects the whole workflow.
- **Review what stays with the team, one item at a time:** what starts it, which workspace it changes, which identity it uses and with what access, who approves, what blocks, and what happens when it fails. What nobody has reviewed is recorded as open, not as ready.
- **Another platform** (e.g. Azure DevOps): the workflows do not run there. Use them only as a reference for the steps, and remove them once the team has its own pipeline.
- **If the team has not decided:** record it as open, and remove nothing.

The removals follow Step 4: listed, confirmed and only then deleted.

## Step 3: propose the plan

Show one table and wait for approval:

| Item | Keep / Adapt / Remove | What changes | Depends on |
|---|---|---|---|

Start from the list agreed in block 1, updated with the later answers. Go through every item:

| Item | Usually needed when | What to adapt |
|---|---|---|
| `team-practices` | Always | Workflow steps the team does differently |
| `transcript-to-minutes` | There are meetings, briefings or documents | Minutes format, language, privacy law |
| `bus-matrix` | More than a handful of measures, or several people defining them | Catalog columns, CSV separator |
| `data-modeling` | The team builds or changes the model | Naming (K3), data types, storage mode, sources |
| `calendar-table` | There is no shared date table at the source | Period, language, holidays, fiscal year, weekend |
| `dax-measures` | Measures are created through a modeling MCP | Where measures live (K1, K2), catalog or spec as the source |
| `report-theme` | The team builds reports | Color tokens, fonts and `report-theme.json` |
| `dax-performance` | Always recommended | Tools available: DAX Studio needs Windows |
| `impact-analysis` | Always recommended | Whether the model is shared with other workspaces, and whether the team uses `fab` |
| `html-deneb-visuals` | Native visuals are not enough (block 8) | Palette, templates, allowed visuals. If only one of HTML or Deneb is allowed, remove the templates of the other. If none is, keep only the SVG template: it needs no custom visual |
| `dashboard-premium-powerbi` | The team wants custom executive visuals in Deneb **and** Deneb is allowed (block 8) | Visual style, colors, type |
| `model-audit` | Always recommended | Rules that do not apply, severities. If custom visuals are not allowed, keep REP15 and remove REP16 |
| `model-documentation` | There is a handover, or documentation is required | Sections, language |
| `.mcp.json` | The team uses an MCP server | Local or remote, version, read-only (block 3) |
| `scripts/bpa/` | Someone can run Windows, or CI uses a Windows runner | The rules settled in block 5 |
| `deploy.py`, `refresh.py` | Deploying from code to Fabric | Item types, workspace, authentication |
| `src/parameter.yml` | Optional. The team deploys with `fabric-cicd` **and** values change between environments. If not, remove it (block 9) | Parameter names and the value per environment. The keys (`DEV`, `PRD`) must match `ENVIRONMENT` in `.env` and in the workflows. No secrets |
| `test-data.py`, `scripts/tests/` | The team deploys to Fabric. It checks that every measure evaluates, with nothing to write. `Tests.Run` adds the team's own tests | Whether tests are required (`REQUIRE_TESTS`), and who writes the first ones. See `scripts/tests/README.md` |
| `.github/workflows/` | The code is on GitHub | Workspace, environment, triggers. `pr-validation.yml` deploys on every pull request that changes `src/`, `scripts/` or `.github/`: ask whether the team wants that, and who can approve it. Then ask an administrator to do the setup in `docs/pr-validation.md`: the sign-in to Azure, and `result` as the required check of `main`. If `pr-validation.yml` goes, that document goes too |
| `.github/dependabot.yml` | The code is on GitHub, and someone will review its pull requests | Frequency. Remove the part of `scripts/` if the scripts go |
| `.gitattributes`, `.gitignore` | Always | File types the project adds |
| `.github/pull_request_template.md` | The code is on GitHub | Sections, and the checks the team really runs |
| `.github/commit_template.md` | Always. Without GitHub, it moves to `docs/`: update the links in `CONVENTIONS.md`, `README.md` and `.claude/hooks/` | Keep only the chosen option. With option B, convert every message suggested in the skills (search for `commit` in `.claude/skills/`), and the types in the `commit-msg` hook if it is used |
| `.claude/hooks/` | The team wants rules enforced, not only written | Python command, limits. Remove the examples nobody chose |
| `docs/` and `context/` templates | Always | Sections, language |
| `example/` folders and `AGENTS.example.md` | Only as a reference | Remove at the end |

## Step 4: apply, one group at a time

Work on a branch. After each group, show the diff and wait for the go-ahead before the next one.

1. **Removals, first:** nothing that goes needs to be adapted. List the files, ask for confirmation, delete them, and then remove every mention of them in the templates, `README.md`, `.env.example`, the other skills, the hooks and the workflows. The `example/` folders and `AGENTS.example.md` are the exception: they are a reference during the setup, and go at the end.
2. **Agent files:** create `AGENTS.md` and `CONVENTIONS.md` from the templates, filled in with the answers. Remove the template block and the rows marked *(example)*.
3. **Skills:** in each skill that stays, replace the example names and rules with the project's. Keep the structure, the gates and the cautions.
   - When an answer already lives in `CONVENTIONS.md`, point to it. Do not copy the rule: two copies diverge.
   - If there is no model yet, leave the example table names, and note that they must be reviewed once the model exists.
4. **Scripts and workflows:** adapt only what was approved. This is the **only** moment when `scripts/` may be changed: after the setup, golden rule 9 protects it.
5. **Settings:** update `.env.example` with the variable names and no real values. The person creates `.env`: never ask for its contents.
6. **README and examples:** rewrite the README for the project. It should no longer describe a scaffold. Keep `ATTRIBUTIONS.md`. Then confirm and delete the `example/` folders and `AGENTS.example.md`, if the team does not want them.
7. **Guardrails, last:** turn on the chosen hooks and rules by following `.claude/hooks/README.md`. They come last because the `scripts/` rule would block point 4. Show the person each one working. Each person runs the `git config` command for the Git hooks on their own computer.

## Step 5: check

- [ ] No `<...>`, `[...]` or *(example)* left, except those recorded as open.
- [ ] No reference to a removed skill, script or folder.
- [ ] Every relative link opens.
- [ ] JSON, YAML and Python files are still valid.
- [ ] No BPA rule contradicts `CONVENTIONS.md` or a skill, except those recorded as open.
- [ ] No workspace, company or theme name from another project.
- [ ] No secret and no personal data in the files.

## What to deliver

1. **Summary:** what was kept, adapted and removed.
2. **Open decisions:** a table **Decision | Who decides | What it blocks**, also recorded in `context/open_topics.md`.
3. **What was not verified**, e.g. scripts that were adapted but not run.
4. **Next step:** load the context with `transcript-to-minutes`, or write the first spec with `team-practices`.
5. Suggest the commit, in the chosen pattern: `:tada: setup: adapt scaffold to <project>` (A) or `:tada: init: adapt scaffold to <project>` (B).

When nothing is left open, propose removing this skill: the scaffold has done its job.
