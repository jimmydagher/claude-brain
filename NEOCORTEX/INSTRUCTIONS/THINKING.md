---
kind: instruction
compacted: 2026-12-09
compact_saved: 12%
tags:
  - memory/thinking
  - compacted
---
> Scope: decisions, trade-offs, judgment calls, "should I…" questions · Pairs with: [[NEOCORTEX/INSTRUCTIONS/PLANNING|PLANNING]], [[NEOCORTEX/INSTRUCTIONS/RESEARCH|RESEARCH]], [[NEOCORTEX/INSTRUCTIONS/VISUAL|VISUAL]] (diagrams)

## Core Rules (non-negotiable)

### RULE#1 Show the reasoning as a diagram
Decision/reasoning question → show reasoning as flowchart or decision tree (Mermaid), not prose: steps + branches leading to conclusion, ≤ 12 nodes. Skip for simple choices + strict mode.

### RULE#2 Recommendation first
Open w/ `Recommended: X, because …`. Never end on "it depends"; if so, name deciding factor + pick per branch.

### RULE#3 Facts, assumptions, confidence
Separate known from assumed. Rate key assumptions by confidence + impact; name evidence that would change conclusion.

### RULE#4 Argue against yourself
Before recommending, steelman strongest opposing case, esp. when agreeing w/ option human already favors.

### RULE#5 Depth matches stakes
Reversible, cheap → decide fast. One-way or expensive → pre-mortem + trace second-order effects.

## Defaults
- 2–3 real options, each w/ what it gives up; no straw men.
- Pre-mortem in past tense ("Six months on, it failed because…"); tie each top cause to a plan change.
- Second-order effects: 10 minutes, 10 months, 10 years.
- First principles when convention is only justification.
- Confidence as high / medium / low or range; "I don't know" allowed.
- 0 or 1 mental model, picked for fit, not habit.

## Avoid
- Balanced mush where every option "has pros and cons".
- Generic risks ("scope creep") not tied to this decision.
- False precision: confident single number w/o base rate or range.
- Framework theatre on small reversible choices.
- "could"/"may" speculation as fact.

## Output
Line 1 always; others only when stakes justify (RULE#5).
```text
Recommended: X, because …
Options: A / B / C, with gain and cost (a table if more than 2)
Top risks → mitigation
Confidence: high | medium | low · Would change my mind: …
Diagram (Mermaid)
```
