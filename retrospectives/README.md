# retrospectives

One record per backlog item, written at step 7 of the process in [`CLAUDE.md`](../CLAUDE.md) and
committed with the item's PR.

- **File name:** `b-<n>-<item-slug>.md`.
- **Format:** five sections, with "None" under a section that has nothing to report:
  - **Caught by review**: each finding from `/openspec-verify-change`, `/ponytail:ponytail-review` and
    `/code-review`, and how it was fixed, or why it was not.
  - **Surprises**: each failed check or bug found while building, with its cause, or "cause unknown".
  - **Spec drift**: each place the code had to differ from the proposed specs, design or tasks, and why.
  - **Shortcuts taken**: each `shortcut:` comment the item added (`/ponytail:ponytail-debt` lists
    them), with its file, its limit and when to upgrade.
  - **Lessons**: what to do differently next time.
- **Acting on lessons:** a lesson that comes back is a rule or doc that isn't working. Fix that input
  (`CLAUDE.md`, `openspec/config.yaml`, `standards/`, the profile, or the engineering rules upstream) in a PR, not the code.

## Earlier records

The `<YYYY-MM-DD>-<change-name>.md` files are from the sdlc-pipeline runs that built the earlier use cases. The
rest of this page describes them.

One record per `/sdlc-pipeline:build-use-case` run (`/build-ticket` before the pipeline moved into the
[sdlc-pipeline](https://github.com/prule/sdlc-pipeline) plugin), written by the orchestrator at the end of the run — including
runs that stop at a gate, escalate, or abort. They are the pipeline's memory: what the review gates
caught, why it happened, and what to change so it doesn't happen again.

- **File name:** `<YYYY-MM-DD>-<change-name>.md`, e.g. `2026-10-03-add-movie-search.md`. A second
  run of the same change on the same day gets `-2`, `-3`, …
- **Format:** the plugin's
  [retrospective template](https://github.com/prule/sdlc-pipeline/blob/main/templates/retrospective.md). Front matter for the run's facts, then the gate log, failed
  reviews, standards violations, other defects, and deduplicated recommendations.
- **Source:** each gate agent (`spec-reviewer`, `qa`, `senior-dev`) ends its report with a
  *Run-log findings* block (root cause and recommendation per finding); the orchestrator adds the
  human gate decisions, loop counts and escalations, and links the run's session report.

### Using them

- **After a run:** read the Recommendations. Adopt the worthwhile ones (edit the target file in a
  PR) and tick them with the PR number.
- **Every few runs:** scan the recent records for findings marked *recurs*. A finding that keeps
  coming back is a standard, rule or agent instruction that isn't working — fix the input, not the
  code.
- Records are committed with the change they describe, so the history of the pipeline and of the
  product stay together.
