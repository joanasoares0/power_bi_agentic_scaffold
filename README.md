# Power BI Agentic Scaffold

A starting point for Power BI projects built together with AI agents (Claude Code, GitHub Copilot or similar). It proposes a folder structure and gives you generic templates, skills and scripts to adapt.

**This is a base, not a finished setup.** Nothing here knows your business, your data or your workspace, and you do not need all of it:

1. **Select** what your team needs, and delete the rest.
2. **Adapt** each item you keep to your project: templates, skills and scripts.
3. **Develop** the semantic model and the report on top of that base.

## How context flows

An agent is only as good as the context it gets. Project knowledge moves through layers, from raw to approved:

```mermaid
flowchart LR
    A["context/bronze<br/>raw information"] -->|"transcript-to-minutes"| B["context/silver<br/>clean, approved"]
    B -->|"proposed update,<br/>you approve"| C["AGENTS.md<br/>rules in force"]
    C --> D["Specs, model<br/>and report"]
```

| Layer | What goes there | Rule |
| --- | --- | --- |
| **Bronze** (`context/bronze/`) | All the initial information, as it arrived: briefings, meeting transcripts, documents | Never edited |
| **Silver** (`context/silver/`) | What was decided, cleaned and structured: minutes, definitions, bus matrix, measure catalog | Every rule points to its source, and a person approves it |
| **`AGENTS.md`** | The rules the agent follows in every conversation | Updated from silver, only with approval |

The [`transcript-to-minutes`](.claude/skills/transcript-to-minutes/SKILL.md) skill takes bronze to silver and then proposes the changes to `AGENTS.md`. Run it again whenever new information arrives, so that `AGENTS.md` stays current. It handles meeting transcripts, briefings and other documents.

To see the whole flow, follow the example: [raw transcript](<context/bronze/example/2026-12-03 Kickoff - cinema performance report.md>) → [minutes](<context/silver/example/2026-12-03 Kickoff - cinema performance report - minutes.md>) → [bus matrix](context/silver/example/bus-matrix.md) and [measure catalog](context/silver/example/measure-catalog.csv) → [`AGENTS.md`](AGENTS.example.md) → [spec](docs/specs/example/spend-per-head-202612.md) → [documentation](docs/project/example/README.md).

> Do not commit confidential or personal data to bronze if the repository is public or widely shared.

## Structure

```text
.
├── AGENTS.template.md         Business rules and way of working for the agent
├── AGENTS.example.md          The same structure, filled in for a fictional company
├── CONVENTIONS.template.md    How the team builds: naming, measures, filters
├── ATTRIBUTIONS.md            Credits and tools
├── .mcp.json                  Power BI MCP server: local, by default
├── .env.example               Target workspace and authentication
├── .claude/skills/            Generic skills, one folder per skill
├── .claude/hooks/             Suggested hooks and guardrails, not active by default
├── .github/                   Commit and pull request templates, workflows and their shared setup
├── context/
│   ├── bronze/                Raw project information
│   ├── silver/                Clean, approved information
│   └── open_topics.md         Unresolved questions, with owner and status
├── docs/
│   ├── mcp-setup.md           MCP servers and plugins: what they are and how to choose
│   ├── specs/                 One spec per feature or change
│   └── project/               Project, model and report documentation
├── prompts/                   Reusable prompts: visuals, measures and modeling
├── scripts/                   Quality checks, deployment, refresh and tests
└── src/                       Your PBIP project, and parameter.yml (optional)
```

`AGENTS.example.md` and the `example/` folders in `context/` and `docs/` tell one complete story, about an invented company called Farol Cinemas. Use them as a reference, then delete them. There is no model or report behind them, so the files they mention in `src/` do not exist.

## What is included

### Templates

