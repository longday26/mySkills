# Skills, scoped rules and context routing

## When to create a skill

A skill is warranted when the task is repeatable, multi-step, has clear triggers and benefits from a defined procedure or specialized reference set. A one-line invariant belongs in a rule, not a skill.

## Skill shape

```text
<skill-name>/
├── SKILL.md
├── references/
│   ├── <topic-a>.md
│   └── <topic-b>.md
└── scripts/                 # optional, justified only
```

`SKILL.md` should be a router:
- name/description;
- when to use / not use;
- detect project mode;
- concise workflow;
- read-first table;
- exact reference-loading paths;
- verification and safety;
- output expectations.

Keep long API catalogs, examples and troubleshooting in references. Use a section map (`## Heading` -> read when) for large guides.

## Read paths

Example:

| Task | Always | On demand |
|---|---|---|
| New feature | root + relevant skill | architecture section, domain reference |
| Public API change | root + API skill | compatibility contract, API tests |
| CI change | root | workflow and commands pages |
| Performance issue | root + performance skill | baseline, profiling guide, relevant code |
| Bug in subsystem | root + subsystem route | relevant pitfalls and regression tests |

Do not load all references at the start. First classify the task, then retrieve only the relevant pages.

## Avoid over-fragmentation

A new file should reduce ambiguity or context. If two pages are always read together and share an owner, consider combining them. If a page is only a few lines and has no independent lifecycle, it may not need to exist.

## Scripts and tools

Add scripts only for deterministic, repeated operations where code is safer than prose. Prefer dry-run for writes, explicit arguments, clear failure modes and no hidden network/credential use. Do not hard-code unstable CLI behavior; inspect current `--help`, schema or source.
