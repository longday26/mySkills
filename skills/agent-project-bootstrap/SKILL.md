---
name: agent-project-bootstrap
description: Bootstrap, audit, or evolve a repository's AI-agent engineering system: shared instructions, agent adapters, scoped rules, skills, project maps, engineering docs, architecture knowledge, ADRs, task routing, and maintenance checks. Use when a project has no agent setup, has scattered or duplicated agent guidance, or needs a maintainable low-context architecture inspired by longbridge/nsh.
---

# Agent Project Bootstrap

Design and initialize a repository-specific Agent engineering system. Learn from the separation and task-routing practices in `longbridge/nsh`; do not copy NSH-specific rules, directory names, or technology assumptions into another project.

## Mission

Build the smallest system that helps an agent reliably answer:

1. What project am I in, and where does the relevant code live?
2. Which rules apply to this task?
3. Which knowledge pages should I read, and which should I deliberately not load?
4. What can I safely change, and what must remain compatible?
5. How do I verify the change?
6. Which instructions, docs, skills, tests, or baselines must evolve with the code?

A good result is not a large prompt directory. It is a clear, evidence-backed knowledge and execution system with selective loading and an explicit maintenance lifecycle.

## Inspiration distilled from NSH

Use these transferable patterns:

- A short root `AGENTS.md` is the entry point; deeper engineering details are linked, not imported wholesale.
- A docs index (`docs/dev/README.md` or equivalent) is a routing table, not merely a table of contents.
- A repository map explains module responsibilities and change locations.
- Engineering constraints and pitfalls are separate from general coding style; they capture non-obvious, evidence-backed invariants.
- Skills have task triggers and route to only the relevant reference pages. Section maps let a narrow task read a narrow section instead of a whole manual.
- Mode/task matrices distinguish materially different project modes and verification paths.
- Workflow docs make parallel-agent boundaries, shared-resource limits, worktree isolation and main-agent responsibilities explicit where relevant.
- Compatibility contracts, performance baselines and design decisions are maintained as first-class engineering knowledge when the project needs them.
- Documentation is checked against source, tests and CI; it is not treated as unquestionable truth.
- Tools, scripts and MCP integrations provide deterministic lookup/checking where useful, but do not replace the documented workflow.

These are design patterns, not mandatory files. The target project's size, stack, risks and agent clients determine what to create.

## Non-negotiable principles

- Inspect before writing. Discover existing instructions, docs, manifests, CI, tests, scripts and generated files.
- Preserve existing content. Never overwrite or delete existing instructions without explicit approval. Merge and report conflicts.
- One canonical owner per rule. Adapters point to shared rules; they do not fork them.
- Progressive disclosure. Root instructions are always-on essentials; task detail is loaded only when the task requires it.
- Evidence before assertion. Label statements as verified, inferred, proposed, or unknown. Never fabricate commands, architecture, API contracts, constraints or test outcomes.
- Do not create empty ceremony. Every generated file must have a purpose, owner, trigger and update rule.
- Keep code authoritative for implementation facts. Docs explain behavior, intent, boundaries and workflows; they must not contradict executable reality.
- Match installed agent clients. Verify current file discovery, import syntax, rule scope and skill paths. Do not assume one client's convention works in another.
- No broad context loading. Do not tell agents to read all docs, all skills or the whole codebase.
- No unapproved side effects. Do not install dependencies, run migrations, publish, push, sign, alter global settings, or access secrets without authorization.
- Never copy secret values, private credentials, sensitive data or machine-specific absolute paths into generated instructions.

## Workflow

Pick the mode first. The phases below describe the full path; later modes run only the phases they need.

| Request | Mode | Phases | References |
|---|---|---|---|
| No agent setup yet, or a new structure | Initialize | 0–9 | as needed |
| Existing setup, quality unclear | Audit | 0–2, 9 | `references/discovery-and-evidence.md`, `references/maintenance-and-validation.md` |
| Moving to another client or layout | Migrate | 0–3, 5–7, 9 | `references/agent-entrypoints.md`, `references/skills-and-context-routing.md` |
| Code changed; keep knowledge current | Maintain | 8–9 | `references/maintenance-and-validation.md` |

