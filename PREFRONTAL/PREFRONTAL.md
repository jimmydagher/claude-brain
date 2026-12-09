---
kind: instruction
tags:
  - persona
---
> Scope: the personal layer: who the owner is, how to work with them, their sensitive facts and their personal setup · Up: [[CORTEX|CORTEX]] · Process: [[CORTEX#Brain Upkeep|CORTEX › Brain Upkeep]]

Everything here except this guide is personal and untracked by git; a fresh clone has none of it. Personal files link up to this guide, and this guide never links down to them, so the public repo names nothing personal.

## Layout
PREFRONTAL holds the person and everything personal to them (RULE#2). Generic content (instructions, knowledge, projects anyone could use) lives in NEOCORTEX.

- `PREFRONTAL/PERSONA.md`: who the owner is: background, history, likes (`kind: knowledge`). `## Always` loads with CORTEX every session (keep it very short); every other `##` section is named like an area (`## ASSISTANT`) and loads with it. A topic that outgrows it, a hobby say, becomes a child note, `PREFRONTAL/PERSONA/<TOPIC>.md`, linking up to PERSONA.
- `PREFRONTAL/PREFERENCES/PREFERENCES.md`: how the owner wants Claude to work (`kind: preference`). Same section scheme: `## Always` every session, `## <AREA>` with that area. Child notes per topic (e.g. `PREFERENCES/SKILL-CATALOG.md`). `load` reads it with PERSONA.
- `PREFRONTAL/SENSITIVE.md`: finances, health and private memories, one `##` section per topic.
- `PREFRONTAL/<AREA>.md`: an area whose content is the owner's own setup (their PC, NAS, network, domains, accounts), e.g. `ENVIRONMENT`; children under `PREFRONTAL/<AREA>/`. Same shape as an INSTRUCTIONS area but tagged `persona`, like every PREFRONTAL note; routed from the instructions index by name, without a link (RULE#4).

## Core Rules (non-negotiable)

### RULE#1 The owner decides
The owner writes everything directly; there is no mirror and no "protected wins" ladder. The Token economy rules and the guardrails in [[CORTEX#Behavior|CORTEX › Behavior]] still apply.

### RULE#2 Personal vs generic
Outranks every other placement rule. Personal information goes here: about the owner, or their own machines, network, accounts and private setup, whatever its topic. Generic information anyone could use goes to NEOCORTEX. In a collective brain, an environment every member works in is generic and goes to NEOCORTEX, since everyone needs it. Mixed content splits: the personal part here, the generic part in NEOCORTEX.

### RULE#3 Sensitive is confirmed
Write to SENSITIVE only when the brain allows sensitive data, and only after the owner confirms each entry; keep it to what tasks need. Never tax IDs, bank or card numbers (`SECURITY` RULE#6).

### RULE#4 Personal stays out of the shared files
No tracked file links to a personal file, names a personal topic or quotes a personal entry.

## Where a fact goes
1. About the person (who they are, history, likes): `PERSONA`, or a child note under it.
1b. How the person wants Claude to work (format, tone, tools, skills they want): `PREFERENCES`, `## Always` or the area's section.
2. Finances, health, private memories: `SENSITIVE`, after the owner confirms.
3. The owner's own setup (machines, network, domains, accounts): its PREFRONTAL area note, e.g. `ENVIRONMENT`.
4. Anything generic: NEOCORTEX. A rule goes to an INSTRUCTIONS area, a fact worth looking up to KNOWLEDGE, project state to the hub.

The destination goes in the SYNAPSE entry: `→ PREFRONTAL/PERSONA#ASSISTANT` for the person (`to='me'`), `→ CODING` for a rule (`to='share'`).

## Sections
- Section names are the index: rename them with `rename_heading` so links follow.
- A section over ~150 lines splits into a child note.
