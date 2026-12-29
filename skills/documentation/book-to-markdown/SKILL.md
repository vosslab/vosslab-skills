---
name: book-to-markdown
description: "Use when converting technical or scientific books from PDF, EPUB, DjVu, HTML, DOCX, ODT, Markdown, or text into page-free Markdown. Covers source inspection, extraction, cleanup, verification, and repair."
---

# Book to Markdown

Convert files into readable, searchable reference text. Preserve headings, prose,
math, tables, captions, and references in Markdown.

This skill covers conversion-tool use and per-file content validation only.

## Default workflow

```text
measure -> hypothesize -> sample -> compare -> whole book -> verify
```

## Before you start

Run the examples from the book-to-Markdown tools checkout after
`source source_me.sh`. Pass the source as `source_file`, extracted
Markdown as `raw_file`, and cleaned Markdown as `candidate_file`.
Supply report paths explicitly when requesting JSON output.
Use absolute file paths and quote their expansions in commands. Absolute paths
start with `/`, and quoting preserves spaces and other shell characters. For a
relative path that starts with `-`, use `--` when the command supports
end-of-options, or prefix the path with `./`.
Pass `--output "$raw_file"` for every PDF extraction that writes Markdown,
including a page sample. The text-layer extractor otherwise defaults to the
source path with a `.md` suffix and derives its sidecar paths from that output.

```bash
source source_me.sh
```

Run a bounded sample to choose the extraction route. Use source comparison to
confirm omissions before merging another extraction. Verify the resulting text
against representative source passages and run the validators.

For CHM input, use the generic `extract/chm_to_markdown.py` command documented
in the conversion details. It requires `pylibmspack` and Pandoc, extracts with
`ChmArchive` path safety enabled, and follows the source `.hhc` contents sitemap.

- [Source selection and acquisition](references/source_selection.md)
- [Conversion and cleanup details](references/conversion_and_cleanup.md)
- [Repair playbook](references/repair_playbook.md)
- [Candidate validation and content audits](references/verification_and_delivery.md)

## Fast start (PDF example)

```bash
python3 extract/pdf_raw_text_extraction_to_markdown.py "$source_file" \
  --measure --pages 0-9
```

Then:

```bash
python3 extract/pdf_raw_text_extraction_to_markdown.py "$source_file" --output "$raw_file"
python3 cleanup/clean_markdown.py --input "$raw_file" --output "$candidate_file"
```

Validate the generated candidate:

```bash
python3 -m audit.validate_markdown_v2 "$candidate_file"
```
