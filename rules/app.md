# App rules

Load these for an app with a user interface.

## App: About item

- The app's menu has an About item showing the version, the build number and the git commit. Where the build number is the commit, show it once.
- Take each value from the build, never from a constant in code. The version comes from the release; the commit from `git describe --always --dirty` (`CFBundleVersion` on macOS, a Vite `define` on the web).
- An app with an About item ships releases, so release-please (`core.md`) sets its version, even when only its developer installs it.
- Link to the GitHub repo only when it is public, and to the app's website when it has one.
- On macOS, use the standard panel (`orderFrontStandardAboutPanel`) with the links in its credits.

## App: feedback

- A "Send Feedback…" item sits beside the About item.
- A native form posts to the one Google Form that every app shares, at its `formResponse` URL. Never open the Google page, and build no table or API for feedback. The URL and the `entry.<id>` values are in the user's project standards, not in these rules; ask if you cannot find them.
- Ask for a message and an optional email only. Send the app's name, version and build with them.
- If sending fails, say so and keep the user's text.
- Prove it with one real submission, and check every field in the linked Sheet: a `no-cors` POST reports success even when an `entry.<id>` is wrong.
- Use another channel, with an ADR, when the feedback must stay out of Google or needs a reply in the app.