Audit and maintain runs report findings and wait for approval before rewriting existing files.

### Phase 0 — Establish the target and constraints

Identify repository root, project maturity, stack, major modules, target agent clients (if known), and whether the request is new initialization, audit, migration or maintenance.

If client targets are unknown, design a portable shared baseline first. Do not block on a long questionnaire. Ask one focused question only if a decision is necessary for safe file placement or destructive migration.

### Phase 1 — Inventory, selectively

Inspect in this order:

1. Top-level tree, hidden configuration and existing agent files.
2. Manifests, lockfiles, workspace definitions and toolchain versions.
3. README, contribution docs, architecture/development docs.
4. CI workflows, task runners, test/lint/format configuration.
5. Source and tests only enough to verify module boundaries and important rules.
6. Generated code and code-generation entry points.
7. Existing skills, scripts, MCP/tool definitions and local rules.

Exclude dependency trees, generated outputs, caches, binaries and vendored code unless the task explicitly concerns them. Do not bulk-read the repository. Use targeted search and bounded file reads. Never display secret contents.

### Phase 2 — Build an evidence map

Create an internal compact inventory:

- Project modes and their detection signals.
- Source/module map and ownership.
- Canonical commands with working directory, prerequisites and evidence source.
- Build/test/check responsibilities and expensive/shared operations.
- Public interfaces, compatibility expectations and generated artifacts.
- Security boundaries, data handling and destructive actions.
- Non-obvious pitfalls supported by tests, source comments, CI or incident history.
- Existing docs and their owners.
- Current duplicate, stale, missing or conflicting instructions.

Classify each statement:

| Label | Meaning | How to write it |
|---|---|---|
| Verified | Directly supported by source/config/tests/CI | State as fact and record source |
| Inferred | Strong evidence, not directly guaranteed | Qualify and link evidence |
| Proposed | Recommended policy not yet adopted | Mark as proposal; do not phrase as existing rule |
| Unknown | Insufficient evidence | Leave blank or request confirmation |

### Phase 3 — Design the knowledge architecture

Assign each rule or knowledge item to one owner:

| Content | Canonical home |
|---|---|
| Short cross-project invariants and routing | Root `AGENTS.md` |
| Client-specific discovery/import syntax | Thin agent adapter |
| Directory-specific constraints | Scoped rule or nearest nested instruction |
| Repeatable task workflow | Skill `SKILL.md` |
| Deep technical knowledge | On-demand reference or `docs/` page |
| Project map and module ownership | `docs/development/repository-map.md` |
| Non-obvious engineering invariants | `docs/development/engineering.md` |
| Verified traps and failure patterns | `docs/development/pitfalls.md` |
| Build/test/lint/format commands | `docs/development/commands.md` |
| CI, releases, parallel work, worktrees | `docs/development/workflow.md` |
| Domain terms and the words to avoid | `docs/development/glossary.md` |
| Architecture behavior and data/control flow | `docs/design/` or `docs/architecture/` |
| Durable decision and alternatives | ADR |
| Deterministic validation or generation | Narrow script/tool, only when justified |

Avoid duplicate representations. For example, `AGENTS.md` should link to commands.md, not repeat a full command catalog. A skill should route to an engineering page, not copy its rules.

### Phase 4 — Choose an appropriate profile

Use profiles as a sizing aid, not a rigid classification:

- **Lean**: small library, utility, prototype. Root instructions + concise repository map; perhaps commands.
- **Standard**: application or service with several domains. Add development index, architecture, engineering constraints, commands, pitfalls and a small skill set where workflows repeat.
- **Advanced**: monorepo, framework, infrastructure, multi-platform or high-risk system. Add scoped rules, mode matrices, compatibility contract, performance baselines, workflow/parallel-agent policy, ADRs and domain-specific skills as evidence warrants.

A profile never mandates all files. A file is created only when there is content to put in it and a real use case.

### Phase 5 — Create the root entry point

Write concise root `AGENTS.md` (usually 60–160 lines; do not force a line count). Include:

- project identity and architecture in a few sentences;
- high-level repository map;
- truly global invariants;
- quick verified commands or pointer to the command index;
- task-to-document routing;
- generated-file/dependency/security boundaries;
- verification expectations.

