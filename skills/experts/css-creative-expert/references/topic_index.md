# CSS topic index

Choose the row that matches the visual problem. Use its local example and verification step
with the guidance for the CSS feature or UI pattern. For design ideas or the underlying CSS
model, use [local_books.md](local_books.md) and the searches in [reference_survey.md](reference_survey.md).
For newer guides and demos by topic, see [bluesky_css_guides.md](bluesky_css_guides.md).

| Problem | Guide and local source | Verification move |
| --- | --- | --- |
| Page looks flat or generic | [task_selection.md](task_selection.md); `references/local-only/css-creative/CSS_MagiC_51_Tricks_to_Take_Your_CSS_Skills_to_the_Next_Level-2023.md` | Compare hierarchy, readability, and one deliberately polished state. |
| Background needs depth, layering, or a resilient image treatment | [task_selection.md](task_selection.md); `references/local-only/css-creative/Background_Magic_CSS_The_Complete_Guide_to_Creating_Stunning_Backgrounds-2023.md` | Compare image-loaded, image-failed, and narrow-screen surfaces. |
| Filter, mask, clip, shadow, or blend effect needs craft | [task_selection.md](task_selection.md); `references/local-only/css-creative/CSS_MagiC_51_Tricks_to_Take_Your_CSS_Skills_to_the_Next_Level-2023.md` | Inspect readability, clipping, and compositing on real content. |
| Palette or color atmosphere lacks intent | [testing_and_oracles.md](testing_and_oracles.md); `references/local-only/css-creative/Working_With_Colors_Guide-2016.md` and `references/local-only/css-technical/CSS_Color_Functions-2025.md` | Compare semantic roles in both schemes; delegate measured contrast repair. |
| Gradient syntax or composition needs precision | [testing_and_oracles.md](testing_and_oracles.md); `references/local-only/css-technical/CSS_Gradients_Guide-2020.md` | Check interpolation, fallback color, banding, and text readability. |
| Regions need two-dimensional alignment or reordering | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/A_Complete_Guide_to_CSS_Grid_Layout-2021.md` | Screenshot intermediate widths and inspect overflow and source order. |
| One-dimensional spacing or control alignment is wrong | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/A_Complete_Guide_to_CSS_Flexbox-2026.md` | Check wrapped, empty, and long-label states. |
| Breakpoints multiply or components need local adaptation | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/Unleashing_the_Power_of_CSS-2023.md` and `references/local-only/css-technical/Responsive_Web_Design_with_HTML5_and_CSS-2022.md` | Screenshot the smallest, middle, and largest widths. |
| Cascade or stylesheet architecture is hard to reason about | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/CSS_in_Depth_Second_Edition-2024.md` and `references/local-only/css-technical/Cascade_Layers_Guide-2022.md` | Inspect layer order, specificity, and the winning computed declaration. |
| Selector change loses or overmatches | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/CSS_Selectors-2024.md` and `references/local-only/css-technical/Unleashing_the_Power_of_CSS-2023.md` | Check match scope and computed value without escalating specificity. |
| Repeated values or themes drift | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/CSS_Custom_Properties_Guide-2021.md` | Inspect inherited token resolution, fallbacks, and each theme boundary. |
| Dark theme looks like an inversion | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/Dark_Mode_in_CSS_Guide-2020.md` | Compare semantic color roles and user preference behavior in both schemes. |
| Fluid sizing or transform/filter function is unclear | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/CSS_Functions_Guide-2020.md` | Inspect computed values at the contract's narrow and wide bounds. |
| Overlay or tooltip needs anchored positioning | [Anchored tooltip placement](#anchored-tooltip-placement); `references/local-only/css-technical/CSS_Anchor_Positioning_Guide-2024.md` | Verify fallback placement, viewport edges, keyboard order, and support. |
| Centering depends on unknown content size | [project_workflow.md](project_workflow.md); `references/local-only/css-technical/Centering_in_CSS_Guide-2014.md` | Prefer grid or flexbox, then check both axes with short and long content. |
| SVG needs responsive embedding or a fallback | [testing_and_oracles.md](testing_and_oracles.md); [Experimental linked parameters](#experimental-linked-parameters); `references/local-only/css-technical/Responsive_Web_Design_with_HTML5_and_CSS-2022.md` and `references/local-only/css-technical/SVG_Fallbacks_Guide-2015.md` | Inspect each insertion mode, intrinsic size, fallback, and accessible name. |
| SVG or CSS motion needs choreography | [testing_and_oracles.md](testing_and_oracles.md); `references/local-only/css-creative/SVG_Animations-2017.md` | Record normal and reduced-motion states and inspect transform origin. |
| A secondary generated CSS or SVG example would help exploration | [task_selection.md](task_selection.md); `references/local-only/css-technical/CSS3_and_SVG_with_GPT-4-2024.md` | Rebuild the chosen idea from current primary docs and rendered evidence. |

## Anchored tooltip placement

Use a native help popover to try the placement with a keyboard. Its button supplies the anchor.
In a form, put the help button beside the field's label, outside the label element.
Browsers with native popovers can use the default centered placement when anchor positioning
is unavailable. For older targets, keep essential instructions visible beside the field.

```html
<button type="button" popovertarget="format-tip">Date format</button>
<span id="format-tip" popover>Enter the year, month, and day as YYYY-MM-DD.</span>
```

```css
@supports (position-area: block-start) and (position-try-fallbacks: flip-block) {
  #format-tip {
    inset: auto;
    margin: 0;
    position-area: block-start;
    position-try-fallbacks: flip-block;
  }
}
```

Place the button halfway down the viewport and press Enter. The hint should open above it.
Move the button to the top edge and open it again. The hint should flip below and stay readable.
Disable the CSS block and repeat. The native popover should open in the center and close with
Escape in all three cases. For a tooltip with an arrow, see
[Chrome's position-aware tooltip guide](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/position-aware-tooltips).

## Experimental linked parameters

CSS Linked Parameters can pass values into an external SVG, which reads them with `env()`;
they are not ordinary custom-property inheritance through an `img`. The
[CSSWG draft](https://drafts.csswg.org/css-link-params/) defines the mechanism. As of
2026-12-05, [MDN's compatibility report](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/link-parameters#browser_compatibility)
marks it experimental and not Baseline. Treat it as an experiment, not a production default.
Draft syntax is changing: the demo and explainer use different `param()` separators. Check the
current specification and the exact browser build rather than copying either form blindly.

[Kevin Babbitt's discovery post](https://bsky.app/profile/did:plc:ddm2y52pos3j7dgcifhz77vs/post/3n3uhj5fqec2e)
links to [Edge's sprite-selection demo](https://microsoftedge.github.io/Demos/css-linked-parameters/sprite-sheet/):
an index changes which sprite cell is visible without changing the source URL. Preserve icon
identity in the fallback, not just a successful image load. The demo's declared missing-index
fallback is index 0, Caret Up, while its initial selection is Home. A readable `env()` fallback
can therefore still show the wrong symbol. Use an icon-specific static asset or inline SVG when
unsupported browsers must retain a particular icon; a color fallback alone does not solve this.

For a prototype, compare two instances of the same URL with different indices and colors.
Change only one instance, then remove the parameter declaration and repeat in an unsupported
target browser. Check that instances remain independent, the intended icon survives the fallback,
and its accessible name still matches. The
[Edge explainer](https://github.com/MicrosoftEdge/MSEdgeExplainers/blob/main/SVG/CSSLinkedParameters/explainer.md)
describes `env()` defaults and established static/inline alternatives; the draft requires each
same-URL image to paint with its own styling values. Parsing support alone is not rendering proof.
