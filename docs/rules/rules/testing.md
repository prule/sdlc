## Testing: every repo

- Test behaviour through the public interface. Name each test for the rule it protects: `rejects_transfer_when_balance_insufficient`.
- One reason to fail per test: arrange, act, assert, with the assert in the test body, never hidden in a helper.
- Cover the boundaries and the error paths, not only the happy path.
- Many fast tests of the logic, few wiring tests, a handful of end-to-end journeys.
- Deterministic: no real clock, network, sleeps or shared mutable state.
- Prefer fakes to mocks. Double only what you do not own or what is slow; never double your own domain objects. Mock only when the interaction is the requirement ("charged exactly once").
- Every fake has a contract test, written against the port, run against the fake and the real adapter. When they differ, fix the fake.
- Never chase a coverage number. The Sonar gate's 80% applies to new code only.

## Testing: JVM

- ArchUnit tests enforce that the domain imports no Spring, Jakarta or Jackson.
- Prefer test slices (`@WebMvcTest`, `@JooqTest`); one `@SpringBootTest` smoke test. Integration tests use Testcontainers with real Postgres, never H2.

## Testing: web

- Vitest for units; Playwright e2e written as Screenplay (tasks and questions, no locators in test bodies).

## Testing: Python

- Tests use pytest and its fixtures, never `unittest`.
