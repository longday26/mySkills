# Project instructions

## Project

<!-- Verified purpose, languages, runtimes, major modes. Keep this brief. -->

## Architecture and repository map

<!-- Explain major boundaries in a few lines. Link docs/development/README.md if present. -->

## Global invariants

- <!-- Only short, high-impact, evidence-backed rules. -->

## Commands

<!-- Keep only common safe commands here; link the full command index. -->

| Purpose | Command | Notes |
|---|---|---|
| Check | `<!-- verified -->` | <!-- working directory --> |
| Test | `<!-- verified -->` | |

See `docs/development/commands.md` for the task-specific command catalog, if present.

## Read before changing

| Task | Read |
|---|---|
| General feature | Relevant source, nearest tests |
| Cross-module change | `<!-- architecture page -->` |
| <!-- subsystem --> | `<!-- focused page or skill -->` |

Read only the relevant pages. Do not load the whole docs tree by default.

## Generated files and dependencies

- <!-- Identify generated paths and their generator, if verified. -->
- <!-- State dependency/lockfile policy only when evidenced. -->

## Verification and completion

- Run the narrowest relevant checks first.
- Run broader checks for shared interfaces or cross-module changes.
- Report commands actually run and any verification not possible.

## Safety

- Never expose or copy secrets into docs or instructions.
- Ask before destructive changes, production operations, publishing, signing or deployment.
