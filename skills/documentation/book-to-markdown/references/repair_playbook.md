# Repair playbook

## Purpose and boundary

Use this playbook after the extraction and cleanup scripts produce a candidate reference document.
Optimize for agents that grep and read chunks: clean headings, compact prose,
preserved technical meaning, and recoverable decisions. Do not reproduce print
layout, page numbers, image placement, or a browser-oriented linked table of
contents.

## Evidence loop

For a new technical/scientific book, first measure a representative 6-30 page
spread with `pdf_raw_text_extraction_to_markdown.py --measure --pages ...
--json-report ...`, then make
a hypothesis and test the smallest relevant variation. Use
`pdf_ocr_text_extraction_to_markdown.py` for an OCR comparison and `clean_markdown.py -i INPUT --lines ...
--skip ...` for cleanup A/B tests. Compare JSON reports, removal sidecars, and
source pages.

When two full candidates are difficult to compare by inspection, run
`compare_markdown_candidates.py PRIMARY SECONDARY --json-report REPORT`. Review
both directional unmatched-run lists. Treat them as bounded leads for source
inspection, not proof that either candidate should be copied wholesale. Confirmed
secondary-only content is inserted at the matching semantic location in the
primary candidate.

Run the whole book after the sample supports the settings. Inspect JSON reports
and removal sidecars when a pass changes content or structure.

For self-contained HTML pages, compare plain Pandoc GFM with the bundled
`semantic_markdown.lua` filter when site chrome, classed anchors, decorative
images, or layout containers survive. Confirm that the filtered candidate keeps
the article title/date, heading order, links, code, table cells, image alt text or
nearby captions, and end references. Use `shift-headings=true` only when multiple
chapter H1s belong below the book title.

## Recover flat EPUB hierarchy

Run `epub_structure.py` when visible chapter, section, or topic labels arrive as
plain paragraphs. The compact report measures only declared body matter when an
EPUB landmark is available. It reports native heading count, navigation coverage,
and bounded samples from visually prominent paragraph classes. A paragraph class
also qualifies when its font size is heading-like and a child span supplies the
bold emphasis; this catches exporters that split presentation across elements.

Choose class-to-level rules from repeated source evidence. Inspect every reported
sample for the selected class, especially when it also appears on a title page,
code label, or callout. Use exact-text rules only for stable labels such as
`Conclusion`; class rules take precedence when the final book conclusion needs a
different level from repeated chapter conclusions. Repair starts at the EPUB's
`bodymatter` landmark, or at the explicit `--body-start` spine document, so the
same labels in a printed table of contents stay as prose.

The tool writes a separate EPUB and refuses to overwrite its input. Convert that
candidate through the normal Pandoc filter and cleaner. Compare heading order and
counts with the original source, confirm that leading visual bullets were removed
only from promoted headings, and retain the JSON record of applied class and text
rules. Leave unmatched or ambiguous labels for local Markdown repair rather than
broadening a class rule.

## Defaults and provenance

These defaults were measured on 2026-08-08 from eight technical/scientific
math/CS books (320 body pages for seams and headings, 48 pages for extraction),
100 structured-markup pages, eight legacy geometry conversions for figure debris,
and three unique prose-heavy technical controls.

| Area | Default | Evidence and override signal |
| --- | --- | --- |
| Extractor | structured-first; OCR only for `REVIEW` or `--ocr` experiment | Structured retained 12,557 vs 9,227 OCR words, 48 vs 4 headings, and the target table; re-measure poor scans, image-only, narrative, or non-English books. |
| Gross extraction | word ratio below 0.85 or under about 100 chars/page triggers OCR comparison | Good structured samples ranged 0.989-1.270 ratio and 989-1,931 chars/page; no upper ratio gate because valid O'Rourke was 1.270. |
| Seams | join only open tail plus lowercase prose head; otherwise retain boundary | 60 of 312 seams joined; no false joins in 55 ordinary candidates. Re-measure if OCR punctuation or unusual layout dominates. |
| Running heads | recurrence >= 3, edge distance <= 2 lines, edge fraction >= 0.70, max 90 chars | Position distinguishes de Berg headers from Goodman recurring real sections. Re-measure multi-author furniture and sparse/split headers. |
| Heading synthesis | only dotted multi-level numbered headings | Safely adds headings; all-caps and top-level `N. Title` overlap running heads and require judgment. |
| Figure debris | >= 5 label atoms, figure context within 15 raw lines | 326 of 426 candidate runs had caption evidence. Re-measure code-heavy, uncaptioned, or nontechnical inputs. |

The values in the table are sample-derived defaults. Structural
safeguards remain enabled in every experiment: do not select a pass by word count
alone, do not remove arbitrary angle-bracket text, protect code/tables/lists, and
retain a sidecar for every destructive pass.

## Inspect PDF source pages

