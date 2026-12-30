# Microsoft skills used with this set

These skills are **installed, not copied into the repository**. The team's own skills cover the process and the business rules; Microsoft's cover the technical detail.

- `AGENTS.md`, `CONVENTIONS.md` and the team rules win whenever they disagree with a Microsoft skill.
- If one is missing and the task needs it, say so and give the install command. Do not improvise its content.

## Essential

| Task | Skill | Comes from |
|---|---|---|
| Model and DAX: create, change, test, make faster, prepare for Copilot | `semantic-model-authoring` | Plugin `powerbi-authoring` |
| Reports (PBIR): plan, design, edit, preview, publish | `powerbi-report-cli` | Plugin `powerbi-authoring` |

## If the team uses the Fabric CLI (`fab`)

| Task | Skill | Comes from |
|---|---|---|
| Authentication, workspaces and items | `fabric-cli-core` | Repository `microsoft/fabric-cli` |
| Models, reports, refresh, DAX queries, gateways | `fabric-cli-powerbi` | Repository `microsoft/fabric-cli` |

## Optional, according to the project

| Area | Task | Skill | Plugin |
|---|---|---|---|
| CI/CD | Connect workspaces to GitHub or Azure DevOps | `git-integration-operations-cli` | `fabric-skills` |
| CI/CD | Promote between dev, test and prod | `deployment-pipelines-authoring-cli` | `fabric-skills` |
| CI/CD | Values for each environment | `variable-library-cli` | `fabric-skills` |
| Data preparation | Dataflow Gen2 and Power Query M | `dataflows-cli` | `fabric-skills` |
| Data preparation | Warehouse and Lakehouse SQL endpoint | `sqldw-cli` | `fabric-skills` |
| Data preparation | Bronze, Silver and Gold architecture | `e2e-medallion-architecture` | `fabric-skills` |
| Fabric IQ | Business questions over existing models and reports | `fabriciq` | `fabric-iq` or `fabric-skills` |
| Fabric IQ | Context and query templates for Data Agents | `context-authoring-cli` | `fabric-iq` |
| Fabric IQ | Create and query ontologies | `ontology-cli` | `fabric-skills` |
| Governance | Domains, labels, certification | `onelake-catalog-cli` | `fabric-skills` |
| Governance | Find items in any workspace | `search-consumption-cli` | `fabric-skills` |

- Install only what the project needs. Fabric IQ skills matter when decision K1 in `CONVENTIONS.md` is yes.
- `fabric-skills` does **not** include `powerbi-report-cli`: reports always need `powerbi-authoring`.
- **Plugins also bring MCP servers:** `powerbi-authoring` the local one, `fabric-skills` the remote one. See `docs/mcp-setup.md`.
- List checked on 2026-12-30. It changes often: confirm in the repositories.

## Install

In Claude Code or GitHub Copilot CLI:

```text
/plugin marketplace add microsoft/skills-for-fabric
/plugin install powerbi-authoring@fabric-collection
```

Optional plugins, only if needed:

```text
/plugin install fabric-skills@fabric-collection
/plugin install fabric-iq@fabric-collection
```

To suggest the plugin to everyone who opens the project in Claude Code, declare it in `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "fabric-collection": {
      "source": { "source": "github", "repo": "microsoft/skills-for-fabric" }
    }
  },
  "enabledPlugins": { "powerbi-authoring@fabric-collection": true }
}
```

The Fabric CLI skills are **not** in these plugins. If the team uses `fab`, copy the folders `fabric-cli-core` and `fabric-cli-powerbi` from `.ai-assets/skills/` in [`microsoft/fabric-cli`](https://github.com/microsoft/fabric-cli) to your personal skills folder (`~/.claude/skills/` in Claude Code).

- Commands and contents change: check the README of each repository.
- Copy a Microsoft skill into the project only for cloud agents or pipelines that cannot install plugins, or to fix a version. Keep its license file with it.
