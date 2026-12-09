---
kind: instruction
tags:
  - memory/core
compacted: 2026-12-04
---
> Scope: how brain loads, caches, reloads; how to write Markdown files · Pairs with: [[NEOCORTEX/INSTRUCTIONS/PROMPTING|PROMPTING]], `KNOWLEDGE`, [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]]

## Core Rules (non-negotiable)

### RULE#1 On request, then cached for the session
Brain off until human says "use the cortex" or "use your brain" (or runs `/cortex`). Then read `CORTEX.md` and instructions index (`NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS.md`) once, open first reply with status line from `CORTEX › Session start` (`Cortex brain: connected to **<brain>**`), apply to every task for rest of session.

### RULE#2 Read once, reuse from context
Brain file read this session stays in context; later turns reuse it from prompt cache. Open area files only when task needs them, once each; never re-read to "refresh".

### RULE#3 Reload on purpose
Re-read CORTEX, INSTRUCTIONS index and area files in use when human says "reload the brain", when told brain file changed, or after context compaction (compaction summarizes tool-read files, so exact rules gone).

### RULE#4 No hard wraps in Markdown
One paragraph or list item = one line, however long. Editor soft-wraps; never insert line breaks to fit narrow window.

## Session
- Order: CORTEX, INSTRUCTIONS index, persona's `## Always` and `## Now` sections first (one `cortex_load`); then area files as tasks need them, plus persona's `## <AREA>` section for area; then project notes (project list, then hub's `## Now`). Knowledge only by search, when stored note may answer task. SYNAPSE only when capturing, reviewing or committing; ENGRAM only by search.
- Per-task announcements follow [[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Routing Rules|INSTRUCTIONS › Routing Rules]] (rule 3) (`Using the **CODING | SECURITY** nodes`); status line once per session, never again.
- Always-on setups import CORTEX in CLAUDE.md (`@path`): loads at session start, prompt-cached, survives compaction. CORTEX already in context that way: skip read in RULE#1.

## Markdown
- Line breaks only where structure needs them: between blocks, list items, table rows, lines of code.
- Headings with `#`, in order (no jump from `##` to `####`). Standalone docs (README, specs): one H1; vault notes use filename as title.
- One blank line around headings, lists, tables, code blocks; never two in a row.
- `-` for bullets, `1.` for numbered steps.
- Code in fenced blocks with language tag (`bash`, `python`, `text`); inline code for names, paths, commands.
- Tables only for real rows and columns; literal `|` in cell written `\|`.
- Vault links = wikilinks with vault path: `[[NEOCORTEX/INSTRUCTIONS/CODING|CODING]]`, or `[[NEOCORTEX/INSTRUCTIONS/CODING\|CODING]]` inside table. Section link adds `#Heading`: `[[NEOCORTEX/INSTRUCTIONS/CODING#Defaults|CODING › Defaults]]`.
- Links follow tree, so graph shows brain's structure: note links to its folder's index (note named like folder; CORTEX at top), notes it indexes, or neighbours in own region. Any other reference = plain name in backticks (`SECURITY`, `CORTEX › Brain Upkeep`). One exception: ENGRAM → NEOCORTEX, showing where committed memory lands; `check_brain.py` warns on rest.
- Files for GitHub (README): relative Markdown links, since GitHub doesn't render wikilinks. External links: `[descriptive text](url)`, never "click here" or bare URL.
- Bold sparingly for key terms, never as fake heading.
- YAML frontmatter only at very top; HTML only for comments (`<!-- -->`).
- Fact that stops being true on known day ends with `[expires:: YYYY-MM-DD]`. Whole expiring note: `expires: YYYY-MM-DD` in frontmatter. Day passed: Cortex flags fact wherever read; don't rely on it, propose update or removal.
- Script-written Markdown file (e.g. CHANGELOG rendered by release script) takes format from script: fix generator, never hand-edit output, or next run undoes edit.

## Note kinds
Every note has `kind` property: what type of data it holds, so it's stored and obeyed correctly. Sort a new entry in this order:
1. Not an order (a fact, description, status)? → `knowledge`. Looked up, never obeyed.
2. Order true only because owner wants it (another competent user could want opposite)? → `preference`. Lives in `PREFRONTAL/PREFERENCES`.
3. Order correct for any competent user? → `instruction`. Lives in an INSTRUCTIONS area.
4. Triggered, reusable multi-step procedure (trigger, steps, done-check), loaded only when invoked? → `skill`. How skills are used, found, installed: INSTRUCTIONS `SKILLS`.
- `project`: project hubs and sub-notes (state, decisions). `system`: brain plumbing (HIPPOCAMPUS, README). `agent` reserved (skill + role + tool scope + own context), not used yet.
- Mixed note: tag by main purpose, add `split` to `kind` list (e.g. `kind: [instruction, split]`) until split.
- An instruction may point to a preference (area rule: "use owner's preferred skills, see PREFERENCES#<AREA>"); never copy preference text into an instruction.

## Tags
- Every brain note starts with `tags` property (YAML list); graph colors come from it (`.obsidian/graph.json`).
- Lobes, their tags and coverage: [[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Lobes|INSTRUCTIONS › Lobes]]. NEOCORTEX hub and INSTRUCTIONS index: `memory/core`. CORTEX: `memory/core/entry`; still core, but own color group (first in list, so wins) paints entry point red.
- Project hubs and sub-notes: `project/<name>` (lowercase, hyphens); PROJECTS guide and project list: `project`. KNOWLEDGE guide and knowledge notes: `knowledge`.
- HIPPOCAMPUS notes: `hippocampus`, purple in graph.
- PREFRONTAL notes: `persona`: the person (PERSONA, SENSITIVE). `persona` and `knowledge` uncolored in graph (no color group in `.obsidian/graph.json`, matches README).
- Graph colors checked as set (light and dark themes, color-blind vision) before one added, so new areas join existing lobe.

## Check the brain
On "check the brain": audit and report; change nothing during audit (fixes go through SYNAPSE).
- Run `python scripts/check_brain.py` when available: dead links and dead heading links, ambiguous links, links leaving tree, orphan notes, hard wraps, em dashes, chatbot residue, missing tags, SYNAPSE IDs, repeated lines, slop-list hits, two notes with one name in same scope, knowledge notes without `sources`, active project hubs not updated for 30 days.
- Through Cortex, `cortex_check` also lists facts past their `[expires:: …]` date and unprotected layout paths.
- Then judge what script can't: one subject spread over differently named notes, rules contradicting each other across files, rules changing no behavior, area files over ~80 lines, PREFRONTAL sections over ~150, SYNAPSE entries pending over 30 days.

## Avoid
- Hard-wrapped paragraphs or bullets.
- Markdown links (`[x](file.md)`) between vault notes; use wikilinks ([[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Routing Rules|INSTRUCTIONS › Routing Rules]], rule 8).
- Bold lines standing in for headings; code blocks without language.
