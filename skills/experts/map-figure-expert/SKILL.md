---
name: map-figure-expert
description: Use when designing or reviewing maps and data figures.
version: 0.1.0
author: Neil Voss, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [cartography, data visualization, accessibility]
    related_skills: [svg-creator-expert, color-accessibility-expert]
---

# Map and figure expert

Make a map or data figure that answers a specific question. Own the choices that change what
readers infer: geography, data encoding, comparison, labeling, and uncertainty. Use the SVG
creator for vector construction and the color accessibility expert for measured contrast.

## Choose the visual

1. Name the reader, what they should compare or locate, and where they will see the figure.
   Write a one-sentence intended takeaway before choosing marks.
2. Use a map when location, adjacency, distance, or spatial pattern matters. If exact rankings
   matter more than where places are, use a sorted dot plot, bar chart, or table instead.
3. Audit source units, time periods, missing values, and any denominator before styling. Keep
   the editable project or script and record the data source, date, and license.

## Build a map

- [ ] Choose extent and projection for the intended comparison. Favor equal-area projections
  for visual comparisons of physical area across broad extents; use a locally appropriate
  projected CRS for local measurements. Check alignment, extent, and known locations.
- [ ] Match symbol to quantity: fill areas with a rate or other comparable normalized measure;
  use area-scaled symbols when totals matter. Document the denominator and geography vintage.
- [ ] Check geography joins in both directions. Distinguish zero, no data, and suppressed data.
  If small denominators make rates unstable, show or flag that uncertainty.
- [ ] Choose ordered colors for ordered values and a diverging scale only for a meaningful
  midpoint. Explain bins in the legend and use common scale limits for comparable panels.
- [ ] Keep the basemap subordinate. Add labels, locator inset, scale, or orientation when they
  resolve a reading problem. Attribute the data and basemap as required by their licenses.

## Build a data figure

- [ ] Match marks to the question: position for comparisons, lines for ordered change, and
  dots or distribution plots for spread. Use a zero baseline for length-encoded bars.
- [ ] For small samples of continuous measurements, show individual observations when
  appropriate. Preserve pairing or grouping in the display when the claim depends on it.
- [ ] Generate intervals from the plotted data or model. State the interval type and level
  where relevant, the unit of observation, and the sample size in the caption or legend.
  If the interval is unavailable, omit it and state that limitation.
- [ ] Label units, panel definitions, and key comparisons. Keep comparable axes and scales
  consistent; explain any intentional differences. Make missing or suppressed data visible.

## Verify the delivered figure

- [ ] Reconcile sample values against the source, including one edge case such as a zero,
  an unmatched region, or a small group. Check that the main takeaway follows from the data.
- [ ] Inspect the actual export at its final size. Check label collisions, clipping, missing
  marks, contrast, and whether a reader can distinguish essential categories without color.
- [ ] Supply a short text alternative and a caption or longer description with the key pattern;
  provide an accessible data table or equivalent detail when exact values matter. For an
  interactive figure, check keyboard access to equivalent information.
- [ ] Report the output and editable source paths, the key encoding decisions, and the checks
  completed. State any data or rendering limits that remain.

## References

- Use [task_selection.md](references/task_selection.md) to choose a form and
  [topic_index.md](references/topic_index.md) to diagnose a specific visual problem.
- Use [project_workflow.md](references/project_workflow.md) to preserve inputs and exports, and
  [testing_and_oracles.md](references/testing_and_oracles.md) to verify the delivered view.
- Read [design_references.md](references/design_references.md) for source-backed choices and
  worked examples from mapping and visualization.
