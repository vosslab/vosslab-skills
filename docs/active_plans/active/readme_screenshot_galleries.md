# Plan: Use image tables for galleries and walkthroughs

## Goal and evidence

Update `readme-docs` and `screenshot-docs` so visual projects show more of their work in less
vertical space. Movie Slide Maker's README shows related outputs in captioned two-column galleries.
The `svg-creative-tools` genetics artwork guide arranges stages in Markdown tables, with a preview,
a sentence about what changed, and a direct link to the source SVG.

The genetics guide's full-width meiosis overview helps readers orient themselves. Its prophase I
legend belongs beside the sequence because it applies to every stage. In a thumbnail check, the
mitosis panels remained recognizable at 160 pixels wide and the dense pachytene labels were hard
to read.

## Design philosophy

Use the space saved by two columns to show enough of the project for readers to get a feel for it.

## Scope and contracts

- `readme-docs` chooses a few views that show different sides of the project. Place the gallery
  before `Quick start`.
  Use a full-width overview when it helps, and introduce a sequence with a short reading cue.
  Preserve existing managed content during handoff.
- `screenshot-docs` documents two copyable patterns. Use a GitHub Flavored Markdown table for a
  sequence or comparison with meaningful column headers. Use a captioned HTML gallery where the
  target permits it. Give each preview descriptive alt text and a full-size link, with an explanatory
  caption or named source link when it helps readers understand or reuse the output.
- Give dense or unpaired figures a standalone embed. Put shared legends and recipes beside the
  sequence. Use the existing sentinels and document-relative paths, preserve gallery grouping on
  refresh, and recognize Markdown and HTML image embeds during pruning.

## File scope

| File or directory | Intended change | Canonical source, for generated output |
| --- | --- | --- |
| `skills/documentation/readme-docs/` | Update the entrypoint, README template, landing-page ideas, and review checklist. | |
| `skills/documentation/screenshot-docs/` | Update the entrypoint and put both patterns and the managed-block rules in `references/embedding.md`. | |
| `docs/CHANGELOG.md` | Record the guidance update. | |

## Milestones

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| 1 | Document both patterns | Add one compact Markdown comparison and one captioned HTML gallery. Include the standalone pattern for wide or dense views. | Authors can choose how to present related images. |
| 2 | Verify the examples | Check desktop and phone widths, links from root and nested docs, repeat refresh, live-embed recognition, and diff whitespace. | Readers can follow the intended order and open the assets after a refresh. |

*Plan created with `vosslab-skills:medium-plan-drafter`.*
