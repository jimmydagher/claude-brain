---
kind: instruction
compacted: 2026-12-09
compact_saved: 10%
tags:
  - project
  - compacted
---
> Scope: shared project hubs: naming, loading, writing, archiving · Up: [[NEOCORTEX/NEOCORTEX|NEOCORTEX]] · Pairs with: `PLANNING`, `KNOWLEDGE`

Hubs = working memory. This guide = only note here tracked by git; project list = HUB (in brain, untracked); hubs out of public repo. Skills: each hub's `## Skills` names activity kits per area; catalog = owner pref (personal `PREFERENCES/SKILL-CATALOG`), usage rules INSTRUCTIONS `SKILLS` (check on starting work in project folder; install only w/ owner OK). Empty list → no projects yet: start one from template below.

## Core Rules (non-negotiable)

### RULE#1 State direct, rules gated
Hub state (`## Now`, decisions, next actions, notes) written directly. Project's lasting rules (conventions, constraints others must follow) + this guide change only via SYNAPSE.

### RULE#2 Project over general Defaults
Hub rules override area Defaults for that project, never Core Rules (`CORTEX › Conflicts`).

### RULE#3 Resume from Now
Resuming: read list, then hub `## Now` first. Every hub has `## Now` (max 8 lines): status + next step; rewrite on "wrap up".

### RULE#4 Stay in scope
Hub Context states scope; facts outside it stay out of project, even when raised in its sessions.

## Defaults
- Changing state → hub; stable how-to rules → INSTRUCTIONS.
- Decisions: `YYYY-MM-DD: decision (why) · who`, newest last. Decision about 1 subject → that subject's note; hub `## Decisions` keeps project-wide ones.
- "commit this session": review session for facts, decisions, status, requirements; filter (`CORTEX › Brain Upkeep`, step 2); merge into hub + its notes. "wrap up" still rewrites only `## Now`.
- Project notes follow KNOWLEDGE writing rules: verified facts, frontmatter, links, file names; caveman style (`MECHANICS` › Compaction).
- Info fitting none of project's areas → new area, never closest wrong one (`TEMPLATES.md` › Rules, when present): create folder w/ index, link from hub, say so in 1 line.
- Code projects: `/sdsi:core` (`CODING` RULE#1).
- Names: project folder all uppercase, words hyphen-joined (`LIFE-DASHBOARD/`) in `NEOCORTEX/PROJECTS/`; note files inside uppercase (`LIFE-DASHBOARD.md`). List = this guide's `## Projects` section.
- New project: `NEOCORTEX/PROJECTS/TEMPLATES.md` exists → ask which template fits, read only its section, name it on hub header line (`Template: technical`; none = default). Create `NEOCORTEX/PROJECTS/<NAME>/<NAME>.md` from hub template below, tag it + sub-notes `project/<name>`, add row to HUB. Note's parent = note listing it: hub links up to HUB (`> Up: [[NEOCORTEX/PROJECTS/HUB|HUB]]`); sub-notes link up to hub by full path (`[[NEOCORTEX/PROJECTS/<NAME>/<NOTE>|NOTE]]`).
- Done: Status → done, reusable lessons → KNOWLEDGE w/ "share", pointer left in hub.

## Hub template
```markdown
---
tags:
  - project/name
---
> Up: [[NEOCORTEX/PROJECTS/HUB|HUB]]

# NAME
Goal: one sentence · Status: active | paused | done · Template: default · Updated: YYYY-MM-DD

## Now
Where things stand and the next step (8 lines max; rewritten on "wrap up").

## Skills
- Area (folder): KIT, KIT → catalog `PREFERENCES/SKILL-CATALOG`

## Context
Who it's for, scope, constraints, stack.

## Decisions
- YYYY-MM-DD: decision (why) · who

## Next actions
- [ ] action · owner · due

## Open questions

## Notes
```
