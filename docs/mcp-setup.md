# MCP servers and plugins

What connects the agent to the Power BI model, which option to choose and how to set it up.

**Default in this repository:** the **local** server, already declared in [`.mcp.json`](../.mcp.json). The team confirms or changes this at the start of the project (`scaffold-setup` asks) and records it in `CONVENTIONS.md`, row "MCP server".

## The concepts

| Concept | What it is | Example |
| --- | --- | --- |
| **MCP server** | The **tools**: a program that lets the agent read and change the model | Power BI Authoring MCP server |
| **Skill** | The **instructions**: a text that teaches the agent how to do a task | `dax-measures` |
| **Plugin** | A **package** you install in the agent. It can bring skills, MCP servers or both | `powerbi-authoring` |

A plugin is always installed on your computer, but the MCP server it brings can be local or remote.

## One server, several names

"Power BI Modeling MCP" and "Power BI Authoring MCP" are **the same Microsoft product**. Authoring is the current name. The old one survives in the repository, the package and the plugins.

| Name you may see | What it is |
| --- | --- |
| Power BI Authoring MCP server | The product |
| `powerbi-modeling-mcp` | The repository and the package of the local server. Also the name the Microsoft plugins and the VS Code extension give to the server |
| `powerbi-authoring-local`, `powerbi-authoring-remote` | The names **this project** uses, so that nobody confuses the two |
| `powerbi-authoring` | A **plugin**, not a server |

## Local or remote

The same server, running in two places:

| | Local | Remote (Microsoft calls it "hosted") |
| --- | --- | --- |
| **Where it runs** | On your computer | At Microsoft |
| **Model open in Power BI Desktop** | Yes | No |
| **PBIP or TMDL files** | Yes | No |
| **Model published in Fabric** | Yes | Yes |
| **macOS** | **Not supported** | Yes |
| **Installation** | Node.js 18 or later. Downloaded on first use | None |
| **Sign-in** | Only to connect to Fabric | Always, with the Microsoft account |
| **State** (checked on 2026-12-30) | Generally available | Preview |

"Local" says where the server **runs**, not what it can **reach**: the local server can also change a published model.

## Which one to choose

| Situation | Choose |
| --- | --- |
| Working in Desktop or in the PBIP files of this repository, on Windows | **Local** (default) |
| Working only on models published in Fabric | Remote |
| On a Mac | Remote, or no MCP: the agent edits the TMDL files |
| MCP is not allowed in the company | None: the agent edits the TMDL files |

**Microsoft recommends the remote server** whenever the environment allows it, because there is nothing to install or update. This scaffold starts with the local one for another reason: the work is done in the files of the repository, and the remote server cannot reach them.

**Choose one, not both.** Microsoft advises against registering the two at the same time: the tools overlap and the agent may pick the wrong one. If team members need different ones, each person turns off the project's server and adds their own (see below).

## Set up

### Local (default)

1. Install [Node.js](https://nodejs.org) 18 or later.
2. Open the repository in Claude Code and approve `powerbi-authoring-local` when asked.
3. Read the [license terms](https://github.com/microsoft/powerbi-modeling-mcp/blob/main/EULA.txt). The server only works after you authorize the agent to accept them.
4. Check with `/mcp` that it is connected.
5. Open the `.pbip` in Desktop and ask: "Connect to '<file name>' in Power BI Desktop".

### Remote

First, a Fabric administrator must turn on the tenant setting **Users can use the Power BI Model Context Protocol server endpoint**. Without it, the sign-in fails.

For the whole team, replace the content of `.mcp.json`:

```json
{
  "mcpServers": {
    "powerbi-authoring-remote": {
      "type": "http",
      "url": "https://api.fabric.microsoft.com/v1/mcp/powerbi/authoring"
    }
  }
}
```

For one person only, e.g. on a Mac: reject `powerbi-authoring-local` when Claude Code asks, and run:

```bash
claude mcp add --transport http powerbi-authoring-remote https://api.fabric.microsoft.com/v1/mcp/powerbi/authoring
```

Then sign in through `/mcp`.

### No MCP

Delete `.mcp.json`. The skills also work on the files, but the DAX is not validated against the model.

### Other agents

`.mcp.json` follows the Claude Code format. For GitHub Copilot, see [MCP servers in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers) or use Microsoft's [extension](https://aka.ms/powerbi-modeling-mcp-vscode). Keep the names above where you can choose them.

## Microsoft plugins

| Plugin | MCP server it brings | Essential here? |
| --- | --- | --- |
| `powerbi-authoring` | The **local** one | Yes, for its skills |
| `fabric-skills` | The **remote** one, and others for Fabric | Optional |

- Both plugins call their server `powerbi-modeling-mcp`.
- **`powerbi-authoring` with this `.mcp.json`:** Claude Code recognizes the same command and connects only once, with the name in `.mcp.json`.
- **`fabric-skills` with the local server:** you end up with both. Turn off the one you do not need in `/mcp`.
- What each plugin contains and how to install it: [microsoft-skills](../.claude/skills/team-practices/references/microsoft-skills.md).

## Safety

- **Before any change, check which model is connected.** The repository is the source of truth: a change to a published model must also reach `src/`.
- **No hook in this repository confirms changes to published models.** Protect them with permissions in the workspace.
- **To only read:** add `"--readonly"` to the `args` of the local server. This also blocks changes in Desktop.
- **Data:** what the server reads (structure and query results) goes to the AI model. Follow the privacy rules in `AGENTS.md`.
- **Version:** `@latest` always downloads the newest version. It is not fixed here because the `powerbi-authoring` plugin also uses `@latest`, and Claude Code only recognizes the two as one server when the command is the same. Without that plugin, replace it with a version number (e.g. `@1.0.2`), so that everyone uses the same one.

## Sources

- [Power BI MCP servers](https://learn.microsoft.com/power-bi/developer/mcp/mcp-servers-overview)
- [Power BI Authoring MCP server: hosted or local](https://learn.microsoft.com/power-bi/developer/mcp/power-bi-authoring-mcp)
- [Repository of the local server](https://github.com/microsoft/powerbi-modeling-mcp)
- [Microsoft plugins](https://github.com/microsoft/skills-for-fabric)
- [MCP in Claude Code](https://code.claude.com/docs/en/mcp)
