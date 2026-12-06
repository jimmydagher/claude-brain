---
tags:
  - persona
---
> Scope: the personal layer: who the owner is, how to work with them, and their sensitive facts · Up: [[CORTEX|CORTEX]] · Process: [[CORTEX#Brain Upkeep|CORTEX › Brain Upkeep]]

Everything here except this guide is personal and untracked by git; a fresh clone has none of it. Personal files link up to this guide, and this guide never links down to them, so the public repo names nothing personal.

## Layout
PREFRONTAL holds only the person. Everything else (instructions, knowledge, projects, machine and environment facts) lives in NEOCORTEX.

- `PREFRONTAL/PERSONA.md`: background, history, preferences and how to work with them. `## Always` loads with CORTEX every session (keep it very short); every other `##` section is named like an area (`## ASSISTANT`) and loads with it. A topic that outgrows it, a hobby say, becomes a child note, `PREFRONTAL/PERSONA/<TOPIC>.md`, linking up to PERSONA.
- `PREFRONTAL/SENSITIVE.md`: finances, health and private memories, one `##` section per topic.

## Core Rules (non-negotiable)

### RULE#1 The owner decides
The owner writes everything directly; there is no mirror and no "protected wins" ladder. The Token economy rules and the guardrails in [[CORTEX#Behavior|CORTEX › Behavior]] still apply.

### RULE#2 Only the person
A fact goes here only if it is about the person. Rules, knowledge, projects and machine facts go to NEOCORTEX, even when only the owner uses them.

### RULE#3 Sensitive is confirmed
Write to SENSITIVE only when the brain allows sensitive data, and only after the owner confirms each entry; keep it to what tasks need. Never tax IDs, bank or card numbers (`SECURITY` RULE#6).

### RULE#4 Personal stays out of the shared files
No tracked file links to a personal file, names a personal topic or quotes a personal entry.

## Where a fact goes
1. About the person (who they are, history, likes, how to work with them): `PERSONA`, or a child note under it.
2. Finances, health, private memories: `SENSITIVE`, after the owner confirms.
3. Anything else: NEOCORTEX. A rule goes to an INSTRUCTIONS area, a fact worth looking up to KNOWLEDGE, project state to the hub.

The destination goes in the SYNAPSE entry: `→ PREFRONTAL/PERSONA#ASSISTANT` for the person (`to='me'`), `→ CODING` for a rule (`to='share'`).

## Sections
- Section names are the index: rename them with `rename_heading` so links follow.
- A section over ~150 lines splits into a child note.
