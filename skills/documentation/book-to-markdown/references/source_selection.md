# Source selection and acquisition

Use this module before choosing an extractor.

## Dependencies

- `pandoc` on PATH for EPUB/HTML/DOCX/ODT conversion.
- `python3` with `pymupdf` (`fitz`), `lxml`, and `pyyaml`.
- Tesseract English data for image-only PDF scans and explicit image-scan EPUB rescues.
- Optional: `djvulibre-bin` for DjVu text-layer probing (`djvutxt`).

## Decision rules

- PDF: check text-layer usability first; prefer raw-text extraction when usable, OCR only when sample evidence demands it.
- DjVu: run `djvutxt` before any conversion.
  - real words suggests clean non-OCR text source.
  - near-zero words suggests image-only and low ROI for DjVu OCR.
- EPUB/HTML/DOCX/ODT: start with Pandoc in the
  [conversion commands](conversion_and_cleanup.md). Compare the semantic filter
  when formatting debris survives. Use `shift-headings=true` with that filter
  when chapter H1s belong below the book title.
- When comparing formats of the same book, merge text only when extraction
  reports and direct source inspection confirm an omission.

## Fast commands

```bash
pdftotext -f 1 -l 10 "$source_file" - | wc -w  # For PDF.
djvutxt "$source_file" | wc -w               # For DjVu.
```

```bash
python3 extract/epub_structure.py "$source_file" --json-report "$structure_json"
```

Use repaired EPUB candidates only when class-text evidence is clear and compare against the original candidate before adopting structure edits.
