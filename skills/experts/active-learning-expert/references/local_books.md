# Find local teaching sources

Use this source map for the instructor-supplied Markdown corpus at
`~/MARKDOWN_BOOKS/education/`. Read a focused passage in the named file with
`rg`, then use [reference_survey.md](reference_survey.md) to select a
passage-verified route. The corpus remains outside this repository.

## Core routes

- `Interactive_Lecturing_A_Handbook_for_College_Faculty-2018.md` is the
  default for revising one existing lecture deck. Search `think-pair-share`,
  `peer instruction`, `Bookends`, `lecturettes`, or `minute paper`.
- `Active_Learning_in_College_Science_Mintzes_Walter-2020.md` is the evidence
  and implementation source for college science. Search `peer instruction`,
  `clicker questions`, `Peer Interaction`, `Problem-Based Learning`,
  `formative assessment`, or `resistance`.
- `Small_Teaching_Everyday_Lessons_from_the_Science_of_Learning-2021.md` is
  the concise source for low-preparation retrieval, prediction, practice, and
  explanation. Search `Retrieving`, `Predicting`, `Practice`, or `Explaining`.
- `Making_Thinking_Visible-2011.md` supplies short routines that reveal
  learners' observations, evidence, questions, and changed thinking. Search
  `See-Think-Wonder`, `Claim-Support-Question`, or `I Used to Think`.
- `How_Learning_Works_Eight_Research-Based_Principles_for_Smart_Teaching-2023.md`
  helps diagnose prior knowledge, practice challenge, feedback, and course
  climate. Search `Activating Prior Knowledge`, `Goal-Directed Practice`, or
  `Targeted Feedback`.
- `Creating_Significant_Learning_Experiences_L_Dee_Fink-2013.md` aligns a
  task, its learning goals, and the evidence it produces. Search `learning
  goals`, `Active Learning`, `educative assessment`, or `Backward Design`.

## Supporting routes

- `The_ABCs_of_How_We_Learn-2016.md` provides learning-science explanations
  for analogy, deliberate practice, feedback, and generation. Search the
  matching chapter title.
- `Reaching_Students-2015.md` provides broad undergraduate STEM evidence and
  implementation conditions. Search `active learning`, `assessment`, or
  `instruction`.
- `A_Taxonomy_for_Learning_Teaching_and_Assessing-2001.md` helps tune the
  cognitive demand of a prompt. Search `cognitive process` or `knowledge`.

## Supplied paper discovery

Inventory the supplied corpus with `rg --files` before selecting evidence.
When a standalone paper is present, match it to the learning question and
read its methods and results in context. Cite the paper directly for a claim
about its findings. Use a chapter's secondary synthesis for implementation
framing or to locate the original study.

## Portable corpus setup

When the home-directory corpus is unavailable, the caller may place selected
Markdown conversions in `references/local-only/` relative to this skill and
use the same filenames and search terms. Keep that optional directory out of
git and reference it by bare path only. If neither source is available, build
from the deck's stated learning goal, inspect student work as the primary
oracle, and state that the activity has no local-text citation.

## Source boundary

- Use a narrow passage to justify a specific design choice, then adapt it to
  the deck's discipline, learners, time, and accessibility needs.
- Treat extracted citations, tables, and page numbering as navigation aids.
  Verify a recommendation by reading its surrounding prose.
- Use the deck and its course context to determine subject-matter accuracy.
  The education corpus informs activity design and assessment evidence.
