# Agent entry points and adapters

## Shared root instructions

Use `AGENTS.md` as the canonical repository-wide source when target clients support it. Keep it concise and task-oriented.

Recommended content:
- project identity;
- architecture and directory map;
- global invariants;
- command index;
- task routing;
- generated-file policy;
- security and completion expectations.

## Client adapter policy

Create adapters only for clients the team actually uses or explicitly supports. Verify current official documentation for:
- file name and discovery location;
- import/include syntax;
- nested instruction precedence;
- glob/path scoping;
- skill discovery path;
- frontmatter requirements.

Never assume `@AGENTS.md` works across clients. Never duplicate all shared rules in vendor files.

Examples of possible client-specific locations (verify before use):
- `CLAUDE.md`
- `GEMINI.md`
- `.github/copilot-instructions.md`
- `.cursor/rules/*.mdc`
- `.codex/` or other client-specific config

If shared import is unsupported, write a thin adapter containing only:
1. a pointer to the canonical shared file;
2. any genuinely client-only behavior;
3. a warning not to maintain a second copy of repository rules.

## Verified example (re-verify before relying on it)

CodeBuddy, checked against its published documentation on 2026-12-29:

- project entry: `CODEBUDDY.md` in the repository root; when it is absent, `AGENTS.md` is read instead;
- `CODEBUDDY.md` supports `@path` imports, up to five levels;
- scoped rules live in `.codebuddy/rules/*.md` with `description`, `alwaysApply` and `enabled` frontmatter;
- project skills live in `.codebuddy/skills/<name>/SKILL.md`, user skills in `~/.codebuddy/skills/`.

This is a dated observation, not a permanent fact. Check the client's current documentation before generating adapters, and record the date when you do.

## Nested instructions and scoped rules

Use a nested instruction only when a subtree has different:
- build/test commands;
- ownership or allowed dependencies;
- generated-file policy;
- security or data constraints;
- language/toolchain conventions.

The nearest applicable instructions should add local details, not repeat root content. Check actual precedence behavior in the target client.

## Avoid config proliferation

Do not create a file for every possible agent. Do not create both `.agents/skills` and vendor-specific skills folders unless needed. If mirroring is unavoidable, identify canonical source and synchronization mechanism.
