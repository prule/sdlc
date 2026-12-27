## Security: every repo

- GitHub secret scanning with push protection is on.
- CI fails on a dependency with a known high or critical vulnerability, using the stack's audit command below.
- Never build SQL, a shell command or HTML by joining strings. Use bound parameters, an argument list and the framework's escaping.
- Every request is authenticated unless its endpoint is listed as public. Check authorisation on the server at the use-case boundary, and deny by default. Client-side checks are only for the user interface.
- Scope each credential to the actions and resources one service uses, separately per environment. Never a wildcard permission or a shared admin account.
- The app's database user gets only the tables and verbs it uses. Migrations run as a separate user; the app never runs DDL.

## Security: JVM

- Spring Security OAuth2 resource server with JWT. Check all four of signature, issuer, audience and expiry.
- Every use case has `@PreAuthorize` or an explicit check, and a test proves a caller without the permission gets `403`, or `404` for a resource they may not see.
- CORS is an explicit list of origins. Never `*` with credentials.
- Audit: OWASP `dependencyCheckAnalyze` with `failBuildOnCVSS = 7`.

## Security: web

- Only `VITE_` public values reach the bundle. Never put a secret or an API key with write access in client code.
- Audit: `pnpm audit --audit-level high`.
- Supabase: Row Level Security on every table from the first migration, and a test per policy proving another user cannot read or write the row. The `service_role` key never reaches client code or version control.

## Security: Python

- Audit: `pip-audit`, pinned in the dev group and run with `uv run`.
