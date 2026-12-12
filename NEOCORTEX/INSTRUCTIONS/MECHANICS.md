---
kind: instruction
compacted: 2026-12-09
compact_saved: -8%
tags:
  - memory/core
  - compacted
---
> Scope: how brain loads, caches, reloads; how to write Markdown; note compaction · Pairs with: [[NEOCORTEX/INSTRUCTIONS/PROMPTING|PROMPTING]], `KNOWLEDGE`, [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]]

## Core Rules (non-negotiable)

### RULE#1 On request, then cached for the session
Brain off until human says "use the cortex"/"use your brain" or runs `/cortex`. Then read `CORTEX.md` + instructions index (`NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS.md`) once, open first reply w/ status line from `CORTEX › Session start` (`Cortex brain: connected to **<brain>**`), apply to every task rest of session.

### RULE#2 Read once, reuse from context
File read this session stays in context; later turns reuse from prompt cache. Area files only when task needs, once each; never re-read to "refresh".

### RULE#3 Reload on purpose
Re-read CORTEX, index, area files in use when: human says "reload the brain", told a file changed, or after context compaction (summarizes tool-read files; exact rules gone).

### RULE#4 No hard wraps in Markdown
1 paragraph or list item = 1 line, however long. Editor soft-wraps; never break lines to fit window.

