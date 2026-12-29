# NSH patterns worth transferring

This file records transferable engineering patterns observed in the public `longbridge/nsh` repository. It is not a specification for every project. Check the current upstream files before relying on exact details.

## 1. Root instruction as compact contract

NSH's root `AGENTS.md` gives project identity, architecture boundaries, commands, conventions and links into deeper docs. It is deliberately not the full engineering manual.

Transfer: root instructions should answer “how do I orient and route this task?” rather than “teach me the whole system.”

## 2. Docs index as task router

`docs/dev/README.md` maps specific engineering topics to focused pages (architecture, native pipeline, modules, components, platform backends, compatibility, performance, pitfalls).

Transfer: build an index with a `Read when` column. Keep each page focused. Do not preload the entire docs tree.

## 3. Repository map and module boundaries

A repository map should say what a directory/crate owns, what it must not own, and where a new capability belongs. Module names alone are insufficient.

Transfer: include ownership, dependency direction and “where does this change go?” guidance. Only state boundaries confirmed by source/config/docs.

## 4. Engineering constraints vs style guide

NSH's engineering constraints are concrete rules tied to architecture, public API, code generation, platform scope and component ownership. They are on-demand, not imported as always-on prompts.

Transfer: reserve this page for costly-to-rediscover invariants. Avoid generic advice such as “keep code clean.”

## 5. Pitfalls as verified failure knowledge

Pitfalls describe subtle, reproducible failure modes and their underlying causes. They are not speculative warnings.

Transfer: record symptom, cause, affected area, safe response, regression test or evidence. Remove stale pitfalls when the implementation changes.

## 6. Skill as workflow router

The NSH skill distinguishes project modes, has a read-first matrix, maps guide sections to tasks and lists non-negotiables. It tells agents where to look up exact APIs instead of relying on analogy.

Transfer: a skill should detect project mode and route to a minimal page set. Do not copy NSH's framework-specific rules.

## 7. Multiple modes, explicit verification loops

Where project modes differ (e.g. TSX, mixed Rust/TSX, Rust), the skill says how to identify the mode and which checks apply.

Transfer: use a mode matrix only if project variants have genuinely different workflows. Every verification command must be verified in the target project.

## 8. Workflow constraints for parallel agents

NSH's workflow page makes resource contention and responsibility boundaries explicit, including limits on concurrent heavy builds/tests and use of separate worktrees.

Transfer: document parallelism only when shared resources, mutable state or test infrastructure make it necessary. State who owns final integration and expensive verification.

## 9. Compatibility as executable contract

NSH's compatibility docs connect public surfaces to fixtures and automated checks.

Transfer: for SDKs, libraries, plugin hosts, file formats and long-lived clients, document compatibility promises and point to the tests that enforce them. Do not invent a guarantee the project has not adopted.

## 10. Performance baselines with reproducibility

NSH's performance docs preserve hardware/platform, build mode, command, sample count, before/after measurements and caveats.

Transfer: a performance page should be a reproducible measurement record, not a list of unsupported “fast” claims.

## 11. Documentation vs source of truth

NSH docs explain behavior and point to source modules; they do not replace implementation truth. The skill explicitly says to verify exact APIs against generated types or resolved dependency source.

Transfer: document where truth lives and how to resolve conflicts. Generated declarations, schemas, tests and code may outrank prose for specific facts.

## 12. What not to copy

Do not copy:
- NSH crate names, Rust/QuickJS details, command names or platform assumptions;
- its exact number of docs pages;
- advanced compatibility/performance systems into a small project;
- a separate design docs repository unless governance and scale justify it;
- every NSH skill or tool integration.

## Upstream reading list

- Root contract: https://github.com/longbridge/nsh/blob/main/AGENTS.md
- Developer docs index: https://github.com/longbridge/nsh/blob/main/docs/dev/README.md
- Engineering constraints: https://github.com/longbridge/nsh/blob/main/docs/dev/engineering.md
- Pitfalls: https://github.com/longbridge/nsh/blob/main/docs/dev/pitfalls.md
- Workflow: https://github.com/longbridge/nsh/blob/main/docs/dev/workflow.md
- Compatibility: https://github.com/longbridge/nsh/blob/main/docs/dev/compatibility.md
- Performance: https://github.com/longbridge/nsh/blob/main/docs/dev/performance.md
- Main NSH skill: https://github.com/longbridge/nsh/blob/main/skills/nsh/SKILL.md
