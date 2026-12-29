# Maintenance and validation

## Change coupling matrix

| Code/config change | Knowledge to review |
|---|---|
| module created/moved/renamed | repository map, docs index, scoped instructions |
| dependency boundary changed | architecture, engineering constraints, tests |
| public API/schema changed | API docs, compatibility contract, fixtures |
| build/test command changed | commands page, CI references |
| CI/release/worktree policy changed | workflow page |
| recurring failure fixed | pitfalls page, regression test |
| performance algorithm changed | performance baseline and profiling docs |
| durable architecture decision | ADR and architecture page |
| repeatable task added | skill and its references |
| domain term introduced or renamed | glossary first, then every page that uses it |

Only update documents actually affected. Do not require broad doc churn for every code change.

## Drift review

Periodically check:
- linked paths exist;
- commands still match manifests and CI;
- examples match current types/source;
- module ownership still matches code;
- pitfalls still reproduce or remain relevant;
- performance numbers retain their environment and commit;
- compatibility promises still have tests;
- skill triggers and reference paths are valid;
- adapters still use supported client syntax;
- glossary terms still match code, UI copy and docs, and no “avoid” word has crept in;
- numbers and defaults quoted in docs still match the code;
- no duplicate or conflicting rules have emerged.

## Deterministic checks

Run the bundled read-only checker after writing and during audits:

```sh
python <skill directory>/scripts/check_docs.py [REPO_ROOT] \
    [--index PATH] [--entry FILE] [--adapter FILE] [--entry-max-lines N] \
    [--style] [--lifecycle]
```

It reports broken links, links that resolve only from the repository root, repo paths that do not exist, pages missing from the index, long lines duplicated across files, an over-long entry file, adapters that do not point at the canonical entry, and credential-looking values. `--style` additionally flags filler words; `--lifecycle` additionally requires an `Update when` line on every page an index lists, when that index promises lifecycle metadata.

It does not check commands, semantics, or paths that point at another repository or a module name. Treat its warnings as findings to triage, not as rules; the entry-length threshold is a signal, not a target. Without Python, do the same checks by hand. The script never writes.

## Validation checklist

- [ ] Root file is concise and routes tasks.
- [ ] Index maps tasks to pages and says when to read them.
- [ ] Every generated page has a clear purpose and update trigger.
- [ ] Claims are verified or labeled inferred/proposed/unknown.
- [ ] Unknown or inferred claims say how to verify them.
- [ ] Commands and working directories are checked against project evidence.
- [ ] Skills have valid frontmatter and exact reference paths.
- [ ] Client adapters use verified syntax.
- [ ] No blanket “read all docs” instruction exists.
- [ ] No secrets, tokens or machine-specific absolute paths are present.
- [ ] Existing files were preserved; conflicts are reported.
- [ ] The deterministic check was run, or the reason it was not is reported.
- [ ] The final report distinguishes checks run from checks not run.

## Test the context budget

Simulate three tasks:
1. a narrow bug fix;
2. a public API or cross-module change;
3. a workflow/CI change.

For each, start with root instructions and follow the routing table. Confirm the minimum relevant pages are sufficient and unrelated docs remain unloaded. This is more valuable than counting files.
