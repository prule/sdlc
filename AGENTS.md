# Engineering Standards

These rules apply to all work in this repository, by every agent. This file is the short index;
the detail lives in `standards/` (how we build) and `domain/` (what things mean). Read the relevant
documents before planning, writing or reviewing.

## Stack
- **Java 25** (records, sealed types, pattern matching, virtual threads where they simplify) ·
  **Spring Boot 3.x** (Web, Data JPA, Bean Validation) · **Gradle** (Kotlin DSL).
- **Database:** H2 in-memory is the default local/demo runtime (no profile). PostgreSQL is the tested
  and production target (`postgres` profile). Tests run on the target database:
  persistence logic on PostgreSQL via Testcontainers; H2 tests only prove the default runtime wiring
  (`standards/testing.md` §3). Schema changes are
  Flyway migrations in `src/main/resources/db/migration`, one set compatible with both; never edit an
  applied migration.
- **Commands:** `./gradlew build` (compile, test, lint) · `./gradlew test` ·
  `./gradlew openApiGenerate` · `./gradlew bootRun` (H2) · `npm ci` once for the OpenAPI bundler.

## How we build — `standards/`
- **[clean-architecture.md](standards/clean-architecture.md)**: layers point inward; domain has no
  Spring/JPA; values are always bound in queries.
- **[openapi.md](standards/openapi.md)**: contract-first, split by domain, success envelope, HAL links,
  paging; controllers implement generated interfaces.
- **[error-handling.md](standards/error-handling.md)**: one `@RestControllerAdvice`, RFC 7807, the
  code↔status table, correlation ids.
- **[security.md](standards/security.md)**: public API (no auth), transport, input, rate limiting, secrets.
- **[clean-code.md](standards/clean-code.md)**: small classes, naming, immutability, review smells.
- **[testing.md](standards/testing.md)**: useful tests for every requirement, the per-layer pyramid,
  database tests on the target database (Testcontainers), production framework wiring.
- **[formatting.md](standards/formatting.md)**: google-java-format via Spotless, applied by the
  pre-commit hook. Agents never format; they build with `-x spotlessCheck`.

## What things mean — `domain/`
- **[glossary.md](domain/glossary.md)**: the ubiquitous language. Use these terms in use cases,
  specs, and class and method names.
- **[business-rules.md](domain/business-rules.md)**: durable rules (read-only, paging, search
  matching, …) that every capability must respect.
- **[bounded-contexts.md](domain/bounded-contexts.md)**, **[actors-and-personas.md](domain/actors-and-personas.md)**,
  **[overview.md](domain/overview.md)**: what lives where, and who the users are.

When a change introduces a new term or a durable rule, record it in `domain/` as part of the change.

## Conventions
- Constructor injection only; immutable where practical; validate at the boundary.
- Contract-first: change `src/main/resources/openapi/` before controller code.
- Conventional Commits. Work on a branch; PRs target `develop`.
- Commit every `reports/sessions/` report and `retrospectives/` record with the change.

## Verify

All of these must pass:

- `./gradlew build -x spotlessCheck`, with Docker running for Testcontainers

## Process

One backlog item at a time, on a branch `feat/<item-slug>` from an up-to-date `develop`. The items are in
[`BACKLOG.md`](BACKLOG.md). The OpenSpec change is named `b-<n>-<item-slug>`.

Run all eight steps in one go, from the user's prompt to the merged PR, without pausing between steps.
Stop and ask only when you cannot go on without the user:

- a review finding is a real trade-off with no clear answer in the docs (fix the clear ones, then ask about the rest);
- the item's outcome is ambiguous, or meeting it needs a change of scope the item does not call for;
- CI or a check fails and you cannot find the cause.

A finding you choose not to fix is not a reason to stop: give the reason in the retro.

The `openspec-*` skills say to stop: `openspec-propose` ends after planning and waits for a new
request, and `openspec-update-change` asks before each edit. This process overrides both. A prompt to
do a backlog item is the user's request for all eight steps, so when propose is done, go straight on
to apply without waiting, and make update edits without asking.

1. **Propose**: the user prompts with the item from `BACKLOG.md`. Set it to **In progress**. Run
   `/openspec-propose` with it to write `openspec/changes/<change>/` (proposal, design, spec deltas,
   tasks). You choose the design, within `standards/`, `domain/` and the profile (`.claude/sdlc-profile.md`).
   Every "We know it's done when" check must map to a spec scenario.
   `openspec validate <change> --strict` must pass.
2. **Apply**: run `/openspec-apply-change` to work the tasks; done when every task you can do before the
   PR is ticked, every scenario has a passing test and Verify passes.
3. **Review**: run all three on the change since `develop`:
   - `/openspec-verify-change`: does the code match the change's specs, design and tasks?
   - `/ponytail:ponytail-review`: is it correct, safe, tested and minimal?
   - `/code-review`: does it follow `standards/`, the engineering rules and the profile's code-review checklist, and achieve the item's outcome?
4. **Fix**: fix every finding from any review (or record in the retro why not), and rerun Verify. If a
   fix changes the behaviour, update the change's spec deltas and tasks to match
   (`/openspec-update-change`).
5. **Draft PR**: commit (Conventional Commits), push, and open a draft PR so CI runs on it. Tick the change's CI
   task once the PR's checks are green; archive needs every task ticked.
6. **Archive**: run `/openspec-archive-change` so the spec deltas merge into `openspec/specs/` and the
   change moves to `openspec/changes/archive/`.
7. **Retro**: run `/ponytail:ponytail-debt`, then write `retrospectives/b-<n>-<item-slug>.md` with the
   five sections in [`retrospectives/README.md`](retrospectives/README.md).
8. **PR**: set the backlog item to **Done** with its PR, commit the archived change, the updated specs
   and the retro, push, fill in the PR body from `.github/pull_request_template.md` and mark the PR
   ready. Once the checks are green on
   the last commit, squash-merge it (`gh pr merge --squash`). Check before merging; never merge on red.

A change that alters no behaviour (docs, dependencies, tooling) needs no backlog item: use a `chore/` or
`docs/` branch and a PR, and pass Verify.

The [sdlc-pipeline](https://github.com/prule/sdlc-pipeline) plugin's agents and gates built the earlier
use cases. New work doesn't use them, but the process above still reads the plugin's profile
(`.claude/sdlc-profile.md`) for implementation rules and the code-review checklist.

## Engineering rules

Follow the engineering rules, loaded here from `docs/rules/`. Say so before deviating. `standards/` refines them for this project; where they differ, `standards/` wins.

If your tool does not expand the `@` lines below, open and read each of those files before you start.

@docs/rules/rules/core.md
@docs/rules/rules/security.md
@docs/rules/rules/operations.md
@docs/rules/rules/testing.md
@docs/rules/rules/docs.md
@docs/rules/rules/subsystems.md
@docs/rules/rules/data.md
@docs/rules/rules/jvm.md

`docs/rules/` is vendored from github.com/prule/engineering-rules. **Never edit it here.** Change it upstream, then pull with `git subtree pull --prefix docs/rules https://github.com/prule/engineering-rules.git main --squash`. A PR that pulls it gets a merge commit, not a squash, so the `git-subtree-split` line survives for the next pull.

## Deviations from the rules

- PRs target `develop`, as above.

## Not yet aligned with the rules

These predate the engineering rules. They are gaps to close, not choices; do not copy them.

- No `./run` script, `.editorconfig`, `renovate.json` or `sonar-project.properties`; CI calls Gradle directly.
- No `gradle/libs.versions.toml`: versions are in `build.gradle.kts`.
- No Markdown formatter, and Actions are pinned by tag, not digest.
