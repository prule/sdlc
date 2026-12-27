# Data rules

Load these in a repo with a database.

## Data: every repo with a database

- Every table has its real constraints: `not null`, foreign keys, `check` and `unique`. The database is the last line of defence.
- Index every foreign key and every column a query filters or sorts on.
- Schema changes are migration files in the repo, applied by CI; never change a schema by hand or in a dashboard. Migrations are forward-only; never edit an applied one.
- Zero-downtime: expand, migrate, contract. A rename or drop ships one release after the code that stops using it.
- One repository per aggregate root, returning domain objects. Query logic stays in the repository adapter; callers never build SQL, filters or criteria.
- Transactions belong to the use case, never to a repository call.

## Data: JVM

- jOOQ classes are generated from the Flyway migrations and never leave the repository adapter. Load a whole aggregate in a fixed number of queries; never query inside a loop (N+1).
- `@Transactional` at the use-case boundary, never on a repository.

## Data: web

- Supabase: `supabase gen types typescript` runs in CI and its output is committed; never hand-write table types.
