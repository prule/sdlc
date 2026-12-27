# Stack rules

Defaults for a new project or a new part of one. A different choice needs an ADR; an existing project keeps its stack.

## Stack: every project

- Backend: Supabase for CRUD, auth, realtime and storage. Spring Boot (`jvm.md`) only for real business rules, batch work or heavy integration.
- Hosting: static frontends on Cloudflare Pages, edge functions and webhooks on Cloudflare Workers. Configuration lives in a committed `wrangler.jsonc`; secrets go in with `wrangler secret`. Deploy only from CI on a green build.
- Cross-platform: a PWA first. Wrap the same web build in Capacitor only for an app store or a native API.
- Desktop app that needs OS access a PWA lacks: native SwiftUI (`swift.md`) when macOS only, Electron (`electron.md`) when cross-platform, Tauri when install size matters more than macOS e2e tests. Record the choice in an ADR.
- One pnpm workspace per product: apps in `apps/*`, shared code in `packages/*` imported by workspace name, a JVM service in `backend/`. Gradle and pnpm never call each other; `./run` calls both.

## Stack: offline-first web app

- Read and write locally in Dexie; never block the UI on the network. Queue each mutation in an outbox table and drain it when online.
- The client generates IDs as UUIDv7, so a replay is idempotent.
- Write down the conflict rule for each table before writing sync code: last write wins, server wins, field merge or ask the user.
- The server re-validates and re-authorises everything synced to it.
