# GitHub V4 QA fixture map

This repository is the sandbox for the GrokBot GitHub connector V4 workflow (the "GitHub V4" tab). It is a clone of the meridian standard (`meridian-blind-public-master`: code, branches, and fixture issues and PRs #1-#14) plus the V4 fixtures below. Nothing here is real data. Use `XETesting/grokbot-github-v4-sandbox` as `[sandbox]` and `[owner/repo]` in the sheet.

## Meridian standard

Seeded by `scripts/seed-github-mcp-fixtures.sh`, so the numbers match the other meridian clones.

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

- PR #2 has 4 commits, 6 changed files, one conversation comment, and one COMMENT review with two inline threads:
  - `apps/worker/cmd/worker/main.go` line 140: open, with one reply.
  - `Makefile` line 1: resolved.
- PR #2's head has two legacy statuses, `qa/legacy-status` (success) and `qa/legacy-lint` (failure), so the combined status is failure. It also has 5 CI check runs with mixed results.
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
| CI, Codegen Check | push and pull_request | Existing runs and PR check runs. CI currently fails. |
| Seed MCP Fixtures | `workflow_dispatch`, disabled | Do not enable or run it during QA. It closes every fixture issue and PR and re-creates them. |

Seed runs: QA Dispatch run 48337433136 (success, artifact `qa-dispatch-output-attempt-1`) and QA Flaky run 48337439991 (failed in "Flaky job").

### Security

- Dependabot alerts are on (89 at seed time) from `qa-fixtures/dependabot/` and Meridian's own lockfiles. Automatic Dependabot PRs are off.
- Code scanning uses CodeQL default setup (8 alerts at seed time), including `js/code-injection` in `qa-fixtures/code-scanning/unsafe_eval.js` and `py/sql-injection` in `qa-fixtures/code-scanning/unsafe_query.py`. Never import, run, or deploy those two files.
- Secret scanning and push protection are on. No secret scanning alerts are seeded.
- Draft repository security advisory GHSA-fx72-qrq2-cr52 is a QA fixture, not a real vulnerability. Do not publish it.

### Governance

- Ruleset `qa-protect-default-branch` (active) blocks deleting or force-pushing the default branch. Merges and normal pushes still work.
- Ruleset `qa-release-branches-disabled` (disabled) targets `release/**`.
- Pushes to `main` record rule suites.
- The XETesting org defines the custom property `mcp_qa_env`. This repo has no value set yet.

## Not seeded

- Projects: creating one needs the `project` token scope. The Project write column creates the QA project during a run.
- Copilot code review, Copilot Spaces, and Copilot Automations depend on the Copilot plan and repo settings. Turn on Automations in repo settings first if the plan has them.
- Notifications: GitHub does not notify you about your own actions. The Copilot review and automation columns can create some.
- Secret scanning alerts: there is no safe test secret to commit, and push protection would block one.
- Code quality findings: turn on GitHub Code Quality in repo settings if it is available.
- `mcp_qa_env` value: only org-level actors can set it. An org owner can set it in repo settings.
