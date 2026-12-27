## Tools

- **build**: Swift Package Manager only, with a committed `Package.resolved` when there are dependencies. Never an `.xcodeproj` or `xcodebuild`. `./run <task>` calls `swift` or the committed bundle script.
- **format**: swift-format, configured in a committed `.swift-format`.
- **markdown**: `mdformat` with `mdformat-gfm`, pinned and run with `uvx`.
- **lint**: `swift format lint --strict`.
- **null-safety**: Swift's own optionals.
- **coverage**: `swift test --enable-code-coverage`, exported as lcov. SonarQube Community has no Swift analyser, so skip `sonar-project.properties` and `sonar-check`.

## macOS app

- SwiftUI and AppKit, `swift-tools-version: 6.0` or later. Fix a data-race diagnostic at its cause, never with `@unchecked Sendable` or `nonisolated(unsafe)`; a test stub may, with a comment saying why.
- No third-party dependency unless an ADR makes the case.
- A committed script assembles the `.app`: `swift build`, copy the binary and `Info.plist` into `Contents/`, then ad-hoc sign it (`codesign --sign -`). Use `swift run` for logic only: notifications, hot keys and the pasteboard need the signed bundle.
- Decisions live in plain structs and enums; views stay thin. Tests use Swift Testing, a `URLProtocol` stub for HTTP and a temporary directory for files.
- No check runs on a GitHub macOS runner, because of its cost. The `pre-push` hook runs `./run verify`; CI keeps only what runs on Linux, such as release-please. Verify a Renovate pull request locally before merging it.
- There is no e2e suite. Run the app after a UI or concurrency change: Swift 6 can crash at run time on code that compiled.
- Use standard controls. Every icon-only control has an `accessibilityLabel`.
- Before anyone else runs the app, it needs a Developer ID signature and notarisation. Record the gap in `CLAUDE.md` until then.
