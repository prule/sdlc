# Process: deliver a backlog item

Read this before you start a backlog item. Paths are from the project's root. The `## Process` section of the project's `AGENTS.md` lists its differences; where the two disagree, the project wins. "Verify" is the check that `AGENTS.md` names.

Work on one item at a time, on a branch `feat/<item-slug>` from an up-to-date `main`. The items are in `BACKLOG.md`. The OpenSpec change is named `b-<n>-<item-slug>`.

Run all eight steps in one go, without pausing between them. Stop and ask only when you cannot go on without the user:

- a review finding is a real trade-off with no clear answer in the docs (fix the clear ones, then ask about the rest);
- the item's outcome is ambiguous, or meeting it needs a change of scope, domain rules or standards that the item does not call for;
- a check fails and you cannot find the cause.

A finding you choose not to fix is not a reason to stop: give the reason in the retro.

The `openspec-*` skills say to stop: `openspec-propose` ends after planning and waits for a new request, and `openspec-update-change` asks before each edit. This process overrides both. A prompt to do a backlog item is the user's request for all eight steps, so when propose is done, go straight on to apply without waiting, and make update edits without asking.

A change that alters no behaviour (docs, dependencies, tooling) needs no backlog item and none of these steps: use a `chore/` or `docs/` branch and a PR, and pass Verify.

## 1. Propose

Set the item to **In progress** in `BACKLOG.md`. Run `/openspec-propose` with it to write `openspec/changes/<change>/` (proposal, design, spec deltas, tasks). You choose the design, within the engineering rules, the project's standards and `openspec/config.yaml`. Every "We know it's done when" check must map to a spec scenario. `openspec validate <change> --strict` must pass.

## 2. Apply

Run `/openspec-apply-change` to work the tasks. Done when every task you can do before the PR is ticked, every scenario has a passing test and Verify passes.

## 3. Review

Run all three on the change since `main`:

- `/openspec-verify-change`: does the code match the change's specs, design and tasks?
- `/ponytail:ponytail-review`: is it correct, safe, tested and minimal?
- `/code-review`: does it follow the engineering rules and the project's standards, and achieve the item's outcome?

## 4. Fix

Fix every finding from any review, or record in the retro why not, and rerun Verify. If a fix changes the behaviour, update the change's spec deltas and tasks to match (`/openspec-update-change`).

## 5. Draft PR

Commit (Conventional Commits), push, and open a draft PR so CI runs on it. Tick the change's CI task once the PR's checks are green; archive needs every task ticked.

CI cannot run when the repo has no workflow for a PR, or when its jobs do not start, for example with "account payments have failed". That is not a failed check, so do not wait for it or try to fix it. Verify is then the gate: run it on the PR's last commit, put the result of each check in the PR, say there that CI did not run, and tick the CI task.

## 6. Archive

Run `/openspec-archive-change` so the spec deltas merge into `openspec/specs/` and the change moves to `openspec/changes/archive/`.

## 7. Retro

Run `/ponytail:ponytail-debt`, then write `retrospectives/b-<n>-<item-slug>.md` with these five sections, and "None" under a section with nothing to report:

- **Caught by review**: each finding from the three reviews and how it was fixed, or why it was not.
- **Surprises**: each failed check or bug found while building, with its cause, or "cause unknown".
- **Spec drift**: each place the code had to differ from the proposed specs, design or tasks, and why.
- **Shortcuts taken**: each `shortcut:` comment the item added, with its file, its limit and when to upgrade.
- **Lessons**: what to do differently next time. A lesson that comes back is a rule or doc that isn't working: fix that file in its own PR, upstream if it is vendored.

## 8. PR

Set the backlog item to **Done** with its PR. Commit the archived change, the updated specs and the retro, and push. Fill in the PR body from `.github/pull_request_template.md` and mark the PR ready. Then stop: the user merges it.

If the project's `AGENTS.md` tells you to merge, squash-merge once the checks are green on the last commit (`gh pr merge --squash --delete-branch`). Never merge on red. If CI could not run, leave the merge to the user.
