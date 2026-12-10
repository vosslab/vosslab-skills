# Conversion and cleanup details

## Baseline conversion

Use the input and output paths from the [skill](../SKILL.md). Supply
`extraction_json` and `cleanup_json` when you need explicit JSON reports.

```bash
python3 extract/pdf_raw_text_extraction_to_markdown.py "$source_file" \
  --output "$raw_file" --json-report "$extraction_json"
python3 cleanup/clean_markdown.py --input "$raw_file" --output "$candidate_file" \
  --json-report "$cleanup_json"
```

## Format-specific commands

Choose the command for the source and inspect its output before cleanup.

```bash
# Image-only PDF. Compare a representative page sample before the full OCR run.
python3 extract/pdf_ocr_text_extraction_to_markdown.py "$source_file" --measure --pages 0-9
python3 extract/pdf_ocr_text_extraction_to_markdown.py "$source_file" --output "$raw_file"

# EPUB, HTML, DOCX, or ODT.
pandoc "$source_file" --to gfm --wrap=none --output "$raw_file"

# DjVu with a usable text layer.
djvutxt "$source_file" "$raw_file"
```

When formatting debris survives plain Pandoc, compare a sample with
`--lua-filter extract/semantic_markdown.lua`. The filter expects Pandoc title
metadata. Supply `--metadata "title:$source_title"` when the source lacks
embedded title metadata and you have a verified title.

For Markdown or text input, use the source as the cleaner input. Use
`tesseract --list-langs` to verify OCR language data before a scan rescue.
For image-only EPUB, confirm the reading order and compare a sample of the
OCR output against the visible source text.
For image-only DjVu, first try OCR on a bounded sample of rendered pages.
For CHM, extract the HTML and use the source's contents order to select and
convert its book pages.

## Calibrated options

- Use bounded sample checks: `--lines START:END`.
- Use `--skip` to isolate one class of cleanup at a time:
  `images`, `html`, `dehyphenate`, `figure-debris`, `reflow`, `ascii`.
- For behavior experiments, use one of:
  `--skip-running-heads`, `--skip-page-numbers`, `--skip-seams`,
  `--skip-heading-synthesis`.
- Use `--running-head-*` overrides for short classifier experiments.
- Keep override changes in the source sample and then re-validate on a full pass only
  when evidence supports the change.

In a cleanup report, `before_lines` follows line-range selection, newline
normalization, and initial fence repairs. The unresolved line-break hyphen
count follows markup cleanup and guarded joins. `after_lines` follows the
later enabled passes. With `--measure`, the report describes simulated text
changes and the input bytes stay intact. Use the report and removal sidecar
to trace individual changes and verify ambiguous joins against the source.

## Structural remediation

For ambiguous active pipe blocks:

```bash
python3 cleanup/wrap_malformed_tables.py \
  --input "$candidate_file" --output "$protected_file" --json-report "$table_json"
```

For MathML cleanup:

```bash
python3 cleanup/mathml_to_latex.py \
  --markdown "$candidate_file" --lines 1200:1800 --json-report "$math_json"
```
