## Tools

- **build**: pnpm, never `npm` or `yarn`: `"packageManager": "pnpm@<exact>"`, Node pinned in `.node-version`, `pnpm install --frozen-lockfile` in CI. `./run <task>` calls `pnpm run <task>`.
- **format**: Prettier. The pre-commit hook is Husky + lint-staged in place of `.githooks`.
- **markdown**: Prettier.
- **lint**: oxlint. jscpd with `threshold` 0 (an existing repo: today's percentage), excluding tests and generated code.
- **null-safety**: TypeScript `strict` plus `noUncheckedIndexedAccess`. No `any`; use `unknown` and narrow.
- **coverage**: lcov from Vitest.

## TypeScript and web apps

- No default exports unless a framework demands one.
- Validate external data (API responses, env, `localStorage`) with Zod at the boundary.
- Web apps: Vite + React + React Router, Tailwind + shadcn/ui, client-rendered and statically hosted, with every route lazy-loaded. Hashed assets are served `immutable`; `index.html` is served `no-cache`.
- State: Zustand for UI state, Dexie for local data, TanStack Query only for server state. Forms use react-hook-form with a Zod resolver.
- With a Spring Boot backend: `openapi-typescript` generates REST types, committed and kept in an adapter; CI fails on drift. Show an action only when the response has its link in `_links`; never evaluate a feature flag in the browser.
- A PWA uses `vite-plugin-pwa` and ships a manifest, maskable icons, an offline fallback and a tested update prompt. The service worker never caches authenticated API responses.
- Every async view handles loading, empty, error and success. Retry `GET`, and a mutation only with its `Idempotency-Key`. Never show a raw error.
- Accessibility is WCAG 2.1 AA: native elements, keyboard-operable, visible `:focus-visible`, never colour alone, a skip link, `prefers-reduced-motion` honoured. Modals trap focus, close on `Escape` and return focus.
- Every Playwright journey runs `@axe-core/playwright` and fails on any violation.
- Format dates and money with `Intl.DateTimeFormat` and `Intl.NumberFormat`. Translations use `react-i18next` with `en.json`.