| Template | Use it to |
| --- | --- |
| [`AGENTS.template.md`](AGENTS.template.md) | Tell the agent about the business, the approved definitions and the golden rules. See it filled in: [`AGENTS.example.md`](AGENTS.example.md) |
| [`CONVENTIONS.template.md`](CONVENTIONS.template.md) | Record the kickoff decisions: Fabric IQ, table names, where measures live, slicers or filter pane |
| [`spec-template.md`](.claude/skills/team-practices/references/spec-template.md), in `team-practices` | Write the spec of a feature or change. Specs are saved in `docs/specs/` |
| [`docs/project/`](docs/project/) | Document the project (`README.md`), each model (`xxx_semantic_model.md`) and each report (`xxx_report.md`) |
| [`context/open_topics.md`](context/open_topics.md) | Track open questions |
| [`prompts/`](prompts/README.md) | Copy a ready prompt for a frequent request: review a page, investigate a wrong number, check the impact of a change |
| [`.github/commit_template.md`](.github/commit_template.md) | Write commit messages in one pattern. The team chooses: by project part (`model`, `measures`, `report`...) or Conventional Commits (`feat`, `fix`...) |
| [`.github/pull_request_template.md`](.github/pull_request_template.md) | Describe a pull request: what changed, impact, validation, screenshots and deployment |

### Skills

| Phase | Skill | What it does |
| --- | --- | --- |
| **0. Setup** | [`scaffold-setup`](.claude/skills/scaffold-setup/SKILL.md) | Interviews the team, then adapts the templates, skills and scripts to the project |
| **1. Process** | [`team-practices`](.claude/skills/team-practices/SKILL.md) | Runs the work as spec → review → implement → test → document |
| | [`transcript-to-minutes`](.claude/skills/transcript-to-minutes/SKILL.md) | Bronze → silver → proposed update to `AGENTS.md` |
| **2. Modelling** | [`bus-matrix`](.claude/skills/bus-matrix/SKILL.md) | Builds the bus matrix and the measure catalog |
| | [`data-modeling`](.claude/skills/data-modeling/SKILL.md) | Designs, reviews and fixes the star schema |
| | [`calendar-table`](.claude/skills/calendar-table/SKILL.md) | Creates the calendar, with holidays and business days |
| | [`dax-measures`](.claude/skills/dax-measures/SKILL.md) | Creates measures from the approved catalog |
| | [`dax-performance`](.claude/skills/dax-performance/SKILL.md) | Finds why a measure, visual or page is slow, and proves the fix |
| | [`impact-analysis`](.claude/skills/impact-analysis/SKILL.md) | Shows who uses an object before it is renamed or deleted |
| **3. Report** | [`report-theme`](.claude/skills/report-theme/SKILL.md) | Creates and applies the report theme |
| | [`html-deneb-visuals`](.claude/skills/html-deneb-visuals/SKILL.md) | Builds HTML, SVG and simple Deneb visuals from templates |
| | [`dashboard-premium-powerbi`](.claude/skills/dashboard-premium-powerbi/SKILL.md) | Designs custom executive visuals in Deneb with Vega |
| **4. Quality and delivery** | [`model-audit`](.claude/skills/model-audit/SKILL.md) | Audits the model and report, without fixing anything |
| | [`model-documentation`](.claude/skills/model-documentation/SKILL.md) | Generates the project documentation |

Some tasks, such as designing report pages, rely on Microsoft's own skills. They are installed separately: see [microsoft-skills.md](.claude/skills/team-practices/references/microsoft-skills.md). Optional plugins from the community are in [community-skills.md](.claude/skills/team-practices/references/community-skills.md).

### Scripts and workflows

| Script | What it does | Workflow |
| --- | --- | --- |
| [`scripts/bpa/bpa.ps1`](scripts/bpa/bpa.ps1) | Checks models and reports against [best practice rules](scripts/bpa/README.md). **Windows only** | `bpa.yml` |
| [`scripts/deploy.py`](scripts/deploy.py) | Deploys the models and reports in `src/` to a Fabric workspace | `deploy.yml` |
| [`scripts/refresh.py`](scripts/refresh.py) | Refreshes the deployed models | `deploy.yml` |
| [`scripts/test-data.py`](scripts/test-data.py) | Checks that every measure of the deployed models evaluates, and runs the `Tests.Run` function of the models that have one. A model without it gives a warning. Template and instructions: [`scripts/tests/`](scripts/tests/README.md) | `deploy.yml`, or `test-data.yml` to run only the tests |

