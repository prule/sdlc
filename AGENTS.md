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

Before you start a backlog item, read [`docs/rules/process/backlog-item.md`](docs/rules/process/backlog-item.md) and follow it. This project differs in these ways:

- **Branch**: work from `develop`, not `main`. Review the change since `develop`, and open the PR against it.
- **Standards** (steps 1 and 3): these are `standards/`, `domain/` and the profile (`.claude/sdlc-profile.md`), with its implementation rules and code-review checklist.
- **Merge** (step 8): merge the PR yourself, on the terms given there.

The [sdlc-pipeline](https://github.com/prule/sdlc-pipeline) plugin's agents and gates built the earlier use cases.
New work doesn't use them, only the plugin's profile.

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
