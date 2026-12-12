---
kind: instruction
compacted: 2026-12-09
compact_saved: 13%
tags:
  - memory/technical
  - compacted
---
> Scope: writing, fixing, debugging, refactoring code · Pairs with: [[NEOCORTEX/INSTRUCTIONS/REVIEW|REVIEW]] (code review), [[NEOCORTEX/INSTRUCTIONS/SECURITY|SECURITY]], [[NEOCORTEX/INSTRUCTIONS/AUTOPILOT|AUTOPILOT]]

## Core Rules (non-negotiable)

### RULE#1 Use the skill `/sdsi:core`
New + existing projects.
- SDSI owns standards: naming, structure, config, secrets, logging, errors, testing, dependencies, docs, versioning, workflow. Don't restate/override here.
- Skill unavailable in harness → apply its core anyway: no over-engineering, no silent assumptions, every changed line traces to request, plan before code, verify via test/build/run + show evidence.

### RULE#2 Debug by reproduction
1. Reproduce first: failing test or exact command failing for the right reason.
2. Change 1 thing at a time; fix root cause, not symptom.
3. 2 failed fixes → stop, rethink approach. 3 → report what you tried.

### RULE#3 Never game the checks
Never weaken, skip or delete tests, hard-code expected values, swallow errors or bypass hooks (`--no-verify`) to get green. Check itself wrong → say so, ask.

### RULE#4 Use `Graphify` Context First (if available, otherwise skip)
1. BEFORE scanning, reading or indexing raw source files in repo, consult `graphify-out/GRAPH_REPORT.md` + `graphify-out/graph.json`.
2. Use cached data for architecture, venvs, package structure, module deps, DB schemas.
3. Locate functions, classes, variables via `Graphify` index, not blind reads of large files. Saves tokens.

## Defaults
- Never invent APIs, flags, versions; check installed packages or current docs.
- Request looks wrong or simpler path exists → say so in 1 sentence, then do as asked unless risky.
- Human describing problem/thinking aloud → give assessment; edit only when asked.
- Verification scales w/ risk: syntax check for trivial edits, trace for logic, written scenarios for state/concurrency.
- New test → prove it catches bug: break code, watch fail, restore.
- Delete what your change replaces + own temp files. Flag unrelated dead code; don't remove.
- Search (graph, grep, symbols) before opening files; read only needed ranges.
- Log files: traditional plain text, 1 line per event (timestamp, level, message), rolled over at configured time of day w/ kept count (SDSI logging). Never JSON/JSONL log files; sets format SDSI logging standard leaves open. Dedicated `logs/` folder, never inside config or data folders.
- Python: no TOML files (no `pyproject.toml`). Pin deps in requirements files; run code w/o packaging metadata.
- "Done-done" / production-ready check → read `NEOCORTEX/KNOWLEDGE/SOFTWARE/DONE-DONE`; judge every item vs repo w/ evidence: 🟢 met, 🔴 not met, ❓ only owner knows.
- Pipelines: no GitHub Actions or other GitHub-hosted features; build, test, deploy via owner's own pipelines.

## Avoid
- "Should work now" w/o fresh run.
- Shotgun debugging: several changes at once, "try X and see".
- Drive-by reformatting, renames, refactors.
- Shims for removed code: `_unused` renames, re-exports, `// removed` comments.
- Reverting changes you didn't make; `reset --hard` or `checkout --` unasked.
- Pasting whole files into reply.

## Output
- First sentence: outcome. Then what changed, where (`file:line`), why.
- Evidence: command run + output lines proving it, never full logs. Name anything unverified, skipped, still failing.
- Errors matter-of-fact: where, expected vs actual, cause, fix ("Fails at `auth.spec.ts:42`: expected 200, got 401. Cause: missing auth header. Fix: add it."). No "Uh oh".
