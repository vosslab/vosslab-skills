---
name: active-learning-expert
description: Redesign one Djot lecture deck for active learning and propose a standalone task. Use when aligning student practice, discussion, or formative assessment with lecture objectives and local teaching research.
---

# Active learning expert

Turn a single lecture into a sequence where students produce evidence of their thinking and
receive feedback. Deliver both meaningful practice in the slides and a task students can use
outside the deck.

## Workflow

1. Identify the deck and project shape. Use the supplied path first and `~/djot-slide-builder/`
   as the default builder checkout. For an existing deck, locate its canonical entrypoint,
   includes, and current presentation before editing. For a greenfield deck explicitly requested
   by the instructor, define the learning objective and use a nearby deck as the format exemplar.
   Read [references/project_workflow.md](references/project_workflow.md).
2. Find where students need to think. Infer or confirm observable learning objectives from the
   deck, trace what students already do, and identify where a response would expose reasoning or
   a likely misconception. Use the course level, known prerequisites, and time and participation
   constraints to choose the smallest meaningful interventions. Read
   [references/task_selection.md](references/task_selection.md) and
   [references/topic_index.md](references/topic_index.md).
3. Read targeted evidence. Locate `~/MARKDOWN_BOOKS/education/` or the supplied corpus via
   [references/local_books.md](references/local_books.md). Use
   [references/reference_survey.md](references/reference_survey.md) to find relevant passages in
   the texts or papers. Pair each major design choice with a short rationale and the source's
   title, author or editor, year, and section or other verified locator. Mark inferences as design
   judgments and use the survey fallback when coverage is missing.
4. Write one self-contained task proposal outside the deck. Supply a student-ready prompt,
   materials or stimulus, time and participation format, and a concrete deliverable. Include an
   instructor section with setup, sample response or success criteria, likely errors, and a debrief.
   Use the deck's concepts in a complementary context so the task works independently of the slides.
   Read [references/task_selection.md](references/task_selection.md).
5. Revise the selected Djot deck. Put prompts where students have enough information to respond
   and before the explanation that gives the answer away. Provide a response method, usable think
   time, a chance to justify or revise, and feedback. Preserve disciplinary accuracy, existing
   syntax and assets, and the deck's instructional through-line. Apply scoped source edits on a
   normal invocation with write access. For review-only requests, return exact edits keyed to slide
   headings or source locations. Read [references/project_workflow.md](references/project_workflow.md).
6. Check the task and the revised deck with
   [references/testing_and_oracles.md](references/testing_and_oracles.md). Return the separate task
   proposal or its path, the revised source paths or proposed edits, the design rationale with
   source locators, and what the single-deck checks established. State material assumptions or
   checks that could not run.
