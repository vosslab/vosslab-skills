# Screenshot storage and embedding conventions

Follow these conventions every time screenshot-docs captures and embeds images.

## Storage location

Store all managed screenshots and animated demonstrations in `docs/screenshots/` at
the repo root.

```
docs/
  screenshots/
    main_window.webp
    settings_dialog.webp
    concept_map_demo.gif
```

Encode final named screenshots as WebP at quality 90 and inspect the encoded image.
Name WebP and GIF files with lowercase ASCII letters, digits, and underscores.
Examples: `main_window.webp`, `login_screen.webp`, `chart_view_dark.webp`, and
`concept_map_demo.gif`.

## Size ceiling and budget

Cap the longer edge of a WebP at 1920 px and keep each WebP under about 1 MB. Keep an
animated GIF at 5 seconds or less, 800 to 1200 px wide, 1 to 15 fps, and under about
5 MB. Use 1 to 4 fps for deliberate terminal states and 8 to 15 fps for smooth GUI or
web motion; see [capture_animation.md](capture_animation.md). GitHub
renders an inline README image downscaled to the text column and opens the
native-resolution file on click, so a 1920 px landscape capture stays crisp in
the column and reveals full detail when clicked. Use that same file for inline and
full-detail viewing. See [postprocess.md](postprocess.md) for the full rationale.

Resize a capture whose longer edge exceeds 1920 px under `/tmp` before copying
it in (see [postprocess.md](postprocess.md) for the full workflow and the /tmp
hook constraint):

```bash
convert /tmp/main_window.png -resize '1920x1920>' /tmp/main_window.png
```

## Capturing screenshots

Prefer the installed `screenshot` console command from the easy-screenshot package.
Target a window by application name with `-A` and narrow by title with `-t`, and set
the output path with `-f`:

```bash
screenshot -A "App Name" -t "main" -f /tmp/main_window.png
```

Fall back to the Python module form, run from the easy-screenshot repo, when the
console command is unavailable:

```bash
cd /Users/vosslab/nsh/easy-screenshot && python3 -m screenshot.screencapture -A "App Name" -t "main" -f /tmp/main_window.png
```

List matching windows first with `--preview` to confirm the app name and title.

Copy the captured image from `/tmp` into the managed folder:

```bash
cwebp -q 90 /tmp/main_window.png -o /tmp/main_window.webp
cp /tmp/main_window.webp docs/screenshots/main_window.webp
rm /tmp/main_window.png
```

## Freshness and pruning

Keep `docs/screenshots/` showing the current app and holding relevant visual evidence.

Refresh on every run:
- Reuse the same descriptive slug for each managed view, so a fresh capture
  overwrites the existing WebP in place and the embeds keep working.
- Re-capture each managed view so the managed image matches the current UI.

Prune stale images after embedding:
- Build the set of `docs/screenshots/*.webp`, legacy `docs/screenshots/*.png`, and GIF paths still
  referenced by a live embed in `README.md` or any `docs/` file. Count Markdown image destinations
  (including linked previews) and HTML `<img src>` values. Resolve them relative to the document
  that contains the embed before comparing paths.
- Remove every managed WebP, legacy PNG, or GIF outside that set as a filesystem change after
  confirming that it has no live embed and is not a `reference_` image. Record the
  removed paths in the current-run verification receipt.

Preserve intentional reference images:
- Name any screenshot worth keeping for history with the `reference_` prefix
  (for example `reference_v1_dashboard.png`).
- Keep `reference_` images during pruning even when no live embed points at them.
- Note the reason a `reference_` image stays in the current-run verification receipt
  so its purpose stays clear.

## Current-run freshness evidence

Use the capture run and the verification receipt as the source of truth for managed
screenshots. Each receipt records the capture time, the managed paths that were
written, the views verified, and any retained reference images or capture gaps.

List the managed assets currently present, oldest modification time first, when a
filesystem freshness inventory is useful:

```bash
find docs/screenshots -type f \( -name '*.webp' -o -name '*.png' -o -name '*.gif' \) -print0 | xargs -0 stat -f '%m %N' | sort -n
```

Apply an age rule each run:
- Treat any managed screenshot not captured and verified for the current UI run as
  stale unless it is an intentional `reference_` image.
- Re-capture stale views and record the newly written asset paths in the current-run
  verification receipt.
- Treat a newly captured asset as current once it is written to
  `docs/screenshots/`, its embed is present in the managed block, and the relevant
  documentation link resolves; no repository-history status is required.

## Embed syntax

Resolve all image sources and full-size links relative to the file that contains the embed.
Use descriptive alt text that names the visible state or result. Use a standalone Markdown image
for a single view, a dense or wide figure, or a view left over after pairing.

From `README.md` at the repo root, static and animated images use the same syntax:

```markdown
![Main window showing the toolbar and canvas](docs/screenshots/main_window.webp)
![Dragging a node reconnects the concept map](docs/screenshots/concept_map_demo.gif)
```

From a file under `docs/` (for example `docs/USAGE.md`):

```markdown
![Main window showing the toolbar and canvas](screenshots/main_window.webp)
```

For a nested file, compute the path from that document's parent directory to
`docs/screenshots/`. For example, `docs/guides/WORKFLOW.md` uses:

