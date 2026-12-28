## Docs: every repo

- A root `AGENTS.md` under 50 lines: the `./run` tasks, conventions that differ from these rules (with the ADR), gotchas, and files never to edit. Every command works. Never restate these rules; prefer a hook or CI check to a line. `CLAUDE.md` is `@AGENTS.md` plus Claude-only lines.
- `README.md` fits one screen: what it is, how to run it (the `./run` tasks), required environment variables. Every command works from a clean clone. Point at the pinned version file (`.node-version`), never repeat a version. Link, never restate.
- Write an ADR in `docs/adr/NNNN-short-noun-phrase.md` for any decision that is costly to reverse, and for any deviation from these rules; never for a reversible choice. Status is `Proposed`, `Accepted`, `Superseded by NNNN` or `Deprecated`. Context with the rejected options, decision, consequences including the bad ones. Never edit an accepted ADR; supersede it. Cite its number in a comment where code depends on it.
- Generate API docs, types and the changelog. Never hand-edit generated files.
- Update docs in the commit that makes them wrong.
- Diagrams are Mermaid, next to prose, with labelled edges: one idea and at most 12 nodes each. `sequenceDiagram` for interactions, `stateDiagram-v2` for lifecycles, `erDiagram` for data, `flowchart` for structure.
- Docstrings on the public surface only: parameters, return value and what it throws.

## Docs: with `openspec/`

- A behaviour change starts as an OpenSpec proposal in `openspec/changes/`, reviewed before implementation. Never backfill a spec.
- Specs state observable behaviour, never class names. Each requirement is testable and covers its unhappy paths.
- CI runs `openspec validate --strict`. Archive a finished change so `openspec/specs/` describes today's behaviour.
- Ask about an ambiguity before coding it.

## Docs: per stack

- JVM: KDoc for Kotlin, Javadoc for Java. Web: TSDoc. Python: PEP 257 docstrings.