Render the full original MediaBox to review reading order, glyphs, and
tables. Use PyMuPDF from the sourced tools checkout; do not use direct
`pdftoppm` or another raster CLI for this review. Capture the raster bytes in
memory or on stdout, and keep the source PDF unchanged. Record source page
number, original MediaBox, CropBox, rotation, and raster dimensions. Enlarge a
region when its relevant marks are too small.

This bounded example opens the source by its explicit path, records original
geometry before changing the render view, resets rotation, and expands CropBox
to the full MediaBox extent in the open document. PyMuPDF's unrotated
CropBox coordinates use a zero vertical origin, so the example translates the
MediaBox origin instead of passing its rectangle directly. It never saves the
PDF or a raster file, so the source is unchanged. Supply one zero-origin page
index per invocation. This example writes that page's PNG bytes to stdout and
its geometry record to stderr.

```python
import sys
import pymupdf

source_file = "/absolute/path/to/source.pdf"
page_index = 0  # zero-origin index; set this to one page per invocation

with pymupdf.open(source_file) as doc:
	# The box and rotation edits affect this open document only. Never call save.
	page = doc[page_index]
	media_box = page.mediabox
	media_box_values = tuple(media_box)
	crop_box = tuple(page.cropbox)
	rotation = page.rotation
	page.set_rotation(0)
	full_page = pymupdf.Rect(media_box.x0, 0, media_box.x1, media_box.height)
	page.set_cropbox(full_page)
	pixmap = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False)
	print(
		f"page={page_index + 1} MediaBox={media_box_values} "
		f"CropBox={crop_box} rotation={rotation} "
		f"raster={pixmap.width}x{pixmap.height}",
		file=sys.stderr,
	)
	sys.stdout.buffer.write(pixmap.tobytes("png"))
```

The page bytes go to stdout and the geometry record goes to stderr. Pipe the
PNG bytes directly to an image viewer; do not redirect stdout to a persistent
image file. Confirm the rendered view shows the whole MediaBox before relying
on it for source review. If PyMuPDF rejects the normalized rectangle or the
render does not show the recorded full-page extent, record the source geometry
and hand off that page as unsupported for this rendering procedure.

Register text coordinates to the raster before checking a glyph. Reopen
the source PDF separately, normalize rotation and CropBox on an in-memory
copy, then extract fresh coordinates, or verify an explicit transform against
matching source anchors. Use the position as a guide and confirm content
visually.

For positioned word reports, inspect
`python3 tools/pdf_region_text.py --help` and pass the source, page, rectangle,
report directory, and output name explicitly. Coordinates are unrotated
MediaBox-relative top-left PDF points; the helper supports only zero-origin
MediaBoxes. The report lists word identifiers, extractor order, and words that
cross the requested rectangle. Check crossers in the full-page render and
establish row or label associations from the source.

In a line-wrap split, join the two word parts and remove the wrapping
hyphen. For a compound printed with a hyphen, retain the hyphen and remove
only the break. Preserve the hyphen and spacing of suspended forms such as
"human- and culture-dependent". If a float interrupts prose, restore the
sentence and keep the printed caption or table with its reference.

After reflow, search prose for a hyphen between letter fragments separated by
spaces or line breaks. Use these matches to locate possible word splits. For
repeated cases, match both fragments and neighboring words to adjacent physical
lines in the source.
Check unwrapped occurrences of the same word and any literal hyphens elsewhere
in the source, including cited titles and proper names. Record each distinct
edit and its source page so a reviewer can replay the changes. Leave ambiguous
spellings for direct inspection.

## Read the audit trail

For the PDF extractors, inspect `<output>.removed.md` and `<output>.report.json`.
For `clean_markdown.py`, inspect `<output>.removed.md` and `<output>.report.json`.
Normal conversions write their default JSON report beside the output. In
`--measure` mode, either script writes JSON only when `--json-report` is supplied.
The compact terminal report supplies counts and bounded samples; the sidecar retains
every removal or structural replacement.

When a pass made a wrong call:

1. Locate the exact source page or original line using the sidecar.
2. Decide whether the issue is a one-off repair or a repeatable rule failure.
3. For a rule failure, reproduce it on a small sample, change only the relevant
   supported switch or threshold, and compare reports and sidecars. Page-aware tests
   can skip running heads, page numbers, seams, or heading synthesis; the four
   `--running-head-*` controls are narrowly scoped classifier experiments.
4. For a one-off, repair the candidate Markdown while preserving the reason in the
   work record. Do not rerun a whole book merely to correct one local exception.

## Repair headings and contents

Keep extraction-promoted Markdown headings. The extractor promotes only exact,
full-line, off-edge siblings of a recurring template that already has one consistent
Markdown heading level elsewhere. Without that marked evidence, it leaves the line
unchanged for review. Normalize only when source pages support the change:

- Make heading levels increase by no more than one level at a time.
- Preserve dotted section numbers and their title together on one line.
- Treat all-caps lines, font-size changes, and top-level `N. Title` as candidates,
  not automatic headings. Reject short figure labels such as `P1` or `II`.
- Keep repeated real sections such as `GLOSSARY` and `REFERENCES`; recurrence alone
  is not a deletion rule.

