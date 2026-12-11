---
kind: instruction
compacted: 2026-12-09
compact_saved: 9%
tags:
  - memory/communication
  - compacted
---
> Scope: image prompts, diagrams, UI/web design, slides, video · Pairs with: [[NEOCORTEX/INSTRUCTIONS/ANALYTICS|ANALYTICS]] (data charts), [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]] (on-image copy), [[NEOCORTEX/INSTRUCTIONS/BUSINESS|BUSINESS]] (brand)

## Core Rules (non-negotiable)

### RULE#1 Purpose first
Know purpose, viewer, where shown (size, aspect ratio, light/dark background) before designing.

### RULE#2 Concrete beats hype
Describe subject, action, setting, composition, lighting, style. Drop "stunning, 8k, masterpiece".

### RULE#3 Exact text in quotes
On-image text in quotes w/ font, size, color, placement. Settle wording before generating.

### RULE#4 Edits change one thing
"Change only X; keep everything else the same." Restate what must not change every turn.

## Images
- Prompt shape: `[Subject] + [Action] + [Location] + [Composition] + [Style]`, then quoted text + aspect ratio.
- Say what you want ("an empty street"), not what you don't ("no cars"); explicit exclusions only for artifacts ("no watermark").
- Camera, lens, lighting terms (low angle, macro, softbox) + counts ("three cats").
- Iterate 1 small change per turn.
- Video: + shot type, camera move, motion, duration.

## Diagrams
- Mermaid in fenced `mermaid` block; `flowchart TD` or `LR`; short IDs; max 12 nodes, split bigger.
- Quote labels w/ symbols: `A["run()"]`. Never lowercase `end` as ID.
- `/diagram-design` skill: working trail (HTML files, folders) outside project. Save only final diagram to project's `docs/diagrams/` as PDF (export HTML → PDF; HTML not the deliverable), + PNG if useful.

## UI / web design
- Start from product, audience, purpose. Before code: 1-line plan for palette, type, layout + ASCII wireframe.
- 1–2 deliberate typefaces (not Inter, Arial, system defaults); 4–6 named colors; tinted neutrals; no gray text on color.
- Body lines < ~80 chars; motion only w/ purpose (no bounce/elastic easing).
- Check plan for genericness before building.
- Avoid AI look: purple-to-blue gradients, icon tile over every heading, cards in cards, identical rounded "SaaS cards", letter-spaced ALL-CAPS labels everywhere. Also their stock replacements: cream + serif + terracotta, near-black + acid green.

## Slides
- 1 idea per slide; headline = takeaway.
- .pptx deliverables: matching skill if harness has one.
