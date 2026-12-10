---
name: book-to-markdown
description: "Use when converting technical/scientific books from PDF, EPUB, HTML, DOCX, ODT, Markdown, or text into one page-free Markdown file per title. Compare multiple formats as corroborating sources; use for extraction, cleanup, calibration, or repair."
---

# Book to Markdown

Produce clean, greppable reference text for agents, not a visually faithful facsimile.
Prioritize stable headings, semantic chunks, plain-text math, tables, captions, and
bibliography entries.

## Default workflow

```text
measure -> hypothesize -> sample -> compare -> whole book -> verify
```

## Before you start

Before calling any script, choose absolute paths for the repository, working
directory, source file, and (when needed) delivery directory. The following are
examples; replace the work, source, and delivery paths with the paths for this
book:

```bash
: "${book_repo:?Set to the absolute path of the book-to-markdown checkout}"
: "${work_dir:?Set to an absolute per-book working directory}"
: "${source_file:?Set to the absolute path of the source book}"
mkdir -p "$work_dir"
cd "$book_repo"
source source_me.sh
```

Run from the `book-to-markdown` checkout after sourcing `source_me.sh`; use the
chosen work directory for outputs. Quote source and output paths in commands.

## Workflow split

- Run a bounded sample first; do not pick extraction tools from word count alone.
- Choose source and pass by evidence.
- Merge corroborating sources only when they add confirmed omissions.
- Run conversion/cleanup with the smallest validated switch set.
- Validate and report before delivery. Source-book archiving is a separate action
  that requires explicit user authorization; the generic workflow does not grant it.

Use the referenced modules for detailed behavior:

- [Source selection and acquisition](references/source_selection.md)
- [Conversion and cleanup details](references/conversion_and_cleanup.md)
- [Repair playbook](references/repair_playbook.md)
- [Verification and delivery](references/verification_and_delivery.md)

## Fast start (PDF example)

```bash
python3 "$book_repo/extract/pdf_raw_text_extraction_to_markdown.py" "$source_file" \
  --measure --json-report "$work_dir/book.measure.json"
```

Then:

```bash
python3 "$book_repo/extract/pdf_raw_text_extraction_to_markdown.py" "$source_file" \
  --output "$work_dir/book.raw.md" --json-report "$work_dir/book.extract.json"
python3 "$book_repo/cleanup/clean_markdown.py" \
  --input "$work_dir/book.raw.md" --output "$work_dir/book.clean.md" \
  --json-report "$work_dir/book.clean.json"
```

Validate the candidate when ready:

```bash
python3 "$book_repo/audit/validate_markdown_v2.py" "$delivery_dir"
```

For this fast-start candidate, validate the generated file directly before it
has been admitted to the delivery directory:

```bash
python3 "$book_repo/audit/validate_markdown_v2.py" \
  "$work_dir/book.clean.md" --json-report "$work_dir/book.validation.json"
```

Source archiving is optional and is not part of fast-start. Only if separately
authorized, follow the preview procedure in [Verification and delivery](references/verification_and_delivery.md);
`--move` changes source-file locations.

Do not create multiple canonical outputs for one title.
