# Electron rules

Load with `web.md`. Build with electron-vite and electron-builder.

## Electron: security

- The renderer is untrusted. Every `BrowserWindow` sets `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false` and `webSecurity: true`, in development too.
- The Content-Security-Policy is `default-src 'self'`, with no `unsafe-eval` and no remote script. Deny `will-navigate` and `setWindowOpenHandler`.
- Open an external link only with `shell.openExternal`, after parsing the URL and checking its scheme against a list.
- The preload script exposes named, typed functions through `contextBridge`. Never expose `ipcRenderer` or a generic `invoke(channel, …)`.

## Electron: processes and IPC

- One typed IPC contract in `src/shared/`, with Zod schemas for input and output. Main validates every input; the renderer validates every response.
- Every call resolves to `{ ok: true, value }` or `{ ok: false, error: { code, message } }`. It never rejects.
- The file system, the database and OS actions live in main or a `utilityProcess`, behind ports. Scanning, indexing and database work run in a `utilityProcess`.
- The renderer addresses data by ID, never by absolute path, and never loads `file://`. Serve local files through a custom protocol with the same checks.
- Components never call `window.api`. Inject a port at the renderer's root, and a fake in tests.

## Electron: testing and release

- E2E uses Playwright's `_electron` against the packaged build, with its own `userData` directory per test. CI runs it on Linux under Xvfb, never on a macOS runner.
- Tag a test that needs a real desktop. Run those on a Mac before merging, as a `./run` task named in `CLAUDE.md`.
- Rebuild native modules with `@electron/rebuild` for each platform and architecture you ship.
- Before release outside the team: code signing, notarisation, and auto-update only from a signed release. Record the gap in `CLAUDE.md` until then.
