# Subsystem rules

Build once what many features share.

## Subsystems: every repo

- The subsystems: idempotency keys, error mapping, pagination, `ETag` checks, authorisation, the outbox, sagas, the outbound HTTP client (timeouts, retries, circuit breaker), feature-flag links, the web API client and offline sync.
- Never implement one inside an endpoint, handler or component. First read the project's `docs/subsystems.md` and search the code.
- If it is missing, build it before the feature, in its own commit, with tests and a line in `docs/subsystems.md`: name, entry point, usage. This is in scope.
- Build only what the first caller needs, behind an interface a second can use unchanged.
- Stop and ask only for a decision these rules and the ADRs do not settle, such as a new datastore or message broker.
- `CLAUDE.md` links to `docs/subsystems.md`.

## Subsystems: sagas

- One business operation that changes more than one service or external system is a saga, never a distributed transaction (XA). Inside one database, use one transaction.
- Prefer an orchestrator to choreography. It saves the saga's step in the same transaction as the outbox message, and resumes after a crash.
- Every step is idempotent and has a timeout. Every step has a compensating action, except one that cannot be undone, which goes last.
- A failed compensation retries as `operations.md` says.
- Show callers the unfinished state (`PENDING`), never early success.
- Tests fail each step in turn and assert the compensated state, and restart the orchestrator between steps.

## Subsystems: JVM

- Each is a package under `platform`, which the domain never imports.
- ArchUnit fails code outside a subsystem's package that uses its tables or headers (`Idempotency-Key`).
- A custom Spectral rule fails a `POST` in `openapi.yaml` with neither an `Idempotency-Key` header nor an `x-idempotency-exempt` reason.