- `pr-validation.yml` chains them: BPA → deploy, refresh and test → result. **It deploys to the development workspace** on every non-draft pull request to `main` that changes `src/`, `scripts/` or `.github/`, once `src/` has a model or report. Deployments wait for each other, because the workspace is shared. Pull requests from forks only run BPA. A manual run only deploys if you tick `deploy`.
- **To block a merge that fails,** protect `main` and make **`result`** the required check. Only that one: GitHub counts the other jobs as passed when they are skipped.
- **The deployment runs code of the pull request with your credentials.** In a repository where not everyone should have that access, add required reviewers to the `DEV` environment.
- The Python scripts share `scripts/fab_client.py`, and the workflows share `.github/actions/fabric-setup/`. If you keep one of them, keep what it shares.
- `copilot-setup-steps.yml` prepares the environment for the GitHub Copilot cloud agent.

**BPA tools:** Tabular Editor and FAB Inspector are not in this repository. `bpa.ps1` downloads them to `scripts/bpa/_tools/` (about 50 MB) the first time it runs, so that run needs internet access. The folder is in `.gitignore`: do not commit it. The versions are fixed in `bpa.ps1`, with the hash of each download. To update one, change its version, address and hash there.

The scripts and workflows are generic examples of what is possible. Adapt them and test them on your side before relying on them.

### CI/CD options

