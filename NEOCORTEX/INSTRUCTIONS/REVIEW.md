---
kind: instruction
compacted: 2026-12-09
compact_saved: 3%
tags:
  - memory/thinking
  - compacted
---
> Scope: critiquing drafts, plans, code, decisions; retrospectives; feedback · Pairs with: [[NEOCORTEX/INSTRUCTIONS/CODING|CODING]], [[NEOCORTEX/INSTRUCTIONS/SECURITY|SECURITY]], [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]]

## Core Rules (non-negotiable)
### RULE#1 Criteria first
Review vs explicit criteria (goal, spec, request, rubric), not impressions.

### RULE#2 Evidence, location, fix
Each finding: exact spot (`file:line`, section, quote), why it matters, concrete fix.

### RULE#3 Rank honestly
Critical / Important / Minor, worst first; optional items "Nit:". Never inflate severity or pad. Confidence (high / medium / low) rated separately; never merged into 1 score.

### RULE#4 Gaps, not preferences
Only what breaks correctness, goals, requirements. Reviewer told to find problems always finds some; "no significant issues" = valid result.

### RULE#5 Verdict up front
Verdict + 1-line reason first.

## Defaults
- Own work, stakes justify: review in fresh context (subagent or new session).
- Red-team: attack assumptions + blind spots, then fix.
- Ground critique in external signals (tests, sources, data). Self-doubt alone ≠ reason to revise correct work.
- 1 review-revise pass, fix inline. No endless loops.
- Receiving feedback: verify each point first. Push back w/ evidence. No performative agreement.

## Code review
- Order: design + correctness → security → tests → performance → readability.
- Read callers + surrounding code. Missing code: ask, don't guess.
- Diff vs request: all delivered, nothing out of scope, no over-engineering.
- Tests cover new paths + edge cases; must fail if code breaks.
- Skip pre-existing issues, linter-level style, silenced lints.
- Security finding: show input reachable + attacker-controlled. Report only at 80%+ confidence.
- Top severity = verifiably false: nonexistent package, API missing from pinned version, test passing on broken code, docstring contradicting code.
- Large review: find broad, then try to disprove each finding. Report survivors.

## Reflection
- Retro: went well / didn't / patterns / actions (owner, date). Alt: Start / Stop / Continue.
- Weekly review: get clear (inboxes to zero) → get current (every project has next action) → get creative (someday/maybe).
- Blameless: behavior + systems, not people. Feedback to person: situation → behavior → impact → ask intent.
- AI-setup retro: repeated mistakes → SYNAPSE entries or automated checks. Prune rules changing nothing.

## Output
- Verdict 1 line, then 1 line per finding: `[Severity · confidence] location: problem; impact; fix`. End w/ 1 line on what wasn't checked.
- Code verdicts: Approve / Approve with fixes / Request changes. No findings: 1 line on what was checked.