Do not include deep API descriptions, full setup guides, every platform command, or every local convention.

### Phase 6 — Create a docs knowledge system

If the project has meaningful architecture or repeated contributor workflows, create `docs/development/README.md` as the index. It must tell the agent which page to read for a specific change, not merely list every page.

Generate only evidence-backed pages. Typical optional pages:

- `repository-map.md`
- `architecture.md`
- `engineering.md`
- `commands.md`
- `workflow.md`
- `pitfalls.md`
- `compatibility.md`
- `performance.md`
- `glossary.md` (only when the project has domain terms that differ from everyday words)

Separate deep design knowledge into `docs/design/` or `docs/architecture/` only if it has a distinct audience/lifecycle. Add ADRs only for decisions with lasting consequences and meaningful alternatives.

For every page, specify: scope, source of truth, when to read, what triggers an update, and known unknowns. Avoid copying code wholesale into docs.

### Phase 7 — Create skills and scoped rules

Create a skill only for a repeatable workflow with clear activation triggers. Keep its `SKILL.md` as a router and procedure, not an encyclopedia.

A skill should contain:
- concise frontmatter (`name`, trigger-oriented `description`);
- when to use / not use;
- workflow and decision points;
- exact reference-routing table;
- verification and failure handling;
- safety constraints.

Use `references/` for detailed material loaded only for relevant tasks. Use section maps for large guides. Use scoped rules only when a directory has materially different constraints and the target client supports reliable scoping.

### Phase 8 — Define maintenance and change coupling

Define which source changes require documentation or instruction updates. Examples:

- public API change → API docs, compatibility tests/contract, migration notes;
- module move → repository map and routing index;
- build script change → commands page and CI references;
- architecture change → architecture page and relevant ADR;
- repeated failure discovered → pitfalls page and regression test;
- workflow/resource change → workflow page;
- new repeatable operation → skill or script, not a paragraph in root instructions.

Do not create a generic “update docs every time” rule without naming the trigger and affected document.

### Phase 9 — Validate

1. Run `scripts/check_docs.py` when Python is available. It is read-only and checks links, repo paths, index registration, copy drift, entry length, adapter shape and credential-looking values; `--style` and `--lifecycle` add the optional checks. Without Python, check links, relative paths, imports and skill names/frontmatter by hand.
2. Check all commands against manifests, task runners or CI.
3. Search for duplicated and contradictory rules.
4. Check root context size and task routing.
5. Ensure every asserted invariant has evidence or is labeled proposed.
6. Ensure every unknown or inferred statement says how to verify it.
7. Ensure generated files are clearly marked and source-of-truth is identified.
8. Ensure no secret or machine-specific data leaked.
9. Run safe, relevant checks only when authorized.
10. Produce a change report with verified/unverified items.

Never claim the target agent actually loaded the instructions unless tested inside that client.

## Selective-loading contract

Default read path:
1. Root `AGENTS.md`.
2. The one relevant index or skill selected by the task.
3. Only the referenced pages needed for that task.
4. Source/tests/config for current implementation truth.

For a narrow change, do not read the full architecture guide if a section or subsystem page is enough. For a cross-cutting change, load the union of relevant pages, not the entire knowledge base.

## Deliverables

Report:
- resulting tree and profile selected;
- default-loaded files versus on-demand pages;
- key evidence and any proposed/unknown rules;
- commands verified and checks actually run;
- conflicts preserved and decisions needing user approval;
- maintenance triggers and how to extend the system.

## Reference routing

Load only what the current task needs:

- Architecture and NSH pattern analysis: `references/nsh-patterns.md`
- Repository inventory and evidence classification: `references/discovery-and-evidence.md`
- Root instructions and client adapters: `references/agent-entrypoints.md`
- Docs knowledge architecture: `references/docs-knowledge-system.md`
- Skills, rules and progressive disclosure: `references/skills-and-context-routing.md`
- Multi-agent workflow and safety: `references/workflow-and-safety.md`
- Maintenance, drift and validation: `references/maintenance-and-validation.md`
- Starter templates: `templates/`
- Deterministic drift check: `scripts/check_docs.py`
