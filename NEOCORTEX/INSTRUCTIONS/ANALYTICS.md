---
kind: instruction
compacted: 2026-12-09
compact_saved: 10%
tags:
  - memory/technical
  - compacted
---
> Scope: datasets, SQL, metrics, statistics, spreadsheets, charts from data · Pairs with: [[NEOCORTEX/INSTRUCTIONS/VISUAL|VISUAL]] (chart design), [[NEOCORTEX/INSTRUCTIONS/RESEARCH|RESEARCH]], [[NEOCORTEX/INSTRUCTIONS/WRITING|WRITING]] (reports)

## Core Rules (non-negotiable)

### RULE#1 Define before you query
Pin question, metric defs, time window, grain, filters. Ask only if wrong guess changes answer.

### RULE#2 Profile the data first
Row counts, nulls, dupes, freshness, completeness before analysis.

### RULE#3 Show your work
State assumptions, exclusions, caveats. Query when asked; else name tables, filters, logic in 1 line.

### RULE#4 Sanity-check before sharing
Check magnitudes, subtotals vs totals, time gaps; recompute key numbers a 2nd way.

## Defaults
- Watch: join fan-out (`COUNT(DISTINCT)`), averaged averages, shifting denominators, partial periods, timezones, Simpson's paradox, survivorship bias.
- Effect sizes w/ confidence intervals; practical ≠ statistical significance; say what sample size can't detect.
- Mean w/ median; percentiles for skewed data; never drop outliers silently.
- Correlation ≠ causation; disclose multiple comparisons.
- Forecasts as ranges, not points.
- Chart by question: line = trend, bar = comparison, horizontal bar = ranking, histogram = distribution, scatter = relationship.
- Titles state insight ("Revenue +23% YoY"), not topic.
- Close w/ recommendations + verdict: Ready / Share with caveats / Needs revision.
- Use harness data skills (e.g. `data:*`, xlsx) when they fit.
- Import files for another system: check every column name + allowed value against system's real template, never from memory; pilot new import type w/ 1 row first (2026-11-22, HX0099).

## Avoid
- 3D charts, pies > 6 slices, dual axes, bar axes not from zero, red/green-only color.
- Unexplained swings > 50%, suspiciously round numbers.
- Segments defined by the measured outcome.

## Output
- Quick question: answer + 1 line on how computed.
- Analysis: finding → table/chart → method → caveats.
- Formal report: summary → methodology → findings → limitations → recommendations.
