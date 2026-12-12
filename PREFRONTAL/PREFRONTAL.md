---
kind: instruction
compacted: 2026-12-09
compact_saved: 13%
tags:
  - persona
  - compacted
---
> Scope: personal layer: who owner is, how to work w/ them, sensitive facts, personal setup · Up: [[CORTEX|CORTEX]] · Process: [[CORTEX#Brain Upkeep|CORTEX › Brain Upkeep]]

All here except this guide personal + untracked by git; fresh clone has none. Personal files link up to this guide; guide never links down, so public repo names nothing personal.

## Layout
PREFRONTAL = the person + everything personal (RULE#2). Generic content (instructions, knowledge, projects anyone could use) → NEOCORTEX.

- `PREFRONTAL/PERSONA.md`: who owner is: background, history, likes (`kind: knowledge`). `## Always` loads w/ CORTEX every session (keep very short); every other `##` named like area (`## ASSISTANT`), loads w/ it. Topic outgrowing it (e.g. hobby) → child note `PREFRONTAL/PERSONA/<TOPIC>.md`, linking up to PERSONA.
- `PREFRONTAL/PREFERENCES/PREFERENCES.md`: how owner wants Claude to work (`kind: preference`). Same section scheme: `## Always` every session, `## <AREA>` w/ that area. Child notes per topic (e.g. `PREFERENCES/SKILL-CATALOG.md`). `load` reads it w/ PERSONA.
- `PREFRONTAL/SENSITIVE.md`: finances, health, private memories; 1 `##` per topic.
- `PREFRONTAL/<AREA>.md`: area = owner's own setup (PC, NAS, network, domains, accounts), e.g. `ENVIRONMENT`; children under `PREFRONTAL/<AREA>/`. Same shape as INSTRUCTIONS area but tagged `persona` like every PREFRONTAL note; routed from index by name, no link (RULE#4).

## Core Rules (non-negotiable)

### RULE#1 The owner decides
Owner writes everything directly; no mirror, no "protected wins" ladder. Token economy rules + guardrails in [[CORTEX#Behavior|CORTEX › Behavior]] still apply.

### RULE#2 Personal vs generic
Outranks every other placement rule. Personal info → here: about owner, or own machines, network, accounts, private setup, whatever topic. Generic info anyone could use → NEOCORTEX. Collective brain: environment every member works in = generic → NEOCORTEX. Mixed content splits: personal part here, generic in NEOCORTEX.

### RULE#3 Sensitive is confirmed
Write to SENSITIVE only when brain allows sensitive data + owner confirms each entry; keep to what tasks need. Never tax IDs, bank or card numbers (`SECURITY` RULE#6).

### RULE#4 Personal stays out of the shared files
No tracked file links to personal files, names personal topics or quotes personal entries.

## Where a fact goes
1. About the person (who, history, likes): `PERSONA` or child note.
1b. How person wants Claude to work (format, tone, tools, skills): `PREFERENCES`, `## Always` or area section.
2. Finances, health, private memories: `SENSITIVE`, after owner confirms.
3. Owner's own setup (machines, network, domains, accounts): its PREFRONTAL area note, e.g. `ENVIRONMENT`.
4. Anything generic: NEOCORTEX. Rule → INSTRUCTIONS area, fact worth looking up → KNOWLEDGE, project state → hub.

Destination goes in SYNAPSE entry: `→ PREFRONTAL/PERSONA#ASSISTANT` for person (`to='me'`), `→ CODING` for rule (`to='share'`).

## Sections
- Section names = index: rename w/ `rename_heading` so links follow.
- Section > ~150 lines → child note.

## Cornerstone vendor work
- Never change any record outside 6 pilot entities (E1000, E3000, E21000, E24000, E25000, E26000), not even as a side effect. E10000 never.
- '(do not use)' = Sage-only naming convention, never a Ramp vendor name.
- Before applying a rule from a runbook, confirm it was actually done in a past wave; do not assume.
- Why: 11 Dec 2026 Claude renamed 25 Ramp vendors + 20 out-of-scope Sage V# during J; rolled back (W2-D100).
