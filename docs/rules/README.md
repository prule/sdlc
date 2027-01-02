# engineering-rules

The engineering constitution as short rules files that an agent loads on every task. Each rule is specific: where it can, it names a file, a command, a path or a number.

| File                                       | Applies to                                                                    |
| ------------------------------------------ | ----------------------------------------------------------------------------- |
| [rules/core.md](rules/core.md)             | every project, with no tool names                                             |
| [rules/security.md](rules/security.md)     | every project, with a section per stack                                       |
| [rules/operations.md](rules/operations.md) | services and web apps: observability and resilience                           |
| [rules/testing.md](rules/testing.md)       | tests, with a section per stack                                               |
| [rules/docs.md](rules/docs.md)             | docs, ADRs and specs                                                          |
| [rules/stack.md](rules/stack.md)           | new projects and offline-first web apps: backend, hosting, repo layout        |
| [rules/subsystems.md](rules/subsystems.md) | services and web apps: shared parts built once, such as idempotency and sagas |
| [rules/data.md](rules/data.md)             | repos with a database, with a section per stack                               |
| [rules/jvm.md](rules/jvm.md)               | JVM services and REST APIs                                                    |
| [rules/web.md](rules/web.md)               | TypeScript and web apps                                                       |
| [rules/swift.md](rules/swift.md)           | native macOS apps                                                             |
| [rules/electron.md](rules/electron.md)     | Electron apps, with `web.md`                                                  |
| [rules/app.md](rules/app.md)               | apps with a user interface: About item and feedback                           |
| [rules/python.md](rules/python.md)         | Python projects and scripts                                                   |

## Using it in a project

`core.md` says what every repo needs (a formatter, a linter, null-safety, coverage) as roles. Each stack file names the tool that fills each role in its `## Tools` section.

Vendor the repo as a git subtree and list the files that apply in the project's `AGENTS.md`:

```bash
git subtree add --prefix docs/rules https://github.com/prule/engineering-rules.git main --squash
```

```markdown
If your tool does not expand the `@` lines below, open and read each of those files before you start.

@docs/rules/rules/core.md
@docs/rules/rules/security.md
@docs/rules/rules/operations.md
@docs/rules/rules/testing.md
@docs/rules/rules/docs.md
@docs/rules/rules/stack.md
@docs/rules/rules/subsystems.md
@docs/rules/rules/data.md
@docs/rules/rules/web.md
```

`AGENTS.md` is the one file every coding agent reads. Next to it, `CLAUDE.md` holds the line `@AGENTS.md`, plus anything only Claude Code needs. Claude Code expands `@` lines, also inside `AGENTS.md`; most other tools do not, hence the sentence above the list. Keep `CLAUDE.md` even with nothing to add: Claude Code skips `AGENTS.md` when a parent folder has a `CLAUDE.md`.

Pull updates with `git subtree pull` and the same arguments. Merge a pull request that adds or pulls the rules with a merge commit: a squash removes the `git-subtree-split` line the next pull needs. Never edit the vendored copy; change this repo instead.

## Shared process

`process/backlog-item.md` holds the steps for delivering a backlog item with OpenSpec, from proposal to PR. A project that works this way points to its vendored copy from `AGENTS.md`, and lists only its differences:

```markdown
## Process

Before you start a backlog item, read `docs/rules/process/backlog-item.md` and follow it. Here:

- Merge: once CI is green on the last commit, squash-merge the PR.
```

Don't write `@` before the path: Claude Code would then load the file in every session, not only when it is needed. The project's history shows which process it used: `git log -- docs/rules/process`.

## Light checks

Tests can't find a fault in a change to docs or an app icon, so `./run verify` skips them when only Markdown, images (png, svg, ico, icns, jpg, jpeg, webp), workflow files or root `portfolio.json` changed. `scripts/light-checks.sh` decides, and a project calls its vendored copy:

```bash
verify)
  if docs/rules/scripts/light-checks.sh; then
    echo "verify: only docs, images, workflows or portfolio.json changed: light checks only, sonar-check not needed"
    pnpm run verify:light # the format check, plus any check of the docs themselves
  else
    pnpm run verify
  fi
  ;;
```

- When the tests, the build or a scan read some Markdown or images, such as a blog's posts or the images that `src/` imports, pass a regex for their paths: `light-checks.sh '^(content|src)/'`. Every changed path that matches needs every check, so keep an app icon's folder out of it.
- In CI, add `paths-ignore: ['**.md']` under both `pull_request` and `push`, unless the build reads Markdown. Don't add it to a check that branch protection requires: GitHub leaves a skipped required check pending, which blocks the merge.
- The build tool's own full task, here `pnpm run verify`, still runs everything.
- A workflow file is only format-checked locally, so run any script it changes by hand.

## Version file

Web apps and static sites expose their deployed version at `/version.json` (`{ "version", "commit", "builtAt" }`), written at build or deploy time by `scripts/write-version.sh`:

```bash
docs/rules/scripts/write-version.sh dist/version.json
```

It reads `version` from `package.json`, `version.txt` or the latest git tag, and `commit` from `git describe --always --dirty` (falling back to `CF_PAGES_COMMIT_SHA` or `GITHUB_SHA`). Serve `/version.json` with `Cache-Control: no-cache`, exclude it from PWA precaching, and gitignore it when written into a static `public/` directory.

## Why this shape

Experiments with Claude Code found that about 1,000 words of concrete rules did everything a 22,000-word set of pages did, on a JVM service and a React PWA, for 15–16% less. A rule written as a summary ("Renovate, as a role") was ignored. The same rule written as a file to create ("`renovate.json` with `config:recommended`") was followed every time.

The longer pages, with the reasoning behind each rule, stay in [prule/principles](https://github.com/prule/principles).

## Writing a rule

`scripts/check_rules.py` checks the format. It cannot check the meaning, so check these yourself. The examples are mistakes made in this repo.

1. **State only what an agent can't guess**: a choice between valid options, or something agents know but skip. Leave out "URLs are nouns"; keep "`422` for a broken domain rule".
1. **Say when it applies.** Start with "When X, use Y" or "With a Spring Boot backend:". "Rules are complex and contested: DDD" reads as a fact, not a condition.
1. **Name the exact thing**: the tool, file, number or status code. "CPD fails on duplicated code" became "CPD fails at 100 duplicated tokens".
1. **Use "must" or "never" for a rule and "prefer" for a default.** Put an exception in the same bullet: "every step has a compensating action, except one that cannot be undone".
1. **Leave no hidden judgement.** "POSTs that must not repeat take a key" makes the agent decide which. "Every POST takes a key, unless a repeat is harmless" sets the default.
1. **Check it against the other files.** One file asked for `403` where another asked for `404`. Two rules that can't both be followed are worse than one missing.
1. **Reread it after trimming.** Cutting "in the service worker" from "never cache authenticated API responses" also banned offline data.
1. **Try it on a scenario.** If two agents could give different answers, reword it.

## Tasks

- `./run setup`: install the pinned tools and the git hooks. Needs uv and shellcheck.
- `./run test`: format with ruff and mdformat, then check. `./run verify` checks without rewriting.

`scripts/check_rules.py` checks the format of the rules files. These fail the build: a file that doesn't start with a heading, anything but `- ` bullets under a `## ` section, an empty section, a vague word (should, consider, try, ideally, e.g., etc., "as a role"), going over the word budget (1,200 for `core.md`, 350 for `jvm.md`, 300 for each other file), and a stack file that misses, repeats or invents a role from `core.md`'s list. A rule that names no file, command, path or number is reported as a warning for a reviewer to judge.
