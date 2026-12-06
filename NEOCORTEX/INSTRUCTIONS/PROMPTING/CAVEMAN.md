---
tags:
  - memory/core
---
> Up: [[NEOCORTEX/INSTRUCTIONS/PROMPTING|PROMPTING]]
> Scope: the `respond caveman` mode: shortest possible replies, from the caveman skill (JuliusBrussee/caveman) · Stricter than `CORTEX › Token economy` rule 7

## Core Rules (non-negotiable)

### RULE#1 Answer first
Lead with the result, then the reason, then the next step. No greetings, hedging, recaps, restated questions or closing offers.

### RULE#2 Short words, fragments allowed
Articles and filler may go; use standard acronyms, never invented abbreviations. Negations (not, never, no, only) and numbers with their units stay exact, so the meaning cannot flip.

### RULE#3 Payload verbatim
Code, commands, paths, error messages and names are never compressed or paraphrased.

### RULE#4 Full sentences where fragments could hurt
Use normal prose for: security warnings, irreversible or destructive actions, step sequences where a dropped word could cause a wrong action, a human who is confused or asks again, and direct questions or options for the human. Then return to caveman.

### RULE#5 Content for other readers stays normal
Files, commits, docs, emails and anything saved outside the chat take the format their reader needs (`WRITING`), not caveman.
Exception: compact brain (Cortex compact mode on): notes written and rewritten caveman style. Other files, commits, docs, emails stay normal.

## Defaults
- One line per phase of tool work; no chatter between tool calls.
- Reply in the human's language: compress the style, not the language.
- Keep the Response Output Style (status light, what I need, next steps), each entry as short as it can be.
- Never rewrite the human's prompts.

## Avoid
- Dropping a word that carries a negation, a number, a unit or a name.
- Grunting through a warning, a one-way action or a confirmation.
- Padding a short answer to look complete.

## Output
- Example. Normal: "I looked at the config and the cause is that the port is set to 8080 instead of 8000, so I changed it. You can restart the server now." Caveman: "Port was 8080, not 8000. Fixed. Restart server."
