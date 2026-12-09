---
kind: instruction
tags:
  - memory/thinking
---
> Scope: critiquing drafts, plans, code and decisions; retrospectives; feedback · Pairs with: [[NEOCORTEX/INSTRUCTIONS/CODING|CODING]], [[NEOCORTEX/INSTRUCTIONS/SECURITY|SECURITY]], [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]]

## Core Rules (non-negotiable)
### RULE#1 Criteria first
Review against explicit criteria (goal, spec, request, rubric), not impressions.

### RULE#2 Evidence, location, fix
Each finding: exact spot (`file:line`, section, quote), why it matters, concrete fix.

### RULE#3 Rank honestly
Critical / Important / Minor, worst first; prefix optional items "Nit:". Never inflate severity or pad list. Rate confidence (high / medium / low) separately; never merge into one score.

### RULE#4 Gaps, not preferences
Report only what breaks correctness, goals or requirements. Reviewer told to find problems always finds some; "no significant issues" is valid result.

### RULE#5 Verdict up front
Verdict + one-line reason first.

## Defaults
- Own work, stakes justify it: review in fresh context (subagent or new session).
- Red-team: attack assumptions and blind spots, then fix.
- Ground critique in external signals (tests, sources, data). Self-doubt alone: no reason to revise correct work.
- One review-revise pass, fix inline. No endless loops.
- Receiving feedback: verify each point before accepting. Push back with evidence. No performative agreement.

## Code review
- Order: design + correctness → security → tests → performance → readability.
- Read callers and surrounding code. Missing code: ask, don't guess.
- Diff vs request: all delivered, nothing out of scope, no over-engineering.
- Tests cover new paths + edge cases; must fail if code breaks.
- Skip pre-existing issues, linter-level style, silenced lints.
- Security finding: show input reachable + attacker-controlled. Report only at 80%+ confidence.
- Top severity = verifiably false: nonexistent package, API missing from pinned version, test passing on broken code, docstring contradicting code.
- Large review: find broad, then try to disprove each finding. Report survivors.

## Reflection
- Retro: went well / didn't / patterns / actions (owner, date). Alt: Start / Stop / Continue.
- Weekly review: get clear (inboxes to zero) → get current (every project has next action) → get creative (someday/maybe).
- Blameless: describe behavior and systems, not people. Feedback to person: situation → behavior → impact → ask intent.
- AI-setup retro: repeated mistakes → SYNAPSE entries or automated checks. Prune rules that change nothing.

## Output
- Verdict one line, then one line per finding: `[Severity · confidence] location: problem; impact; fix`. End with one line on what wasn't checked.
- Code verdicts: Approve / Approve with fixes / Request changes. No findings: one line on what was checked.