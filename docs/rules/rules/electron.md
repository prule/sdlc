# Electron rules

Load with `web.md`. Build with electron-vite and electron-builder.

## Electron: security

- The renderer is untrusted. Every `BrowserWindow` sets `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false` and `webSecurity: true`, in development too.
- The Content-Security-Policy is `default-src 'self'`, without `unsafe-eval` or remote script. Deny `will-navigate` and `setWindowOpenHandler`.
- Open external links only with `shell.openExternal`, after checking the parsed URL's scheme against a list.
- Preload exposes named, typed functions through `contextBridge`. Never expose `ipcRenderer` or a generic `invoke(channel, …)`.

## Electron: processes and IPC

- One typed IPC contract in `src/shared/`, with Zod schemas for input and output. Main validates every input; the renderer validates every response.
- Calls resolve to `{ ok: true, value }` or `{ ok: false, error: { code, message } }` and never reject.
- The file system, the database and OS actions live in main or a `utilityProcess`, behind ports. Scanning, indexing and database work run in a `utilityProcess`.
- The renderer addresses data by ID, never by absolute path, and never loads `file://`. Serve local files through a custom protocol with the same checks.
- Components never call `window.api`. Inject a port at the renderer's root, and a fake in tests.

## Electron: testing and release

- E2E uses Playwright's `_electron` against the packaged build, with a `userData` directory per test. CI runs it on Linux under Xvfb, never on macOS.
- Tag tests that need a real desktop. Run those on a Mac before merging, as a `./run` task named in `AGENTS.md`.
- `./run install-macos` pulls, builds, then installs into `~/Applications`, never over a running app.
- Rebuild native modules with `@electron/rebuild` for each shipped platform and architecture.
- Before release outside the team: code signing, notarisation, and auto-update only from signed releases. Record the gap in `AGENTS.md` until then.