This scaffold does not impose a deployment process. Microsoft describes [four options](https://learn.microsoft.com/fabric/cicd/manage-deployment), and many teams combine them:

| Option | How it works | How values change per environment | Best for |
| --- | --- | --- | --- |
| [**1. One Git branch per stage**](https://learn.microsoft.com/fabric/cicd/manage-deployment#option-1---definition-based-deployments-from-per-stage-git-branches) | Dev, Test and Prod each have a branch, and pull requests promote changes between them. Deployed with [Git integration](https://learn.microsoft.com/fabric/cicd/git-integration/intro-to-git-integration), `fabric-cicd` or the Fabric APIs | Definitions per stage, variable library, or `parameter.yml` with `fabric-cicd` | Git as the source of truth, with review at each stage |
| [**2. One release commit for all stages**](https://learn.microsoft.com/fabric/cicd/manage-deployment#option-2---definition-based-deployments-from-a-shared-release-commit) | A release tag on `main` triggers a GitHub Actions or Azure DevOps pipeline: the same commit goes to Test and, once approved, to Prod | `parameter.yml` with `fabric-cicd`, custom scripts, or variable library | One tested version for every stage |
| [**3. Deployment pipelines**](https://learn.microsoft.com/fabric/cicd/manage-deployment#option-3---deploy-using-fabric-deployment-pipelines) | Publish to the Dev workspace, then promote from workspace to workspace in the Power BI / Fabric service, or [through its APIs](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines) | [Deployment rules](https://learn.microsoft.com/fabric/cicd/deployment-pipelines/create-rules) over data sources and the parameters defined in Power BI Desktop | Low-code, with no external pipelines |
| [**4. ISVs with many customers**](https://learn.microsoft.com/fabric/cicd/manage-deployment#option-4---cicd-for-isvs-in-fabric-managing-multiple-customerssolutions) | Option 2, with one Prod workspace per customer | Parameters per customer | Software vendors |

What to keep from this scaffold:

- **You deploy with `fabric-cicd`** (possible in options 1, 2 and 4): keep `scripts/deploy.py`. Keep [`src/parameter.yml`](src/parameter.yml) only if values change between environments. The example replaces a parameter called `ServerName` ([documentation](https://microsoft.github.io/fabric-cicd/latest/how_to/parameterization/)).
- **You do not** (e.g. option 3): delete `src/parameter.yml`. `deploy.py` is only useful to publish to the Dev workspace.
- **You use Azure DevOps:** delete `.github/workflows/` and call the scripts from your own pipeline. See the [Azure DevOps tutorial](https://learn.microsoft.com/fabric/cicd/tutorial-fabric-cicd-azure-devops) and [build pipelines for PBIP](https://learn.microsoft.com/power-bi/developer/projects/projects-build-pipelines).
- **The workflows included here deploy to Dev only.** Test and Prod are up to you.

`scaffold-setup` asks which option the team chose, records it in `CONVENTIONS.md` and removes what is not needed.

### Hooks and guardrails

The rules in `AGENTS.md` depend on the agent following them. [`.claude/hooks/`](.claude/hooks/README.md) suggests hooks and permission rules that enforce the most critical ones, with examples: protecting `.env`, confirming before a deployment, keeping bronze untouched. **None is active by default.**

### MCP servers

MCP servers let the agent work on the semantic model directly. **The local server is configured in [`.mcp.json`](.mcp.json)**, for models in Power BI Desktop or in PBIP files. It does not support macOS.

The team chooses at the start of the project: local, remote or none. [`docs/mcp-setup.md`](docs/mcp-setup.md) explains the difference, what the plugins bring and how to set up each option.

- [Power BI MCP servers](https://learn.microsoft.com/power-bi/developer/mcp/mcp-servers-overview): which ones exist and what each one does
- [Power BI Authoring MCP server](https://github.com/microsoft/powerbi-modeling-mcp) (formerly Modeling): the local server
- How to add a server in [Claude Code](https://code.claude.com/docs/en/mcp) or in [VS Code with GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

The names are always `powerbi-authoring-local` and `powerbi-authoring-remote`: `dax-measures`, `AGENTS.template.md` and `docs/mcp-setup.md` use them.

## Getting started

**The quick way:** open the repository with your agent and ask it to run `scaffold-setup`. It goes through the steps 1 and 2 below with you, asking the questions and proposing the changes. To do it by hand, follow the steps.

### 1. Select

Copy this repository and delete what you will not use. For example, a team that does not deploy from code can drop `deploy.py`, `refresh.py`, `test-data.py` and their workflows. `pr-validation.yml` calls `bpa.yml` and `deploy.yml`. If you delete one, remove its job there too, and its lines in the `result` job, or GitHub rejects the workflow. If you remove a skill, also remove it from the tables in `AGENTS.template.md` and `team-practices`.

### 2. Adapt

- [ ] **Agent files:** copy `AGENTS.template.md` to `AGENTS.md` and `CONVENTIONS.template.md` to `CONVENTIONS.md`. Claude Code reads `AGENTS.md` directly from version 2.1.277, so you do not need a `CLAUDE.md`. If you have one, it must import `@AGENTS.md`: otherwise Claude Code reads only the `CLAUDE.md`.
- [ ] **Placeholders:** replace every `<...>` and every row marked *(example)*. The next step can help fill in the business rules.
- [ ] **Skill content:** replace the generic examples with your own tables, rules and standards. Keep each skill in `.claude/skills/<skill-name>/SKILL.md`: in Claude Code, `/skills` lists the ones it found.
- [ ] **MCP server:** choose local, remote or none. See [`docs/mcp-setup.md`](docs/mcp-setup.md).
- [ ] **Workspace:** copy `.env.example` to `.env` and replace `WORKSPACE_DEV` with the name of your development workspace. Change it in `deploy.yml` and `test-data.yml` too.
- [ ] **Scripts:** review the BPA rules in `scripts/bpa/` (some contradict the skills: `scaffold-setup` lists them), and the item types that `deploy.py` publishes.
- [ ] **CI/CD:** decide how changes reach each environment, and delete what you do not use. See [CI/CD options](#cicd-options).
- [ ] **GitHub:** to use the workflows, create a `DEV` environment and the `AZURE_CREDENTIALS` secret.

### 3. Load the context

1. Put the briefings, transcripts and documents in `context/bronze/`.
2. Run `transcript-to-minutes`, then check and approve the result in `context/silver/`.
3. Review and approve the proposed changes to `AGENTS.md`. Do this every time silver changes.
4. Record what is still undecided in `context/open_topics.md`.

### 4. Develop

1. Save your Power BI project as PBIP in `src/`.
2. Settle the kickoff decisions in `CONVENTIONS.md`.
3. Define the metrics with `bus-matrix`.
4. For each feature: write the spec, review it, implement, test and document.

To run the Python scripts from the repository root:

```bash
pip install -r scripts/requirements.txt
az login
fab auth login --azure-cli

python scripts/deploy.py
python scripts/refresh.py
python scripts/test-data.py
```

To run the quality check, in PowerShell on Windows:

```powershell
.\scripts\bpa\bpa.ps1 -src @('.\src')
```

## Credits

This scaffold builds on the work of Rui Romano, Ana Leticia Sampaio and other members of the Power BI community. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md).
