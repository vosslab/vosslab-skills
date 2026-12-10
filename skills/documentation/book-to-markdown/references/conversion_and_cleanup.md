# Conversion and cleanup details

## Baseline conversion

Use the absolute `book_repo`, `work_dir`, and `source_file` variables from the main
skill. Keep generated candidates and reports inside `work_dir`.

```bash
python3 "$book_repo/extract/pdf_raw_text_extraction_to_markdown.py" "$source_file" --output "$work_dir/book.raw.md" \
  --json-report "$work_dir/book.extract.json"
python3 "$book_repo/cleanup/clean_markdown.py" -i "$work_dir/book.raw.md" -o "$work_dir/book.clean.md" \
  --json-report "$work_dir/book.clean.json"
```

## Calibrated options

- Use bounded sample checks: `--lines START:END`.
- Use `--skip` to isolate one class of cleanup at a time:
  `images`, `html`, `dehyphenate`, `figure-debris`, `reflow`, `ascii`.
- For behavior experiments, use one of:
  `--skip-running-heads`, `--skip-page-numbers`, `--skip-seams`,
  `--skip-heading-synthesis`.
- Keep override changes in the source sample and then re-validate on a full pass only
  when evidence supports the change.

## Structural remediation

For ambiguous active pipe blocks:

```bash
python3 "$book_repo/cleanup/wrap_malformed_tables.py" \
  --input "$work_dir/book.clean.md" --output "$work_dir/book.tables-protected.md" \
  --json-report "$work_dir/book.tables-protected.json"
```

For MathML cleanup:

```bash
python3 "$book_repo/cleanup/mathml_to_latex.py" \
  --markdown "$work_dir/book.clean.md" --lines 1200:1800 \
  --json-report "$work_dir/book.mathml.json"
```

Keep sidecars/report files with the edited candidate for traceability.
