## Tools

- **build**: Gradle Kotlin DSL with the wrapper committed and every version in `gradle/libs.versions.toml`. `./run <task>` calls `./gradlew <task>`.
- **format**: Spotless with ktfmt for Kotlin and google-java-format for Java.
- **markdown**: Spotless `flexmark()` on `*.md`.
- **lint**: detekt for Kotlin; Error Prone and PMD for Java. CPD fails at 100 duplicated tokens, excluding tests and generated code.
- **null-safety**: Kotlin's types, never `!!`. Java: JSpecify `@NullMarked` in every `package-info.java`, with NullAway at error level.
- **coverage**: JaCoCo XML from `./gradlew check`.

## JVM service

- Kotlin + Spring Boot + jOOQ + PostgreSQL by default; Java when the project says so.
- Packages are `domain`, `application`, `adapters`, `config` and `platform`.
- Configuration via `@ConfigurationProperties`.

## REST API

- Contract first: generate server interfaces from `openapi.yaml` (`interfaceOnly: true`). CI lints it with Spectral and diffs it with oasdiff. Commit generated code; CI regenerates it and fails on a diff.
- Every error is RFC 9457 Problem Details with a stable `type`, mapped from domain errors in a `@RestControllerAdvice`. Never let a framework exception, stack trace or SQL reach the client.
- `400` for malformed input, `422` for a broken domain rule. `404` for a resource the caller may not see, `403` for a forbidden action on a visible one.
- Version in the path (`/api/v1`). A breaking change is a new version.
- Never return an unbounded collection: paginate with `page`, capped `size` and `sort` (`sort=-createdAt`). Return total items and pages, `next` and `prev` in `_links`.
- Every aggregate table has a `version` column, checked and incremented on each update. A `GET` returns it as an `ETag`; an update without a matching `If-Match` gets `412`.
- Every POST takes an `Idempotency-Key`, one per user intent, reused on retries, unless a repeat is harmless (`subsystems.md`). Replay the stored response; `409` while the first is in flight and `422` for a different body.
- `_links` (Spring HATEOAS `linkTo`) list only the actions the resource's state and the caller's permissions allow. A feature flag adds or omits a link.
- Validate request DTOs with `jakarta.validation`; never expose domain entities as JSON.
