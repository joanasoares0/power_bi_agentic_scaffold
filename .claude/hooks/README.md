# Suggested hooks and guardrails

The golden rules in `AGENTS.md` depend on the agent following them. The guardrails here enforce the most critical ones.

**Nothing in this folder is active.** These are examples: choose what your team needs, adapt it and test it before relying on it. `scaffold-setup` can do this with you.

## What we suggest

| Priority | Guardrail | How | Example |
| --- | --- | --- | --- |
| **1** | Never read `.env`, never edit `scripts/` | Permission rules (`deny`) | `settings.example.json` |
| **1** | Confirm before `deploy.py`, `refresh.py` and the Fabric CLI (`fab`) | Permission rules (`ask`) | `settings.example.json` |
| **1** | Confirm before changing a published model through the remote MCP server | Claude Code hook, before the action | `confirm_remote_model_change.py` |
| **1** | Block commits with `.env`, `cache.abf`, `localSettings.json` or files over 10 MB | Git hook | `git/pre-commit` |
| **2** | Never edit existing files in `context/bronze/` | Claude Code hook, before the action | `protect_bronze.py` |
| **2** | Check that report JSON is still valid after each edit | Claude Code hook, after the action | `validate_json.py` |
| **2** | Remind the agent to propose an `AGENTS.md` update when `context/silver/` changes | Claude Code hook, after the action | `remind_agents_update.py` |
| **3** | Check the commit message against the team's pattern | Git hook | `git/commit-msg` |

Start with priority 1. Add the others when the problem they solve shows up.

## How to turn them on

You need Python 3 for the Claude Code hooks, and Claude Code 2.1.295 or later for `onFailure`.

### Permission rules and Claude Code hooks

1. Copy `settings.example.json` to `.claude/settings.json`, or merge it if that file already exists. Remove what you do not want.
2. Check the Python command. The example uses `python`, as on Windows. On macOS or Linux it is often `python3`. If the team mixes systems, each person can keep the `hooks` part in `.claude/settings.local.json`, which should not be committed.
3. Check the name of the remote MCP server with `/mcp`, and adjust the `matcher`. Look at the names of its tools and operations too, and adapt the patterns in `confirm_remote_model_change.py`.
4. Open `/hooks` to confirm they were loaded, and test each one: for example, ask the agent to edit a file in `context/bronze/`.

### Git hooks

Each person runs this once per clone, from the repository root:

```bash
git config core.hooksPath .claude/hooks/git
```

- Git then ignores the hooks in `.git/hooks`.
- On macOS or Linux, if Git says a hook is not executable: `chmod +x .claude/hooks/git/*`.
- In `commit-msg`, keep only the line of types for the pattern the team chose in [`commit_template.md`](../../.github/commit_template.md).

## Good to know

- **Who they apply to.** Git hooks work with any tool, but each person must turn them on. The permission rules and the other hooks only work in Claude Code. Other agents, such as GitHub Copilot, need their own configuration.
- **Not a complete barrier.** An agent can reach a file in ways the rules do not see, such as a script that opens it. File hooks only see the Write and Edit tools, not changes made by terminal commands. `git commit --no-verify` skips the Git hooks. Keep reviewing the diff, and use workspace permissions for real protection.
- **`scripts/` and the setup.** `scaffold-setup` adapts the scripts at the beginning, so turn on the `scripts/` rule only when the setup is finished. To change a script later, remove the rule first, on purpose.
- **No BPA hook.** The Best Practice Analyzer is slow and only runs on Windows. It fits better in the pull request, where `pr-validation.yml` already runs it.
- **When a hook fails.** The hooks that protect something use `"onFailure": "block"`: if the script breaks or Python is missing, the action is blocked instead of going through.
- **Read-only is stronger than asking.** If nobody should change published models through MCP, do not rely on a hook: give read-only access. Microsoft's Power BI Modeling MCP server has a [`--readonly` option](https://github.com/microsoft/powerbi-modeling-mcp).
- **Hooks run code on your computer.** Read them before turning them on, and review changes to this folder like any other code.

## Reference

- [Claude Code hooks](https://code.claude.com/docs/en/hooks)
- [Claude Code permissions](https://code.claude.com/docs/en/permissions)
- [Git hooks](https://git-scm.com/docs/githooks)
