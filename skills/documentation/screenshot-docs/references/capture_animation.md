# Animated README demonstrations

Use animation when a brief interaction communicates the project's value more clearly
than a static state. Store animated WebP beside static screenshots under `docs/screenshots/` for
GitHub READMEs and docs. Reserve GIF for LibreOffice slide decks that require it.

## Choose animation deliberately

Consider animation for these workflows.

- Dragging, drawing, sorting, or direct manipulation.
- A short command whose changing output is the point.
- A before-and-after transformation.
- A compact workflow with two or three visible steps.
- A transition or response that a still image communicates poorly.

Use a static WebP for stable layout, detailed text, charts, settings, or output readers
need time to inspect. Use a video with playback controls when readers need to pause or seek
through a tutorial. Prefer one focused animation per page.

## Plan the demonstration

Write a one-sentence storyboard before recording:

> Start in [recognizable state], perform [one action], end with [visible result].

Prepare deterministic sample data, hide secrets and personal information, dismiss
notifications, size the window near 16:10, and place the pointer at its starting
position. Record only the app region needed to understand the action.

Start with about five seconds of motion. Adjust the duration to the task and the repo's needs.
For a repeating demo, use about 30 seconds on the finished frame between plays so readers can
inspect the result. Choose a readable size, usually 800 to 1200 px wide, and aim for about 1 MB
or less. Start at 12 fps for app motion or 1 to 4 fps for deliberate terminal state changes.

## Record a local app

On macOS, use the system screen-recording UI (`Shift-Command-5`) to record a selected
region, or use `screencapture -v` and select the region interactively. Save the source
video under `/tmp`, for example `/tmp/project_demo.mov`.

Perform the storyboard once at a readable pace. Use steady pointer motion, calm visual
transitions, and continuous useful action. Re-record until the source sequence is clear.

## Record a web app

Prefer Playwright video recording so the viewport and action sequence are repeatable.
Create a repository-owned capture harness when the demonstration will be refreshed
after UI changes or new features. Follow the project's existing convention; suitable
locations include `scripts/capture_readme_demo.cjs` and
`tests/visual/capture_readme_demo.ts`. Reuse its established Playwright runner and
dependencies.

The harness should set deterministic sample state, viewport, action, completion
condition, and `/tmp` output path. For a CommonJS-based project, a compact harness can
look like this:

```javascript
// scripts/capture_readme_demo.cjs
const { chromium } = require("playwright");

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: { width: 1280, height: 800 },
  recordVideo: { dir: "/tmp", size: { width: 960, height: 600 } },
});
const page = await context.newPage();
const video = page.video();
await page.addInitScript(() => localStorage.clear());
await page.goto("http://localhost:8080/");
await page.getByRole("button", { name: "Run" }).click();
await page.getByText("Complete").waitFor();
await context.close();
await video.saveAs("/tmp/project_demo.webm");
await browser.close();
```

```bash
node scripts/capture_readme_demo.cjs
```

Replace the URL, locator, and wait condition with evidence from the app. Prefer a state
or DOM condition over a fixed timeout when one exists. `context.close()` finalizes the
recorded video under `/tmp`. Document the exact rerun command beside the harness or in
the repository's contributor documentation. Keep recordings and intermediate files in
`/tmp`, then copy only the verified final asset to `docs/screenshots/`.

Use a disposable helper under `/tmp` for exploratory capture work. Once the locator,
state setup, and completion condition are proven, promote a reusable workflow into the
repository's conventional capture-support location. Remove the exploratory helper when
the durable harness is ready.

Record the app's normal presentation motion. Then run the same interaction in a
separate Playwright context with `reducedMotion: "reduce"` and video recording omitted.
Confirm that the result remains understandable through stable UI state, adjacent prose,
or another equivalent cue. Capture a static fallback when that check identifies a
reader outcome that motion alone communicates.

## Convert and optimize

Encode the captured video with FFmpeg's `libwebp_anim` encoder. This example adds a 30-second hold
on the last frame and uses infinite replay with `-loop 0`.

```bash
ffmpeg -i /tmp/project_demo.webm \
  -vf 'fps=12,scale=1100:-1:flags=lanczos,tpad=stop_mode=clone:stop_duration=30' \
  -c:v libwebp_anim -quality 90 -loop 0 -an /tmp/project_demo.webp
```

Check the frame durations and loop count with `webpmux`. Preview the animation in a browser
before copying it into the repository.

```bash
webpmux -info /tmp/project_demo.webp
ls -lh /tmp/project_demo.webp
cp /tmp/project_demo.webp docs/screenshots/project_demo.webp
```

If the file is large, trim nonessential motion or reduce frame rate or width while preserving
legible text and pointer movement.

## Embed accessibly

Use descriptive alt text that states the demonstrated action and result:

```markdown
![Dragging a node reconnects the concept map in real time](docs/screenshots/concept_map_demo.webp)
```

Add nearby prose explaining the same action and result. Use calm transitions and task-relevant
motion. Check that readers with reduced-motion preferences can understand the result from the
prose or a static view.

## Verify freshness

- Watch the rendered WebP from its first frame through the result and the next replay.
- Confirm the final frame holds for the intended interval before replay.
- Confirm the start and final states are both visible long enough to recognize.
- Confirm the frame contains only the intended app, public sample data, and relevant UI.
- Confirm alt text and adjacent prose explain the result on their own.
- Run the same freshness and pruning checks as for WebP screenshots.
