# Verification and audits

## Structural validation

Run the commands from the [skill setup](../SKILL.md). Pass the generated
Markdown as `candidate_file`. Use the legacy validator when a workflow
calls for its additional checks. Both accept an optional `--json-report` path.

```bash
python3 -m audit.validate_markdown_v2 "$candidate_file"
python3 -m audit.validate_markdown_delivery "$candidate_file"
```

Review findings in context, especially title headings, fences, image
residue, active HTML, ASCII characters, and malformed pipe blocks. Confirm
meaningful text, math, and structure against representative source pages.

## Content audits

Pass the Markdown input to inspect as `audit_path` and supply explicit JSON
report paths.

```bash
python3 -m audit.audit_markdown_duplication "$audit_path" --json-report "$duplication_json"
python3 -m audit.audit_markdown_residue "$audit_path" --json-report "$residue_json"
```

Use `--dedup` only for confirmed repeated content. Compare the separate
copy with the source before adopting its changes.