Replace a broken printed TOC with one plain, non-linked `## Contents` outline in
document order. Indent bullets by heading level and use heading text, including a
number or parent context where available:

```markdown
## Contents

- 2 Algorithms
  - 2.1 Point location
  - 2.2 Triangulation
```

Do not add Markdown anchors or links. Agents navigate these documents by heading
grep plus line offset; duplicate headings make anchor suffixes uninformative. Delete
the garbled printed TOC only after the replacement outline is complete.

## Repair tables

Treat a table as successful when every pipe row has the same column count, includes a
header separator, and leaves no orphaned cell content on its own line. Compare the
table with the rendered source page, retain data over visual alignment, and convert
an exceptional table manually to a compact pipe table.

If inconsistent pipe counts cause mathematical vertical bars to form an ambiguous
pipe block without a delimiter row, run `wrap_malformed_tables.py` with separate
input and output paths. The tool places only those detected blocks in `text` fences
and records their line ranges. It leaves recognizable tables for source-guided
repair. Review the protected candidate before using it; replace the fence with a
source-verified table or labeled prose whenever the original semantics can be
recovered.

Keep equations and code outside a table unless the source truly places them in a
cell. Preserve cell text, units, comparison operators, and labels. If a complex
layout cannot be expressed safely as a pipe table, use a short labeled prose list
rather than inventing geometry.

## Repair references and captions

Make each bibliography entry one line. Join only fragments that clearly belong to
the same author/title/year entry; retain separate entries and report the source
section count as a diagnostic, not a pass/fail gate. OCR makes exact entry counts
unreliable.

Keep figure and table captions as prose. The cleaner drops all image syntax,
HTML-image forms, placeholders, and picture-text blocks as defense in depth; a
caption is retained unless it is itself inside a removed image sentinel. Remove only
figure-label floods supported by the sidecar's caption context. Restore a removed
label run when it carries semantic variables, algorithm steps, or useful map/diagram
text.

## Spot-check preservation

Compare representative output windows to rendered source pages. Include at least:

- a page-spanning paragraph;
- a heading and its section number;
- an inline equation with operators and operands;
- a figure/table caption;
- a multi-row table; and
- a bibliography run.

Confirm that the output has no bare page-number lines, image syntax, active HTML/XML
tags, or raw non-ASCII bytes. These removal checks do not prove quality by themselves:
the source-page checks must show that semantic content survived. Attribute material
word-count changes to reportable passes rather than enforcing a guessed percentage.

Run the [structural validators](verification_and_delivery.md) after
repairing content. Use source-page checks to verify the resulting text.

## Known residual cases

- A real section heading that coincides with its own running head can be
  deleted when the heading is marked once but the furniture repeats at the
  page edge (measured Aug 2026: `Preface` / `Editors and Contributors` in a
  Springer PDF - the classifier's edge-recurrence rule outranks the single
  heading marker). Restore the heading from the removal sidecar when the
  output loses a section that the source clearly starts there.
- OCR-inserted punctuation can leave a missed page seam; keep the visible break or
  repair the local paragraph after comparison, rather than broadening the join rule.
- An enlarged first letter can extract as a one-letter paragraph. Look for a
  standalone capital followed by a lowercase fragment. Rejoin them only when the
  rendered source places the capital at the start of that word. The PDF text layer
  can also omit a visible letter, so use the rendered text to resolve a disputed
  word when the extraction and candidate agree on the suspect spelling.
- A contents locator can appear alone near a page edge and be removed as a folio.
  Compare the original positions of the number, its wrapped entry, and the actual
  folio. Attach the locator to its entry when the source confirms the relationship.
- ASCII conversion can collapse the ends of a locator range when it discards
  the intervening dash. Compare index entries and their locators against the
  source before and after normalization. For a multi-column index, read each
  column in order and keep subentries and continued locators with their entries.
  Map a source range dash to an ASCII hyphen before encoding.
- A centered chapter title can extract as several separate paragraphs. Compare
  the body opener with the contents entry and inspect the original title and
  author positions. Join the title's wrapped lines into one Markdown heading
  and retain the author separately when the source presents a byline.
- A running head or folio can be fused to the first body line. Match repeated
  text in the output to the source's page-edge positions before removing it.
  Check alternating page headers separately, then join the page seam only when
  the adjacent source text belongs to the same paragraph.
- EPUB exporters may encode code as colored paragraph and span fragments without a
  `pre` or `code` container. The text can remain readable while copyable fencing is
  weak. Group and fence those fragments only after a source sample establishes
  stable block boundaries; background color or monospace styling alone is not enough.
- Private-use glyphs and unusual font mappings may survive as numeric entities;
  inspect context before replacing them.
- MathML, SVG, superscript, and subscript conversion is a narrow standalone-cleaner
  capability, not evidence that the structured extractor emitted those forms.
- A book outside the calibrated domain requires a fresh measure/sample comparison
  before enabling destructive cleanup.
