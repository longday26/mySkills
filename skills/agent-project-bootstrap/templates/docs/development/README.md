# Development knowledge index

This index routes contributors and agents to the smallest relevant knowledge set. Do not read every page by default.

| Page | Read when | Source of truth | Update when |
|---|---|---|---|
| `repository-map.md` | locating code or moving modules | source tree/manifests | module ownership or paths change |
| `architecture.md` | changing cross-module behavior | source, tests, accepted design decisions | data/control flow changes |
| `engineering.md` | touching a constrained subsystem | source/config/tests | invariant changes |
| `commands.md` | running or changing checks/tooling | manifests, task runners, CI | commands/prerequisites change |
| `workflow.md` | changing CI, release or parallel work | workflows/scripts/team policy | workflow/resource policy changes |
| `pitfalls.md` | working in a failure-prone area | regression tests/source | new failure or root-cause fix |
| `compatibility.md` | changing public or persisted contracts | schemas and compatibility tests | compatibility promise changes |
| `performance.md` | investigating performance | benchmark harness and results | baseline or algorithm changes |
| `glossary.md` | naming something or writing UI copy | code, UI strings, accepted docs | a term is introduced, renamed or confused |

<!-- Remove rows for pages that do not exist. Add only pages with real content. -->
