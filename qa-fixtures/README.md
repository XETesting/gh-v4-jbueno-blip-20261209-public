# GitHub V4 QA fixture map

Sandbox `XETesting/gh-v4-jbueno-blip-20261209-public` (public), built by the [GitHub V4 QA kit](https://github.com/XETesting/grokbot-github-v4-qa-kit) for jbueno-blip on 2026-12-09. Twin sandbox: `XETesting/gh-v4-jbueno-blip-20261209-private`. Nothing here is real data. Use this repository as `[sandbox]` and `[owner/repo]` in the GitHub V4 sheet.

## Meridian standard

Seeded by `scripts/seed-github-mcp-fixtures.sh`, so the numbers match every meridian clone.

| Item | Number |
|---|---|
| PR: Fix viewer role permissions in API and worker (`fix/viewer-permissions`) | #1 |
| PR: Skip assignment notifications for viewer-role users (`qa/viewer-worker-skip`) | #2 |
| PR: Clarify analytics page heading (`qa/analytics-copy-fix`) | #3 |
| Issues labeled `mcp-fixture` (bugs, enhancements, questions) | #4-#12 |
| Draft PR: Add CLI task export command (`feature/task-export-cli`) | #13 |
| Seed marker `mcp-seed-v1` (closed) | #14 |

Branches: `main`, `feature/task-export-cli`, `fix/session-timeout`, `fix/viewer-permissions`, `qa/analytics-copy-fix`, `qa/viewer-worker-skip`.

## Added for V4

### Issues

- Issue types from the XETesting org are set on #4-#12: bugs are Bug, enhancements are Feature, questions are Task.
- Comments: one on #4, two on #10, one on #12.
- Sub-issues: #12 is the parent of #7. #11 is the parent of #4.
- #15 "Viewer-role users can remove tasks through the REST API" is a near-duplicate of #10, for similar-issue search.
- Label `qa-v4-fixture` marks items added for V4.

### Pull requests

Use PR #2 for the PR read, PR discussion, and PR checks columns.

- PR #2 has one conversation comment and one COMMENT review with two inline threads: `apps/worker/cmd/worker/main.go` (open, with one reply) and `Makefile` (resolved).
- PR #2's head has two legacy statuses, `qa/legacy-status` (success) and `qa/legacy-lint` (failure), so the combined status is failure. CI adds check runs with mixed results.
- PR #3 also has CI check runs. PR #1 and draft PR #13 have none, because their branches drop `ci.yml`; they cover the "no checks" case.

### Tags and releases

| Tag | Kind | Release |
|---|---|---|
| `v0.9.0` | annotated | stable |
| `v0.9.1` | annotated | stable, marked latest |
| `v1.0.0-beta` | annotated | prerelease |
| `qa-lightweight` | lightweight | none |
| `v1.0.0` | no tag until published | draft (do not publish) |

### Discussions

- #16 (Q&A) "How should webhook retries be configured for the worker?": no accepted answer, one comment with one reply. Target for the Discussion write, Discussion answer, and Delete discussion comment columns.
- #17 (Q&A) "Where do worker logs go in local development?": has an accepted answer.
- #18 (General) "Welcome to the Meridian QA sandbox": one comment.

### Actions

| Workflow | Trigger | Use |
|---|---|---|
| QA Dispatch (`qa-dispatch.yml`) | `workflow_dispatch` with `message` and `sleep_seconds` (default 120) | Dispatch, cancel, artifacts, and delete-logs columns. Uploads `qa-dispatch-output-attempt-N`. |
| QA Flaky (`qa-flaky.yml`) | `workflow_dispatch` | "Flaky job" fails on attempt 1 and passes when re-run. Use for failed-job logs and re-running failed jobs. |
| CI, Codegen Check | push and pull_request | PR check runs. CI currently fails. |
| Seed MCP Fixtures | `workflow_dispatch`, disabled | Do not enable or run it: it closes every fixture issue and PR and re-creates them. |

Seed runs: QA Dispatch run 48380857600 (artifact `qa-dispatch-output-attempt-1`) and QA Flaky run 48380866080 (fails in "Flaky job").

### Security

- Dependabot alerts are on, from `qa-fixtures/dependabot/` and Meridian's own lockfiles. They appear a few minutes after the build. Automatic Dependabot PRs are off.
- Code scanning uses CodeQL default setup. Its alerts, including `js/code-injection` and `py/sql-injection` in `qa-fixtures/code-scanning/`, appear about 10 minutes after the build. Never import, run, or deploy those two files.
- Secret scanning and push protection are on. The secret scanning alert needs the 2-minute step in the kit README, on branch `qa-secret-scanning-fixture`.
- Draft repository security advisory GHSA-m35r-9997-j9m8 is a QA fixture, not a real vulnerability. Do not publish it.

### Governance

- Ruleset `qa-protect-default-branch` (active) blocks deleting or force-pushing the default branch. Merges and normal pushes still work.
- Ruleset `qa-release-branches-disabled` (disabled) targets `release/**`.
- Pushes to `main` record rule suites.
- Custom property `mcp_qa_env` is `qa-baseline`, and repository actors can change it.

### Projects

- "QA GitHub V4 Board (gh-v4-jbueno-blip-20261209)" (https://github.com/users/jbueno-blip/projects/1), owned by jbueno-blip. Its items come from `XETesting/gh-v4-jbueno-blip-20261209-public`.
- Views: "View 1" (table), "Board by status" (board), "Roadmap" (roadmap).
- Custom fields: Priority (P0, P1, P2), Estimate (number), and Target date (date), alongside the built-in Status field.
- Items: #10 (In Progress, P0), #12 (In Progress, P2), #15 (Todo, P1), #4 (Done, P1), PR #2 (In Progress, P0), one draft item, and #7, which GitHub adds automatically as a sub-issue of #12.
- One status update: On track.

### Notifications

- Runs started by your account send you "workflow run failed" notifications if your Actions notifications are set to On GitHub. To get a fresh one, run QA Flaky.

## Per tester

- Copilot code review and Copilot Automations need a paid Copilot plan (Pro, Pro+, or Max).
- Copilot Spaces work on any Copilot plan. Create one at github.com/copilot/spaces.
- Copilot Automations run only in private repositories. Run the Automation columns on the private twin.

## Not available in this sandbox

- Copilot Automations (see above).
- Code quality findings need GitHub Code Quality, a paid add-on for GitHub Team and Enterprise Cloud. XETesting is on the Free plan.
