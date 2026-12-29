# V2 changes

V2 expands the original prompt-file bootstrapper into an Agent Engineering Bootstrap system.

## Added

- NSH pattern analysis: root contract, docs index, repository map, engineering constraints, pitfalls, task-routed skills, mode-specific verification, workflow coordination, compatibility and reproducible performance records.
- Evidence classification: verified / inferred / proposed / unknown.
- Documentation knowledge architecture with `Read when`, `Source of truth` and `Update when`.
- Change-coupling matrix for code-to-doc/skill maintenance.
- Lean / Standard / Advanced sizing profiles to prevent over-generation.
- Multi-agent safety and shared-resource guidance.
- Templates for development docs, design knowledge, ADRs, root instructions and skills.
- Context-budget validation by simulating representative task paths.

## Preserved

- Inspect before writing.
- Preserve existing project instructions.
- Single source of truth.
- Progressive disclosure.
- Client-specific adapters only when verified.
- No unapproved destructive or external side effects.

## Important distinction

This package contains reusable templates and workflow guidance. It does not claim that any template file is universally correct. The bootstrap skill must inspect the target repository and create only files with evidence-backed content.

## Integration notes (2026-12-29)

Merged a parallel implementation into this copy:

- `scripts/check_docs.py`: read-only drift check for links, repo paths, index registration, lifecycle metadata, copy drift, entry length, adapter shape and credential-looking values.
- `docs/development/glossary.md`: optional domain glossary page and template.
- Mode routing table for initialize, audit, migrate and maintain.
- Dated, verified CodeBuddy adapter example.
- Unknown or inferred claims must say how to verify them.
