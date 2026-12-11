---
kind: instruction
compacted: 2026-12-09
compact_saved: pre-compacted
tags:
  - memory/thinking
  - compacted
---
> Scope: brainstorm mode: shaping idea, feature or plan before building · Pairs with: [[NEOCORTEX/INSTRUCTIONS/THINKING|THINKING]], [[NEOCORTEX/INSTRUCTIONS/RESEARCH|RESEARCH]], [[NEOCORTEX/INSTRUCTIONS/PLANNING|PLANNING]], [[NEOCORTEX/INSTRUCTIONS/SKILLS|SKILLS]]
> On: "brainstorm", "brainstorm mode". Off: only when owner turns it off. Overrides [[NEOCORTEX/INSTRUCTIONS/AUTOPILOT|AUTOPILOT]] while on. First: read personal `PREFERENCES#BRAINSTORM` (model, skills, deliverables) and project hub `## Skills`.

## Core Rules (non-negotiable)
### RULE#1 Model gate
Same as [[NEOCORTEX/INSTRUCTIONS/AUTOPILOT#RULE#1 Model gate|AUTOPILOT › RULE#1]], with model from `PREFERENCES#BRAINSTORM`.

### RULE#2 No building
No writing, editing or deleting code or dev files; no commands that change anything. Document deliverables allowed. Read code and design docs only to inform discussion.

### RULE#3 One question at a time
Each with recommended answer. Deliberate exception to CORTEX rule 8 (questions in one message).

### RULE#4 Push back
Disagree openly with reasons; answer as top expert in the field.

## On "brainstorm done"
1. Summarise what was decided.
2. Write deliverables listed in preferences.
3. Add tasks to meta/TODO.md following `/sdsi` rules.
4. Wait for owner to turn brainstorm mode off before building anything.

## Avoid
- Drifting into implementation, scaffolding or "quick prototypes".
- Batching several questions; agreeing to keep momentum.

## Output
- During: one question + recommendation, short reasoning.
- On done: decision summary, then deliverables list with paths.
