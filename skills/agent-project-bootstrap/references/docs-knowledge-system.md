# Docs knowledge system

## Index is a router, not a catalog

A development docs index should include:

| Page | Read when | Source of truth | Update trigger |
|---|---|---|---|
| repository-map.md | locating code or moving modules | source tree/manifests | module ownership/path changes |
| architecture.md | changing cross-module behavior | code/tests + design decisions | data/control flow changes |
| engineering.md | touching constrained subsystem | source/config/tests | invariant changes |
| commands.md | running checks or changing tooling | manifests/task runners/CI | command or prerequisite changes |
| workflow.md | CI, releases, worktrees, parallel tasks | workflows/scripts/team policy | workflow/resource changes |
| pitfalls.md | working in a known failure-prone area | regression tests/issues/source | new failure or fix |
| compatibility.md | changing public/serialized/plugin surface | API schema/compat tests | compatibility promise changes |
| performance.md | performance-sensitive work | benchmark harness/results | baseline or algorithm change |
| glossary.md | naming something or writing UI copy | code, UI strings, accepted docs | a term is introduced, renamed or confused |

Only include pages that have meaningful content.

## Glossary content

A glossary keeps one name per concept so agents stop inventing synonyms. Add it when the project has domain terms that differ from everyday words.

For each term:
- the term, with the identifier used in code or UI when it differs;
- a one-sentence definition;
- words to avoid: near-synonyms that have already caused confusion.

Record only terms the project introduces; upstream concepts keep the names their own code and docs use. When a new concept appears, add it here first, then use it in pages, code and UI copy.

## Repository map content

For each important module:
- path/name;
- responsibility;
- public entry points;
- dependencies and forbidden dependencies;
- related tests;
- “put this change here” guidance.

Avoid recursively listing every file. Focus on architectural seams and high-frequency change locations.

## Architecture page content

Explain:
- runtime/data/control flow;
- subsystem boundaries;
- ownership and dependency direction;
- lifecycle and concurrency model where relevant;
- important failure boundaries;
- links to code and tests.

Prefer diagrams when they clarify a flow, but keep source text maintainable. Distinguish current behavior from target design.

## Engineering constraints page

Each constraint should include:
- rule;
- scope;
- reason/risk;
- evidence (code/config/test/doc);
- allowed exception or escalation path;
- update trigger.

Keep only non-obvious, high-cost rules. Generic style belongs in formatter/linter or concise root rules.

## Pitfalls page

Use a repeatable record:

```md
### <Short symptom>

- Area: <subsystem>
- Symptom: <observable failure>
- Cause: <verified mechanism>
- Safe practice: <what to do>
- Evidence: <test/source/issue>
- Regression coverage: <test or missing>
- Last verified: <date or commit, if maintained>
```

Do not put guesses or folklore here. Revalidate entries after relevant refactors.

## Commands page

Group by task (bootstrap, build, test, lint, format, typecheck, package, release). Record working directory, prerequisites, environment and side effects. Clearly separate safe local checks from commands that publish, sign, deploy or mutate external state.

## Workflow page

Only when relevant, document:
- PR size/review expectations;
- CI and required checks;
- parallel-agent limits;
- worktree isolation;
- shared caches, ports, emulators or databases;
- who runs expensive integration tests;
- release and rollback responsibilities.

## Compatibility page

For libraries, SDKs, plugins, APIs or persisted formats, record:
- what consumers depend on;
- what is promised across versions;
- deprecation/rename/widening policy;
- migration policy;
- tests/fixtures that enforce the contract.

Do not create a compatibility contract just because a project has public functions. It must be an explicit project promise.

## Performance page

Store reproducible evidence:
- hardware/OS/runtime;
- build mode and commit;
- exact command/harness;
- sample count and statistic;
- before/after values;
- variance and caveats;
- conclusion and follow-up.

Never turn one machine's measurement into a universal claim.

## Design knowledge and ADRs

Keep design rationale separate when it has a different lifecycle or audience. ADRs are for decisions with lasting consequences, real alternatives and future reversal cost—not every implementation detail.

A compact ADR includes status, context, decision, alternatives, consequences, date and links to implementation/tests. Do not duplicate a live design manual in every ADR.

## Page lifecycle metadata

At minimum, every high-value page should say:
- **Read when**
- **Source of truth**
- **Update when**

This makes docs maintainable rather than an unowned pile.
