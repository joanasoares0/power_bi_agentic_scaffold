# How a pull request is validated

> **This is an example to start from, for teams on GitHub.** Using it is optional. With Azure DevOps or another tool, take only the ideas. Before using it, the team reviews every part: triggers, workspace, identity and access, approvals, and what blocks. See [CI/CD options](../README.md#cicd-options).

[`pr-validation.yml`](../.github/workflows/pr-validation.yml) answers one question: **can this pull request be merged into `main`?** It checks the files, publishes them to the development workspace, tests them there, and gives one answer, in a check called `result`.

## The logic

```mermaid
flowchart LR
    A["<b>changes</b><br/>is there anything<br/>to validate?"] -->|yes| B["<b>bpa</b><br/>best practices,<br/>only reads files"]
    B -->|passed| C["<b>deploy</b><br/>publish, refresh, test<br/>in the DEV workspace"]
    A --> D["<b>result</b><br/>did everything that<br/>was needed pass?"]
    B --> D
    C --> D
```

The order goes from cheap to expensive: a pull request that fails the best practices never reaches the shared workspace.

| Job | What it does | Fails when |
| --- | --- | --- |
| `changes` | Decides whether to validate, and whether to deploy | It cannot read the repository |
| `bpa` | Calls [`bpa.yml`](../.github/workflows/bpa.yml): Tabular Editor on the models and FAB Inspector on the reports | A rule that blocks is broken. By default none does: the team chooses them in the setup. [Which ones we recommend](../scripts/bpa/README.md#recommended-to-block) |
| `deploy` | Calls [`deploy.yml`](../.github/workflows/deploy.yml): `deploy.py`, then `refresh.py`, then `test-data.py` | Something is not published, a refresh fails, a measure gives an error, or a test of `Tests.Run` fails |
| `result` | Compares what was needed with what happened | Something that was needed did not end in success |

### What runs in each case

| Case | `bpa` | `deploy` | `result` |
| --- | --- | --- | --- |
| Draft | No | No | Does not run |
| Nothing changed in `src/`, `scripts/` or `.github/` | No | No | Passes |
| There is no model or report in `src/` yet | No | No | Passes |
| Normal pull request | Yes | Yes | Passes only if both do |
| From a fork, or from Dependabot | Yes | No, with a warning | **Passes without the deployment and the tests** |
| Started by hand | Yes | Only if `deploy` is ticked | Passes if what ran did |

For a fork or Dependabot, look for the warning. If the change matters, test it from a branch of this repository before merging.

### Why it is built this way

- **`result` exists because GitHub counts a skipped check as passed.** If `bpa` fails, `deploy` is skipped, and would look green. `result` always runs and knows the difference between "not needed" and "did not get there".
- **There is no `paths` filter in the trigger.** A required check that never starts stays pending and blocks the merge for good. So the workflow always starts, and `changes` decides.
- **The comparison is with `main`:** GitHub checks out the result of the merge, and `changes` compares it with its first parent.
- **One deployment at a time.** The workspace is shared, so `deploy.yml` and `test-data.yml` use the same lock, and the others wait in line. While they wait, the workspace has the version of another pull request.
- **One bad model does not hide the others.** `refresh.py` and `test-data.py` go through all of them, and fail at the end with the complete list.

## Set it up

Done once, by an administrator. Until then, `deploy` fails at the sign-in.

**1. An identity for the pipeline, in Azure and Fabric**

1. Register an application in Microsoft Entra ID. Note its client ID and tenant ID. Do not create a password (client secret).
2. In the application, open **Certificates & secrets > Federated credentials** and add one for GitHub Actions: this repository, entity type **Environment**, name `DEV`.
3. In the Fabric admin portal, allow service principals to use the Fabric APIs, and the setting for running queries on semantic models through the REST API.
4. Give the application access to the development workspace, enough to publish (Contributor or higher).

> **The subject must match exactly.** GitHub uses `repo:OWNER/REPO:environment:DEV`. Repositories created, renamed or transferred after 15 July 2026 use IDs too: `repo:OWNER@OWNER-ID/REPO@REPO-ID:environment:DEV`. If the sign-in fails, compare the subject in the error message with the one in Azure ([documentation](https://docs.github.com/actions/reference/security/oidc)).

**2. In GitHub**

1. **Settings > Environments:** create `DEV`, with the **variables** `AZURE_CLIENT_ID` and `AZURE_TENANT_ID`. They are identifiers, not passwords.
2. In the same place, add **required reviewers** if not everyone who can push should be able to publish: the deployment runs the code of the pull request with this identity.
3. Protect `main` and require the check **`result`**, and only that one.
4. If the workspace is not called `WORKSPACE_DEV`, change it in `deploy.yml` and `test-data.yml`.

**No password is stored.** In each run, GitHub proves to Azure which repository and environment is asking (OIDC), and gets a token that expires. That token lasts about an hour, like the time limit of the job: if you raise the limit in `deploy.yml`, a long run may need to sign in again before the tests.

**3. If you already used an older version of this scaffold**

The secret `AZURE_CREDENTIALS` is no longer used. **Before the next deployment**, create the federated credential (part 1) and the two variables in `DEV` (part 2): without them, `deploy.yml` and `test-data.yml` fail at the sign-in. When a run has signed in, delete the `AZURE_CREDENTIALS` secret in GitHub, and the client secret in Azure if nothing else uses it.

## When it fails

Open the job that failed, not `result`: `result` only says which one it was.

| What you see | Usual reason | What to do |
| --- | --- | --- |
| `bpa` failed | A rule that blocks | Fix the object. Do not change the rule to get past it |
| `deploy` failed in "Sign in to Azure" | The federated credential does not match, or the variables are missing | See the note about the subject, above |
| "Publish" failed | No access to the workspace, or an invalid file | Open the project in Power BI Desktop. Check the access |
| "Refresh" says `still running after` | The model needs more time. The refresh was not cancelled | Check it in the service. Raise `REFRESH_TIMEOUT_MINUTES` under `env:` in `deploy.yml` |
| "Refresh" failed for another reason | Source, credentials of the data source, or gateway | Open the refresh history of the model |
| "Test" says `The tests did not finish` | The model is not in the workspace, or the identity cannot query it. With row-level security, a service principal never can | [Data tests](../scripts/tests/README.md#good-to-know) |
| "Test" says `Test failed` | A number is not the expected one | Investigate the number before touching the test |
| `deploy` is waiting | Another run has the workspace, or a reviewer must approve | Wait, or approve |

A failure leaves the workspace as it is: nothing goes back to the previous version.

## What a green result does not prove

- **That the model and the report follow the best practices.** By default, every rule only warns: read the warnings of `bpa`.
- **That the numbers are right,** unless `Tests.Run` compares them with a value from outside the model. A model without it only gives a warning.
- **That people see only their own data.** Row-level security is tested with a real user of each role.
- **That the report looks right.** Nobody opened a page.
- **That a report was checked,** if it is not in the PBIR format: `bpa.ps1` skips it with a warning.

## Prove it before trusting it

A check that never failed proves nothing. After the setup, on a test branch:

- [ ] **Sign-in:** run `test-data.yml` by hand. It signs in and publishes nothing.
- [ ] **Publish:** open a pull request with a small change and see it in the workspace.
- [ ] **Model rules:** give the two columns of a relationship different types. `bpa` must pass with a warning, or fail if the team made `RELATIONSHIP_COLUMNS_SAME_DATA_TYPE` block.
- [ ] **Report rules:** make a visible page taller than 720. `bpa` must pass with a warning, or fail if the team made `ENSURE_PAGES_DO_NOT_SCROLL_VERTICALLY` block.
- [ ] **Measures:** break a measure. "Test" must fail and say which one.
- [ ] **Blank is not zero:** add a test to `Tests.Run` that expects `0` from `BLANK ()`. It must fail.
- [ ] **Security:** with "Test as role" in the service, check one user of each role, and one with no mapping, who must see nothing.
- [ ] **The gate:** with any of these failures, the merge button must be blocked.
