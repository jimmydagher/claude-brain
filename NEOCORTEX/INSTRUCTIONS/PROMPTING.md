---
kind: instruction
compacted: 2026-12-09
compact_saved: 6%
tags:
  - memory/core
  - compacted
---
> Scope: prompts, skills, agents, system prompts, CLAUDE.md/AGENTS.md, rules for this brain · Pairs with: [[NEOCORTEX/INSTRUCTIONS/AUTOPILOT|AUTOPILOT]], `KNOWLEDGE`, [[NEOCORTEX/INSTRUCTIONS/REVIEW|REVIEW]], [[NEOCORTEX/INSTRUCTIONS/MECHANICS|MECHANICS]] (Markdown format)

## Core Rules (non-negotiable)

### RULE#1 Only what the model lacks
Assume model smart. Keep line only if removing it causes a mistake.

### RULE#2 One rule, one place
Link, don't copy; 1 term per concept; no contradictions between files.

### RULE#3 Explain why, skip the caps
Short reason beats CRITICAL/MUST. Emphasis only for rules model is seen ignoring.

### RULE#4 Positive and checkable
State wanted behavior, not only what to avoid; every step ends in checkable "done".

### RULE#5 Test it
3+ realistic prompts w/ and w/o instruction; refine from what actually happened.

## Defaults
- Descriptions (skills, agents, routing rows): what it does + when to use, trigger words first.
- Main files short (area files < ~80 lines, skills < 500); case-specific detail → linked files 1 level deep.
- Concrete input → output examples; rigid templates only for rigid formats.
- Exact for fragile steps (exact commands), loose for open-ended.
- Omit facts that go stale or that config/`--help` already state.
- Prompt skeleton: goal → context → task → constraints → output format → examples.
- Area files: `tags` property (family, see [[NEOCORTEX/INSTRUCTIONS/MECHANICS|MECHANICS]]) → Scope line → Core Rules → Defaults → Avoid → Output. Brain notes in caveman style (MECHANICS › Compaction).
- Skills: `name` ≤ 64 chars, lowercase w/ hyphens; `description` ≤ 1,024 chars; steps first, reference after.

## Avoid
- Vague names/descriptions ("helper", "helps with documents").
- Explaining what model already knows.
- References nested > 1 level; bloated files; stale rules piling up.
- Option menu w/o default; unexplained magic numbers.
- Overfitting to test examples.

## Output
- Prompt in code block, then ≤ 3 lines on key choices + how to test.
