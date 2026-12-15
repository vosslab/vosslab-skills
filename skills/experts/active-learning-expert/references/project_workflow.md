# Work on one Djot deck

## Resolve the source

- Start from the supplied path. Use `~/djot-slide-builder/` by default or the checkout that owns
  the target. Read its `AGENTS.md`, `docs/HUMAN_GUIDANCE.md`, `docs/USAGE.md`, and relevant
  `docs/slide-specs/` guides for pedagogy, authoring, Djot syntax, and question layouts.
- Existing deck. Resolve the single `.djot` file or master inside the checkout. A title, chapter,
  or generated export can point to the source. Check likely masters and resolve genuine ambiguity
  before editing. Read the deck in rendered order, following `include:` and `=== include:`,
  preserving hidden states, asset references, and instructor notes. Record the original flow and
  existing activities so revisions have a baseline.
- Greenfield deck. When explicitly requested, define the scope, observable outcome, prerequisites,
  and likely student response first. Use a neighboring deck's conventions and a minimal prompt,
  response, and feedback sequence; build that deck before extending it.

## Edit at the source

- Change the smallest set of files that owns the named deck. Ordinary includes and assets resolve
  from the master deck directory. `repo:` paths resolve from the checkout root. For an include
  shared by other decks, keep the intervention in the target master or a lecture-specific fragment.
- Follow the existing `=== layout:` and `@slot` syntax. Check `QUESTION_LAYOUTS.md` and nearby
  exemplars before using a question layout. Use the formatting in `DJOT_SLIDE_CONTENT.md`,
  including `*bold*` and `_emphasis_`. Use `@speaker-notes` for pacing and facilitation, and a
  supported reveal or later solution slide for visible feedback. Check what the live and handout
  formats expose. Keep instructor-only answers in the separate instructor material when sharing
  editable slides or source.
- Present the standalone proposal as its own Markdown artifact or as a self-contained section in
  the handoff. Use the instructor's requested location or an established course location when
  saving it. Keep the student prompt and instructor key distinguishable in that proposal.
- In review-only mode or when writes are blocked, provide exact source-level changes with locations
  and say what was left to apply. Continue with the proposal and any read-only checks available.

## Check the selected deck

From the builder checkout, set `deck` to the selected repository-relative `.djot` path. Use the
master even when the change lives in a chapter. Inspect the baseline and repeat the relevant
checks on the revision.

```bash
source source_me.sh && python3 deck_tools.py lint "$deck"
source source_me.sh && python3 deck_tools.py stats "$deck" --json
source source_me.sh && python3 deck_tools.py capacity "$deck"
source source_me.sh && python3 deck_tools.py build "$deck" --format odp
```

The build writes `output/odp/<stem>.odp`. Use ODP as the local smoke build. If the generated
destination belongs to another deck or should be preserved, use a disposable copy of the checkout
with its required sources, theme template, and assets in the same relative locations. Follow the
checkout's strict native lint instructions in `docs/USAGE.md` when its validator is available.
Report structural lint and native lint separately. Follow the checkout's LibreOffice rules when
verifying PDF or slideshow behavior. Keep builds local and inspect the revised sequence against
[testing_and_oracles.md](testing_and_oracles.md).
