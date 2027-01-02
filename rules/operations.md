## Operations: every service

- Logs are structured JSON, one event per line, each with the trace ID. Log the decision and its inputs; never a secret, a token or personal data.
- Log an error once, where it is handled; otherwise let it propagate. Never catch, log and rethrow.
- Request and error logging lives at the edge (a filter or middleware), never in the domain.
- `ERROR` only for what a person must act on, `WARN` for a degraded but working state, `INFO` for business events, `DEBUG` off in production.
- Pass the trace ID (W3C `traceparent`) through every inbound and outbound call.
- Every outbound call has a connect and a read timeout. Never rely on a library's default.
- Retry only idempotent operations, with exponential backoff, jitter and at most 3 attempts per call. Outbox delivery and saga compensation instead retry until they succeed, with capped backoff and an `ERROR` log after 10 failures.
- A call to a system you don't control goes through a circuit breaker with a defined fallback.

## Operations: JVM

- Actuator liveness and readiness groups; readiness fails while a dependency is down. Only `health` is public; secure every other Actuator endpoint.
- Expose the deployed version at `/actuator/info`.
- Micrometer for metrics, OpenTelemetry for traces.
- Resilience4j for circuit breakers and retries.
- `server.shutdown=graceful` with a drain period in `spring.lifecycle.timeout-per-shutdown-phase`.
- Set Hikari's `maximumPoolSize` against the database's connection limit, never the default.

## Operations: web

- An error boundary around each major region (navigation, main content, each significant widget), never only around the whole app.
- An optimistic update rolls back visibly on failure.
- Show when the user is offline and when work is queued.
- Expose `/version.json` with `docs/rules/scripts/write-version.sh`, served `no-cache`, never precached.