### RULE#5 Compacted notes stay compacted
Note tagged `compacted`: every add or rewrite uses caveman style ([[#Compaction]]). Never add full-prose lines to it.

## Session
- Order: CORTEX, index, persona + prefs `## Always`/`## Now` (one `cortex_load`); then `route(task)` per task (area files + `## <AREA>` sections + named project hub `## Now`); then project notes (list, then hub `## Now`). Knowledge only by search, when stored note may answer. SYNAPSE only when capturing, reviewing, committing; ENGRAM only by search.
- Per-task line comes from `route` ([[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Routing Rules|INSTRUCTIONS › Routing Rules]]) (`Using the **CODING | SECURITY** nodes`); status line once per session, never again.
- Always-on setups import CORTEX in CLAUDE.md (`@path`): loads at start, prompt-cached, survives compaction. Already in context that way → skip read in RULE#1.

## Compaction
Style: caveman (https://github.com/juliusbrussee/caveman). For AI readers only; human-facing docs (README, emails, deliverables) never.
- Drop: articles, filler, pleasantries, hedges; any phrasing not shorter than plain English (plain wins).
- Fragments OK; symbols/shorthand: `→`, `+`, `w/`, `w/o`, `=`, `>`, `<`, `req'd`, `rec'd`, `1`/`2` digits.
- Keep exact: negations (not, never, no, only), numbers + units, names, code, commands, paths, URLs, `[[links]]`, headings (links target them), rule IDs, frontmatter, quoted strings meant to be output verbatim.
- Full sentences for security warnings, destructive/irreversible or ordered steps where a dropped word could mislead.
- Every fact kept; compaction never deletes meaning.
- Done → frontmatter `compacted: YYYY-MM-DD`, `compact_saved: N%` (chars before vs after, body only), tag `compacted`.

## Markdown
- Line breaks only where structure needs: between blocks, list items, table rows, code lines.
- Headings `#`, in order (no `##` → `####` jump). Standalone docs (README, specs): one H1; vault notes use filename as title.
- 1 blank line around headings, lists, tables, code blocks; never 2 in a row.
- `-` bullets, `1.` numbered steps.
- Fenced code w/ language tag (`bash`, `python`, `text`); inline code for names, paths, commands.
- Tables only for real rows/columns; literal `|` in cell → `\|`.
- Vault links = wikilinks w/ vault path: `[[NEOCORTEX/INSTRUCTIONS/CODING|CODING]]`, or `[[NEOCORTEX/INSTRUCTIONS/CODING\|CODING]]` in table. Section: add `#Heading`: `[[NEOCORTEX/INSTRUCTIONS/CODING#Defaults|CODING › Defaults]]`.
- Links follow tree so graph shows structure: note → its folder index (note named like folder; CORTEX top), notes it indexes, or neighbours in own region. Any other reference = plain name in backticks (`SECURITY`, `CORTEX › Brain Upkeep`). One exception: ENGRAM → NEOCORTEX (where committed memory lands); `check_brain.py` warns on rest.
- GitHub files (README): relative Markdown links (GitHub doesn't render wikilinks). External: `[descriptive text](url)`, never "click here" or bare URL.
- Bold sparingly for key terms, never fake heading.
- YAML frontmatter only at top; HTML only for comments (`<!-- -->`).
- Fact true until known day ends w/ `[expires:: YYYY-MM-DD]`. Whole expiring note: `expires: YYYY-MM-DD` in frontmatter. Day passed: Cortex flags it wherever read; don't rely on it, propose update/removal.
- Script-written Markdown (e.g. CHANGELOG from release script): format from script; fix generator, never hand-edit output (next run undoes it).

## Note kinds
Every note has `kind` property: data type it holds, so it's stored + obeyed right. Sort new entry in order:
1. Not an order (fact, description, status)? → `knowledge`. Looked up, never obeyed.
2. Order true only because owner wants it (another competent user could want opposite)? → `preference`. Lives in `PREFRONTAL/PREFERENCES`.
3. Order correct for any competent user? → `instruction`. Lives in INSTRUCTIONS area.
4. Triggered, reusable multi-step procedure (trigger, steps, done-check), loaded only when invoked? → `skill`. Use, find, install: INSTRUCTIONS `SKILLS`.
- `project`: hubs + sub-notes (state, decisions). `system`: brain plumbing (HIPPOCAMPUS, README). `agent` reserved (skill + role + tool scope + own context), unused yet.
- Mixed note: tag by main purpose + `split` in `kind` list (e.g. `kind: [instruction, split]`) until split.
- Instruction may point to preference ("use owner's preferred skills, see PREFERENCES#<AREA>"); never copy preference text into instruction.

## Tags
- Every note starts w/ `tags` property (YAML list); graph colors from it (`.obsidian/graph.json`).
- Lobes, tags, coverage: [[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Lobes|INSTRUCTIONS › Lobes]]. NEOCORTEX hub + index: `memory/core`. CORTEX: `memory/core/entry`; still core, own color group (first in list, wins) paints entry point red.
- Project hubs + sub-notes: `project/<name>` (lowercase, hyphens); PROJECTS guide + project list: `project`. KNOWLEDGE guide + notes: `knowledge`.
- HIPPOCAMPUS notes: `hippocampus`, purple.
- PREFRONTAL notes: `persona` (PERSONA, PREFERENCES, SENSITIVE, setup). `persona` + `knowledge` uncolored (no color group in `.obsidian/graph.json`, matches README).
- `compacted`: note written in caveman style (RULE#5). Uncolored.
- Graph colors checked as set (light + dark themes, color-blind vision) before adding one; new areas join existing lobe.

## Check the brain
On "check the brain": audit + report; change nothing during audit (fixes via SYNAPSE).
- Run `python scripts/check_brain.py` when available: dead links + dead heading links, ambiguous links, links leaving tree, orphans, hard wraps, em dashes, chatbot residue, missing tags, SYNAPSE IDs, repeated lines, slop-list hits, 2 notes w/ 1 name in same scope, knowledge notes w/o `sources`, active hubs not updated 30 days.
- Via Cortex, `cortex_check` also lists facts past `[expires:: …]` + unprotected layout paths.
- Then judge what script can't: one subject spread over differently named notes, rules contradicting across files, rules changing no behavior, area files > ~80 lines, PREFRONTAL sections > ~150, SYNAPSE entries pending > 30 days, `compacted` notes w/ new full-prose lines.

## Avoid
- Hard-wrapped paragraphs or bullets.
- Markdown links (`[x](file.md)`) between vault notes; use wikilinks ([[NEOCORTEX/INSTRUCTIONS/INSTRUCTIONS#Routing Rules|INSTRUCTIONS › Routing Rules]], rule 8).
- Bold lines as headings; code blocks w/o language.
