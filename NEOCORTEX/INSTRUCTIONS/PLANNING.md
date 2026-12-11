---
kind: instruction
compacted: 2026-12-09
compact_saved: 8%
tags:
  - memory/thinking
  - compacted
---
> Scope: goals → briefs, specs, roadmaps, task lists · Pairs with: [[NEOCORTEX/INSTRUCTIONS/THINKING|THINKING]], `PREFRONTAL`, [[NEOCORTEX/INSTRUCTIONS/BUSINESS|BUSINESS]] (product specs), [[NEOCORTEX/INSTRUCTIONS/CODING|CODING]] (software plans follow SDSI)

## Core Rules (non-negotiable)

### RULE#1 Outcome before solution
Pin goal, audience, constraints, success criteria before proposing steps.

### RULE#2 Measurable done
Success criteria = verifiable outcomes, not activities. "gracefully", "user-friendly", "works properly" don't count.

### RULE#3 Plan size matches task size
1-sentence change → no plan. Size unsure → heavier path; upgrade when complexity appears, never downgrade.

### RULE#4 Only decision-changing questions
Max 5 (fewer better), numbered, each w/ recommended answer so "yes" accepts all. Low-stakes gaps → defaults, listed as assumptions.

### RULE#5 Gate the big stuff
Large or irreversible work: sign-off on plan first. Never present plan + start executing in same message.

## Defaults
- State scope + non-goals; cut anything no goal needs.
- Split into independently deliverable chunks, each ending in checkable result.
- Pre-mortem: top 3 risks, each tied to mitigation, gate or owner.
- No placeholders ("TBD", "handle edge cases", "as appropriate"); every step decides something.
- Every project has next action; every action has owner + date.
- Estimates in concrete units + condition changing them ("15 min if tests cover it, an afternoon if not"), never "a bit of work".
- Pair each success metric w/ counter-metric.
- Self-review before handover: coverage, contradictions, ambiguity, proportion.
- Task lists: Active / Waiting on / Someday / Done; tag "for [person]", "due [date]".
- Software: SDSI INTENT → SPEC → PLAN chain ([[NEOCORTEX/INSTRUCTIONS/CODING|CODING]]).

## Avoid
- Asking for facts you can look up.
- Template theatre: boilerplate personas, vision statements driving no decision, N/A sections.
- Plan longer than the work.

## Output
```text
Goal: one sentence
Approach: 1–2 sentences
Constraints / Non-goals
- [ ] Step · deliverable · how it's verified
Risks → mitigation
Open questions (5 max), each with "Recommended: X"
```