```markdown
![Main window showing the toolbar and canvas](../screenshots/main_window.webp)
```

### Side-by-side previews

Prefer two columns to give readers a feel for a project through several legible previews. Show
different screens, scenes, or outputs that are worth browsing together. Link each preview to the
same file at full size and give it a short visible label. Add a caption or a named source-file link
when it helps readers understand or reuse the output.
Place shared legends and recipe links beside the group. Check desktop and phone widths in the
target renderer. Use standalone Markdown images when the table crowds labels, hides detail, or
is unsupported by the target.

Use a GitHub Flavored Markdown pipe table for a comparison or sequence with meaningful column
headers. Introduce the reading order when it matters. Keep each row on one source line.

```markdown
Read left to right to follow chromosomes from condensation to alignment.

| Before alignment | At the metaphase plate |
| --- | --- |
| [![Two condensed chromosomes inside a nuclear envelope](docs/screenshots/mitosis_prophase.webp)](docs/screenshots/mitosis_prophase.webp)<br>**Prophase**<br>Replicated chromosomes condense inside the nucleus. | [![Centromeres aligned between two spindle poles](docs/screenshots/mitosis_metaphase.webp)](docs/screenshots/mitosis_metaphase.webp)<br>**Metaphase**<br>Centromeres align at the metaphase plate. |
```

For browsing screens, scenes, or outputs, use a captioned HTML gallery when the target permits layout
tables and renders the markup. Choose a preview width that fits the document and the images.

```html
<table>
  <tr>
    <td width="50%">
      <a href="docs/screenshots/summary_slide.webp">
        <img src="docs/screenshots/summary_slide.webp" width="400" alt="Summary slide with poster, plot, and review scores">
      </a><br><strong>Movie summary</strong>
    </td>
    <td width="50%">
      <a href="docs/screenshots/guidance_slide.webp">
        <img src="docs/screenshots/guidance_slide.webp" width="400" alt="Slide with a recommended age and an overview for parents">
      </a><br><strong>Content guidance</strong>
    </td>
  </tr>
</table>
```

## Managed screenshot block

Screenshots live inside a managed block bounded by two sentinel comment lines.
The block is the single source of truth for where embeds go, and the sentinels
survive every run so repeat runs stay idempotent.

`readme-docs` may insert the empty block (the two sentinels with nothing between):

```
<!-- screenshots:begin (managed by screenshot-docs) -->
<!-- screenshots:end -->
```

When screenshot-docs runs independently and finds no block, choose a destination
deterministically from the requested documentation scope: use the repository-root
`README.md` when it is in scope; otherwise use the first explicitly requested
existing Markdown file under `docs/`. Insert the exact empty block above in that
target, then populate it. If neither suitable existing target is in the requested
scope, make no asset or documentation change and return a zero-result/missing-target
receipt that names the inspected scope and preserves all existing content.

`screenshot-docs` replaces only the lines BETWEEN the sentinels with the embed
block, and keeps both sentinel lines exactly as written:

```
<!-- screenshots:begin (managed by screenshot-docs) -->
![Main window showing the toolbar and canvas](docs/screenshots/main_window.webp)
![Settings dialog with the theme selector](docs/screenshots/settings_dialog.webp)
<!-- screenshots:end -->
```

### Block contract

- The begin sentinel is exactly `<!-- screenshots:begin (managed by screenshot-docs) -->`.
- The end sentinel is exactly `<!-- screenshots:end -->`.
- screenshot-docs owns everything between the sentinels. Keep the existing layout, order,
  labels, and captions for views that still apply.
- Leave a blank line before the begin sentinel and after the end sentinel. Give each table its
  own blank line on both sides so renderers recognize the table inside the managed block.

### Idempotent replace

Find the two sentinels and replace their inner lines with the complete rendered block content.
For a table, include the surrounding blank lines in `block_content`. The same block content yields
the same document on a repeat run.

```python
import re

begin = "<!-- screenshots:begin (managed by screenshot-docs) -->"
end = "<!-- screenshots:end -->"
new_block = f"{begin}\n{block_content}\n{end}"
pattern = re.compile(rf"^{re.escape(begin)}\n.*?^{re.escape(end)}$", re.MULTILINE | re.DOTALL)
readme_text = pattern.sub(lambda match: new_block, readme_text)
```

### Repeat-run and fallback behavior

- Repeat run with the same views: the block content matches, so the file is unchanged.
- New or updated view: update the affected cell or standalone embed, keeping the other views in order.
- Removed view: drop its cell or standalone embed, then use the live-reference check before pruning (see
  "Freshness and pruning").
- Headless or unavailable capture environment: leave the existing block and project
  documentation unchanged, then add a Known-gaps line to the verification report. An
  empty block (sentinels only) stays empty.

## Screenshots section in README

Place the proof section in `README.md` after the intro paragraph and before setup or usage.
Use a heading that describes what the images show.

Example structure:

```markdown
# Project title

Brief intro paragraph here.

## Explore the editor

<!-- screenshots:begin (managed by screenshot-docs) -->
![Main window showing the toolbar and canvas](docs/screenshots/main_window.webp)
<!-- screenshots:end -->

## Installation
...
```

Docs pages under `docs/` may embed screenshots inline at the relevant point in
the text rather than in a dedicated section.
