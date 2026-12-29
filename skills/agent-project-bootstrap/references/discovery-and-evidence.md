# Discovery and evidence

## Efficient scan order

1. `git status --short` and top-level tree (read-only).
2. Existing agent files and directories.
3. Manifests, workspace files, lockfiles and toolchain pins.
4. README, CONTRIBUTING, architecture and developer docs.
5. CI workflows and task runners.
6. Targeted source/test inspection for ownership and invariants.
7. Existing scripts, code generation and docs build/check tools.

Skip dependencies, generated trees, caches, build outputs and vendored sources unless directly relevant. Use `git ls-files` when available to avoid noise.

## Questions the scan must answer

- What are the project modes? How can each be detected?
- Where does each major subsystem live?
- Which modules own public interfaces, persistence, network, UI, platform integration and generated output?
- Which commands exist, and where are they defined?
- Which tests prove key behavior?
- What is generated, and by what command/source?
- Which operations are expensive, destructive, networked or credential-dependent?
- What constraints are easy to violate and expensive to discover?
- Which docs are authoritative, stale, or duplicated?

## Evidence hierarchy

Use the strongest available evidence for the statement being made:

- Actual source/config/schema for implementation facts.
- Tests/fixtures for expected behavior and regression guarantees.
- CI for required validation and supported environments.
- Build scripts/manifests for commands and dependencies.
- Maintained design/architecture docs for intent and rationale.
- Comments and issue history as supporting evidence, not sole proof for critical claims.

When sources conflict, report the conflict. Do not silently pick a convenient answer.

## Command provenance table

Record commands in this format:

| Purpose | Command | Working directory | Evidence | Side effects |
|---|---|---|---|---|
| Test | `<verified>` | `<path>` | `package.json` script / CI job | read-only / writes temp |
| Build | `<verified>` | `<path>` | task runner | output path |
| Format | `<verified>` | `<path>` | config / CI | modifies files? |

Never invent conventional commands such as `npm test`, `make test`, or `cargo test` without confirming they apply.

## Evidence labels

Use `[verified]`, `[inferred]`, `[proposed]`, `[unknown]` in drafts or an evidence note when uncertainty matters. Do not clutter every mature doc if the evidence is clear; keep provenance links close to consequential rules.
