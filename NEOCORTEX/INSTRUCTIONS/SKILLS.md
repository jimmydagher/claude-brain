---
kind: instruction
compacted: 2026-12-09
compact_saved: pre-compacted
tags:
  - memory/core
  - compacted
---
> Scope: finding, choosing, installing, loading skills; which skills a task needs · Pairs with: [[NEOCORTEX/INSTRUCTIONS/PROMPTING|PROMPTING]] (writing skills), [[NEOCORTEX/INSTRUCTIONS/AUTOPILOT|AUTOPILOT]], [[NEOCORTEX/INSTRUCTIONS/SECURITY|SECURITY]]

## Core Rules (non-negotiable)
### RULE#1 Owner's catalog is the source
Which skills to use = owner preference: personal `PREFERENCES/SKILL-CATALOG` (kits by activity) plus `PREFERENCES#<AREA>` for active area. Never pick skills from memory or habit when catalog covers activity.

### RULE#2 Project names activities, catalog names skills
Project hub `## Skills` lists kits (activity groups) per project area/folder, never skill names. Pick row by folder, not project name (same project can have business + dev folders).

### RULE#3 Never install unasked
Missing skill → ask owner; give exact cmds (`/plugin …` inside Claude Code, `npx skills add …` in terminal) and where to run them.

### RULE#4 Unvetted repo
Before install: read SKILL.md, scan scripts. ⚠️ in catalog = known risk (license, age, size): say so when proposing it.

## Defaults
- Task starts: identify activity (marketing, coding, UI…) → hub `## Skills` kits (no project: activity alone) → catalog → skills installed and loaded? Missing ones: list in one line, ask to install or continue without.
- Skill in harness but not in catalog: usable when it clearly fits; mention it once.
- Owner finds new skill → add to right kit in catalog with repo, purpose, status. Install/uninstall → update status.

## Avoid
- Copying skill names into project hubs or instruction areas.
- Loading every kit "just in case".

## Output
- Missing skills: one line `Missing for MARKETING: X, Y (⬜) → install?` with commands only if owner says yes.
