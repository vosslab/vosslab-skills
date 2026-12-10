# Verification and delivery

## Delivery validation

Set `book_repo`, `work_dir`, and `delivery_dir` as shown in the main skill before
running these commands. The work directory holds all generated reports.

```bash
python3 "$book_repo/audit/validate_markdown_v2.py" "$delivery_dir" \
  --json-report "$work_dir/book.delivery.json"
```

The current validator checks:

- filename and one-year-per-title constraints
- one canonical H1 and balanced fences
- image residue and active HTML
- ASCII and malformed active table blocks

## Delivery prep

Source archiving belongs to the separate corpus workflow. This generic workflow
allows previewing an archive plan, but source moves must follow that workflow's
authorization and staging rules:

```bash
python3 "$book_repo/audit/archive_processed_sources.py" "$source_root" --dry-run \
  --json-report "$work_dir/book.archive.json"
```

## Corpus audit before edits

```bash
python3 "$book_repo/audit/audit_markdown_duplication.py" "$delivery_dir" \
  --json-report "$work_dir/audit.dup.json"
python3 "$book_repo/audit/audit_markdown_residue.py" "$delivery_dir" \
  --json-report "$work_dir/audit.residue.json"
```

Use `--dedup` only when duplication is a confirmed content-level defect and keep
the deduped review copy for approval.
