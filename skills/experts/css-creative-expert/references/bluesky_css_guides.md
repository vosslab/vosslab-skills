# Bluesky CSS reading list

Use this list to find a guide, worked example, or diagnostic for the CSS problem at hand. The
post links explain where each lead came from; the guide or demo is the technical source. Check
current compatibility for the exact feature, value, or function before adopting it. A demo is
not a production default. The initial pass covered the public likes catalog as of 2026-12-05.

## Layout and design systems

- **Native function and marker recipes.** [WebKit's worked Safari 27.3 examples](https://webkit.org/blog/18661/webkit-features-for-safari-27-3/)
  include a reusable `@function` tint helper, inline `if()`, typed `attr()`, and real list-marker
  content. Use the examples as implementation studies, not a cross-browser support guarantee;
  [MDN marks `@function` limited availability](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function).
  Keep usable color and layout rules outside the enhancement gate, then check computed results
  with missing and invalid inputs. Check [`at-rule()` feature queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@supports#at-rule)
  separately from basic `@supports`; a recognized at-rule does not prove every call returns a
  valid value. For [`::marker`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::marker),
  retain native list markers as the fallback and essential status in real text; test wrapped
  items and assistive-technology output. [Discovery post](https://bsky.app/profile/did:plc:wsvbkey2oifwfbsjbwigre7x/post/3n4pcpzsrsk2s).
- **Structured data is not just a grid.** [Krisztina Zavecz's table/Grid comparison](https://www.htmhell.dev/adventcalendar/2026/12/)
  tests native tables, role-based grids, and table/Grid hybrids with screen readers. Treat the
  results as worked cases, not a universal browser matrix. Preserve a semantic table and usable
  horizontal scrolling when needed; test header associations and cell navigation, especially
  with spanning cells, before changing `display`. Use [WAI's table guidance](https://www.w3.org/WAI/tutorials/tables/)
  for structural markup. [Post](https://bsky.app/profile/did:plc:3ydf7lz34ta65ndyojijynuj/post/3n4mjgsddil2c).
- **Concise CSS recipes.** [Preethi Sam's seven-feature guide](https://css-tricks.com/7-css-features-for-concise-code/)
  includes edge placement with `offset`, block alignment, and attribute-named grid areas.
  [Block `align-content`](https://web.dev/blog/align-content-block) does not require switching
  the container to Flexbox or Grid. Treat [typed `attr()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)
  as a separate support check: gate the exact `grid-area` syntax and retain explicit placement
  outside the enhancement. Test wrapped content, zoom, and narrow widths before shortening rules.
  [Post](https://bsky.app/profile/did:plc:ffm3o4vz473f6q7idxz4pmz7/post/3n4ana5ea2i5a).
- **Layout beyond 12 columns.** [Andy Clarke's guide](https://css-tricks.com/beyond-12-columns/)
  uses Grid for asymmetric compositions. Let content hierarchy choose the tracks; verify reading
  and tab order when the layout collapses. [Post](https://bsky.app/profile/did:plc:ffm3o4vz473f6q7idxz4pmz7/post/3n24u2egd2uug).
- **Native masonry.** [Saleh Mubashar's grid lanes guide](https://piccalil.li/blog/native-masonry-layouts-with-css-grid-lanes/)
  explains `display: grid-lanes`. Keep ordinary Grid as a fallback; check visual order against
  focus order with mixed-height cards. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes)
  marks grid lanes experimental. [Post](https://bsky.app/profile/did:plc:yq64pphzitm6e2fbzvepdb6u/post/3mzpuqvur2u2x).
- **Responsive contexts.** [Ahmad Shadeed's Beyond the Viewport](https://ishadeed.com/article/beyond-the-viewport/)
  and [Site Seeing](https://lab.ishadeed.com/tools/site-seeing/) supply cases beyond named device
  widths. Use the real browser to verify the cases that matter: split view, docked tools, an
  onscreen keyboard, or print. [Post](https://bsky.app/profile/did:plc:fpqsj3rdp2ywlzda43czqo2n/post/3mzkzgfye5k22).
- **Native design-system primitives.** [Declan Chidlow's design-system guide](https://zeroheight.com/blog/new-html-and-css-features-you-should-be-using-in-your-design-system/)
  surveys newer HTML and CSS. When using `sibling-index()` or `sibling-count()` to replace manual
  position variables, verify insertion, removal, and nonmatching siblings. The
  [sibling functions](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count)
  operate on element siblings, not just the ones a selector matches. [Post](https://bsky.app/profile/did:plc:hb64sgx6mf55gwgyrdfaivsh/post/3mx5qxqy4fs2v).
- **Native-first reference.** [Modern Web Guidance](https://developer.chrome.com/blog/modern-web-guidance-v1)
  is the first stop for matching HTML/CSS primitives to target-browser support. The liked
  [TypeScript.fm episode](https://share.transistor.fm/s/f9178037) also discusses this release and
  pure-CSS graphs; use the original guides for implementation. [Release post](https://bsky.app/profile/did:plc:36mrcrcpvfmweffmmhvmnnoi/post/3mzxwgfhpp62q),
  [episode post](https://bsky.app/profile/did:plc:5ascghlt5hfabh4dtltbcchv/post/3n3p3gazrdx2e).
- **CSS agent reference.** The [CSS Reasoning Engine](https://sensiblemnd.github.io/css-reasoning-engine/)
  is a secondary index for generation, review, and refactoring questions. Verify its rules
  rather than adopting or installing them wholesale. [Post](https://bsky.app/profile/did:plc:clzmfa7apjy5m6hhetfc2kfe/post/3n2u3lrkhys2w).
- **CSS/JavaScript responsibilities.** [Kevin Powell's ZurichJS overview talk](https://youtu.be/2JztBKcTULU?si=wSoWo5Kc-RKUaIW8)
  covers scroll-driven animation, typed `attr()`, style queries, and `if()`, according to the
  publisher's description. Use it to identify a candidate for replacing placement or styling
  code, not as a drop-in recipe. Check the exact feature in MDN; [`if()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/if)
  has limited availability, so retain a working declaration outside the enhancement. [Post](https://bsky.app/profile/did:plc:xbj7qbl7qmoo7dpf5dheplex/post/3n3xlo2hzrc2z).
- **Attribute-authored anchor layouts.** [Adam Argyle's Anchored Auto Layout guide](https://nerdy.dev/anchored-auto-layout)
  explains naming, sizing, scoping, and transitioning anchored elements. Its
  [support page](https://anchored-auto-layout.netlify.app/docs/browser-support/) documents an
  experimental, feature-dependent approach: test typed `attr()` and anchoring separately;
  anchor support alone is insufficient. Keep usable normal-flow and popover fallbacks.
  Repeat a component to check anchor-name scoping, then test scrolling, edge flips, and reduced
  motion. The article and support page differ on Firefox verification and scroll behavior;
  verify the chosen recipe on target builds rather than assuming either claim. [Discovery post](https://bsky.app/profile/did:plc:jnj7wcwuvspxdsipmecmx7rs/post/3n42ftme34m2p).
- **Avoid generic visual defaults.** [Shadeed's web personality essay](https://ishadeed.com/article/web-personality/)
  is design critique, not CSS compatibility evidence. Name a content or brand cue and implement
  it in the hierarchy or composition before adding decoration. [Post quoting it](https://bsky.app/profile/did:plc:wjzw74n44kuehrcwoqerbuvn/post/3n3bpbm4pj22w).
- **Parody component sampler.** [Mike Lacher's Slopstrap examples](https://slopstrap.mikelacher.com/)
  pair markup with gradient text, status dots, glowing cards, and a before/after treatment.
  Treat these as demo-only studies in generic decoration, not a production framework or a test
  of AI authorship. Compare the hierarchy with decoration removed; if borrowing an effect,
  check text contrast, reduced motion, and a readable static fallback. [Post](https://bsky.app/profile/did:plc:xbj7qbl7qmoo7dpf5dheplex/post/3n3xalnqrhr2h).

## Typography and form states

- **A small typography reset.** [Stu Robson's typography guide](https://css-tricks.com/taming-typography-modern-css-reset/)
  covers container-relative type, font metrics, and hyphenation. Pick what the project needs;
  test fallback fonts, long words and translated copy, and zoom. [Post](https://bsky.app/profile/did:plc:ffm3o4vz473f6q7idxz4pmz7/post/3mzl4sxtycyex).
- **Better body-copy wrapping.** Try `text-wrap: pretty` where awkward last lines matter.
  [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style)
  describes it as a hint, not a guarantee against orphans. Compare several widths; ordinary wrap
  remains the fallback. [Tip](https://bsky.app/profile/did:plc:mooqspdvf42nvraeqmdh77wv/post/3mzutyon3co25).
- **Trim font-metric space.** Use [`text-box`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)
  for a specific alignment problem, such as a label beside an icon. Test with different fonts,
  scripts, accents, and wrapped lines; trimming removes space at the edges of the text block.
  [Post quoting the Firefox explainer](https://bsky.app/profile/did:plc:55mvy6od2watiacwej7srdkn/post/3mtgulagazc2h).
- **Validation timing.** Use [`:user-invalid`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-invalid)
  to avoid showing errors on untouched required fields. Test pristine, edited, invalid submit,
  and corrected states. Preserve a readable error message; border color alone is insufficient.
  [Tip](https://bsky.app/profile/did:plc:mooqspdvf42nvraeqmdh77wv/post/3n2e73n26as2a).
- **Editable caret.** [Sara Soueidan's caret guide](https://www.sarasoueidan.com/blog/caret-styling-accessibility/)
  explains why text insertion needs a visible cue. Check a customized caret on all field surfaces
  and alongside the normal focus indicator; keep the platform caret if the custom one is worse.
  [Post](https://bsky.app/profile/did:plc:yh22zowuadedswsugd7ndazh/post/3n2g5mxrytk2t).

## Theming and accessible color

- **`light-dark()` fallbacks.** [Martin Underhill's original guide](https://www.tempertemper.net/blog/using-light-dark-without-getting-caught-out)
  and [CSS-Tricks follow-up](https://css-tricks.com/using-light-dark-without-getting-caught-out/)
  separate the authored colors from the browser's own choice of color scheme. Put functional
  foreground/background pairs in the fallback and gate enhancements together where needed;
  verify native controls do not switch against incompatible authored colors. [Post](https://bsky.app/profile/did:plc:ffm3o4vz473f6q7idxz4pmz7/post/3n3ckrbinyrd3).
- **Dynamic theme roles.** [Una Kravets's theming guide](https://una.im/modern-css-theming)
  combines `light-dark()`, custom properties, `contrast-color()`, relative colors, and style
  queries. Test inherited and locally overridden `color-scheme` values, and measure contrast
  against what actually renders rather than treating a color function as a WCAG check. [Post](https://bsky.app/profile/did:plc:kesmfbtx2loscqj7ktw5shtt/post/3moxhtdyaec2y).
- **Theme controls.** [The Theme Toggle Web War](https://css-questions.com/blog/the-theme-toggle-web-war)
  compares System/Light/Dark with a two-state control that switches between System and its
  opposite. Check preference changes and whether users can tell which state is saved; the
  accompanying [liked post](https://bsky.app/profile/did:plc:kc66te46cf4pmnkugea7fe5d/post/3mtwuswoj3s2m) is a parody, not interaction guidance.
- **Color-vision simulation.** Use [Firefox Accessibility Inspector](https://firefox-source-docs.mozilla.org/devtools-user/accessibility_inspector/simulation/index.html)
  or [Chrome DevTools Rendering](https://developer.chrome.com/docs/devtools/rendering/apply-effects)
  to find meanings distinguished by hue alone. Simulations complement, not replace, measured
  contrast or redundant encodings such as labels and shapes. [Tip](https://bsky.app/profile/did:plc:4hm2yozxzsakerfalloor5s6/post/3mzmvkhy32c2s).
- **Test a styled control as a whole.** [TetraLogical's Accessible Components Library](https://tetralogical.com/blog/2026/10/14/accessible-components-library/)
  ships requirements and test scenarios with its examples. Use the relevant keyboard, focus,
  and accessibility checks when changing presentation. [Post](https://bsky.app/profile/did:plc:hb64sgx6mf55gwgyrdfaivsh/post/3mxyuqu76zs2v).

## Motion and interaction demos

- **Audit scroll-event effects.** [Scott Tolinski's standalone tip](https://bsky.app/profile/did:plc:wdrbh3rhrpd2fwgpbmfmbzjh/post/3n5qogvezjs2s)
  suggests reviewing progress bars and scroll-driven animations before replacing handlers. Use
  [MDN's worked timeline guide](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations/Timelines)
  to map scroll offset to keyframe progress; this does not measure loading or work completion,
  or replace JavaScript's nonvisual side effects. Choose the scroller and axis deliberately;
  test nested overflow, reverse scrolling, resizing, and content too short to scroll. Check
  [the exact `scroll()` value](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/scroll)
  on target builds: MDN marks it newly available, not supported on all older browsers. Gate
  the whole decorative animation with `@supports` for the chosen `animation-timeline` value
  and `prefers-reduced-motion: no-preference`, not just the timeline declaration, so unsupported
  browsers do not run a time-based animation instead. Declare the timeline after any `animation`
  shorthand, which resets it. MDN's examples use a nonzero duration for Firefox; verify that
  behavior on the chosen builds. Keep readable static content outside the enhancement and
  retain scripted behavior where it is still required.
- **Retargetable snapshot animation.** [Bramus's interruptible view-transition guide](https://www.bram.us/2026/12/20/retargetable-view-transitions/)
  and the [toolkit documentation](https://raw.githubusercontent.com/GoogleChromeLabs/view-transitions-toolkit/main/docs/retargetable.md)
  explain a JavaScript-assisted workaround, not native CSS retargeting. It keeps prior Web
  Animations running and adds destination-relative deltas, separating translation on the group
  from scaling on the image pair. Treat this as an experimental implementation study; check
  [`startViewTransition()`](https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition)
  and [additive composition](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite)
  separately, then exercise the toolkit on target builds. Its optional pseudo-element
  `getBoxQuads()` path has a hidden-mirror fallback; ordinary element geometry support does not
  prove pseudo-element support. Give participating elements unique transition names. Interrupt
  rapid moves, resizes, entry, and exit; inspect monitored colors and opacity as well as geometry.
  Keep the DOM update usable without transitions and apply it directly under reduced motion.
  [Discovery post](https://bsky.app/profile/did:plc:343p6xcgmvkpz5abgezlgyep/post/3n553h4vy4s2l).
- **Cross-document shared elements.** [Marina Aisa's catalogue-to-product guide](https://marinaaisa.com/blog/view-transitions/)
  pairs image, background, and text snapshots across ordinary page links. Both same-origin
  documents opt in with [`@view-transition`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition);
  preserve working links and enable the enhancement only under
  `prefers-reduced-motion: no-preference`. Give each rendered element a unique
  [`view-transition-name`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-name)
  and reuse that name for its counterpart on the destination page. `match-element` cannot pair
  different documents. Check cross-document support separately from same-document transitions,
  and check [`view-transition-class`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class)
  before sharing timing and stacking rules. Test multiple cards, back/forward navigation,
  reduced motion, and navigation without transitions; duplicate names skip the animation.
  [Discovery post](https://bsky.app/profile/did:plc:tpem4cjgzwlpu5cvevvcsfwn/post/3n4rkbrywg22d).
- **Rolling number columns.** [Haz's commented odometer demo](https://codepen.io/diegohaz/pen/ogWOQWw)
  combines registered `--value`, digit columns, carry math, and hidden leading places. Check
  [`round()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/round),
  [`mod()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod), and
  [`@property`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)
  separately; keep the complete value as real text outside the decorative columns. The demo's
  screen-reader counter follows the animated value, so verify announcements rather than assuming
  it exposes only the final number. Test carry boundaries, zero, rapid reversals, and reduced
  motion. The rolling effect is CSS; demo controls use JavaScript. [Post](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3n4j5puve222o).
- **Tethered notes and visibility.** [Matt Smith's anchor-positioning guide](https://allthingssmitty.com/2026/10/05/css-does-your-tooltip-positioning-now/)
  separates placement from showing a note, using `:has()` on a shared ancestor when trigger and
  note are not siblings. Check [`position-area`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)
  and [`position-try-fallbacks`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-fallbacks),
  not just `anchor-name`. Preserve readable inline notes or a usable unanchored popover; reset
  popover margins/insets deliberately. Repeat components to test anchor identity, then test
  scrolling, corner overflow, keyboard activation, dismissal, and document-order reading.
  Positioning does not supply tooltip or menu semantics. [Post](https://bsky.app/profile/did:plc:xkxizggv35fgflpv4bt7oyyz/post/3mypetk72po2i).
- **Commented 3D carousel.** [Ana Tudor's pure-CSS demo](https://codepen.io/thebabydino/pen/dPXVyqN)
  derives card angles and depth from item count, width, and `tan()`, with an ordered transform
  chain. Study it as a decorative demo, not a complete carousel control. Check
  [`tan()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan) and keep
  `mask-image`, `clip-path`, and `overflow: hidden` off the inner
  [`preserve-3d` container](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-style),
  where those properties flatten its children. The demo slows rather than stops rotation
  for reduced motion; provide a static readable layout and a pause control before real use.
  [Post](https://bsky.app/profile/did:plc:4hm2yozxzsakerfalloor5s6/post/3n4dic4npik2q).
- **Interruptible layout animation.** [Adam Argyle's PropFLIP](https://nerdy.dev/prop-flip)
  uses JavaScript to measure layout and transitions registered CSS values in a transform.
  Interrupt midflight and reverse; inspect radius distortion and text stretching, and make the
  final layout immediate under reduced motion. [Post](https://bsky.app/profile/did:plc:jnj7wcwuvspxdsipmecmx7rs/post/3mzyb4jwcek2p).
- **Scroll-triggered type.** [Brecht De Ruyte's guide](https://utilitybend.com/blog/scroll-triggered-animation-as-the-missing-piece-for-scrollytelling-on-the-web/)
  separates triggering an animation from tying its progress to scroll. His [variable-font demo](https://codepen.io/editor/utilitybend/pen/01a11ae7-8574-73f3-ba33-718ac3e53723)
  animates per-letter spans. Keep the whole word available to assistive tech and readable
  when trigger support or motion is off. [Post](https://bsky.app/profile/did:plc:hb64sgx6mf55gwgyrdfaivsh/post/3myahuowgok2x), [CodePen post](https://bsky.app/profile/did:plc:ojnzjyin5d7wl5jorhfcxmrz/post/3myagvyamev2s).
- **Navigation transitions.** [Haz's demo](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3myg3hlfesk25) shows a navigation indicator moving via View
  Transitions and a label weight change without a visible width jump. Use the
  [View Transition API guide](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
  for implementation and ensure the active state remains clear without the animation.
- **Hover menu paths and tab overflow.** Haz's [menu comparison](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3n3q4e7a2bk2b) and [scrollable tabs note](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3n2ejshphbc2d)
  are interaction examples, not CSS-only recipes. Exercise diagonal and paused pointer paths
  around a submenu, and keyboard focus at both edges of an overflowing tab strip. Route
  interaction design to `ui-ux-engineer`.
- **Text effects.** [Domi Kissi's effect library](https://text-effects.colorion.co/) is a source of
  visual ideas. Keep the underlying text readable with effects unavailable or disabled and only
  animate where it serves the design. [Post](https://bsky.app/profile/did:plc:hb64sgx6mf55gwgyrdfaivsh/post/3mxyvhqjz3s2g).

## Shapes and creative techniques

- **Shared-random mosaic edges.** [Temani Afif's mosaic-grid guide](https://blog.master.dev/random-mosaic-grid/)
  derives matching polygon edges from overlapping images and named `random()` cache keys.
  An unregistered custom property does not freeze a sampled value; the named keys coordinate
  neighboring vertices. These are fixed-configuration decorative studies, not the generic
  responsive layout promised for a later article. Check the exact named-key syntax in
  [MDN's `random()` reference](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/random)
  separately from [experimental `border-shape`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-shape).
  Keep an ordinary non-overlapping rectangular grid without either enhancement; `clip-path`
  alone is only a fallback for the shaped border. Reload and resize to inspect seams, edge
  crops, and overflow. Repeat grids to check intentional sharing: bare named keys are global
  across the document. Preserve useful image alternatives and visible focus if images are links.
  [Discovery post](https://bsky.app/profile/did:plc:koka2zeq5dyisqzzfoneslq6/post/3n5impwed722u),
  [creator's post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3n5ghgxya3c2u).
- **Pentagon construction study.** [Ana Tudor's regular-pentagon demo](https://codepen.io/thebabydino/pen/Abaxxx?editors=0100)
  derives rhombus geometry in SCSS and combines nested overflow clipping with ordered transforms.
  This is a historical decorative demo, not a single-element production component; its source
  imports Compass. Inspect the compiled CSS rather than assuming that dependency is available.
  Use the [transform reference](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform)
  to trace the inverse transforms, then resize and check clipping and alignment before reusing
  the construction. Keep meaningful content outside the decorative geometry.
  [Discovery post](https://bsky.app/profile/did:plc:4hm2yozxzsakerfalloor5s6/post/3n5dlsagogk25).
- **Triangular image windows.** [Tudor's 2013 image demo](https://codepen.io/thebabydino/pen/DdGJPV)
  skews overflow-hidden link containers and counter-skews their images and generated labels.
  The creator preserves it as a historical study and recommends modern `clip-path` instead.
  Compare with [`clip-path: polygon(...)`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path)
  for the actual target browsers; keep ordinary rectangular images and real link text usable
  without clipping. Change the aspect ratio and inspect image distortion, seams, pointer areas,
  and keyboard focus. The demo's hover-only opacity cue and generated labels are not a complete
  accessible-link recipe. [Discovery post](https://bsky.app/profile/did:plc:4hm2yozxzsakerfalloor5s6/post/3n5dlsagogk25).
- **Checkbox corner cutout.** [Haz's standalone tip](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3n4bmjux6sk2s)
  explains a card border derived from checkbox size and gap; the supplied video alt text walks
  through the rounded polygon geometry. This is an experimental demo, not a full control recipe.
  Check [`border-shape`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-shape)
  and [`polygon(round ...)`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/polygon)
  separately; ordinary polygon support does not establish rounding support. Keep a regular
  bordered card and native checkbox usable without the enhancement. Resize and zoom, then test
  label activation, keyboard focus, and clipped text: the shape does not change content flow.
- **Corner geometry.** [Concentric-radius examples](https://bsky.app/profile/did:plc:eaimln3uk5ntgmykcbxrmsyp/post/3mzbqy6qj5s2w) show why nested corners deserve a visual
  check rather than one universal token. [Squircle shorthand tip](https://bsky.app/profile/did:plc:oglecjajotpmtevtstt5mihy/post/3mzphoevdsl2v) is a lead, not a shipping
  guarantee: the [Chromium status entry](https://chromestatus.com/feature/5152215540039680) differs
  from the post's milestone. Check `corner` and `corner-shape` separately; retain a regular
  `border-radius` fallback.
- **Layered gradients and masks.** [Shadeed's Gradient Visualizer](https://lab.ishadeed.com/tools/gradient-visualizer/)
  helps isolate layers before changing a combined background or mask. Verify layer order and text
  contrast in the real component, not just the preview. [Post](https://bsky.app/profile/did:plc:fpqsj3rdp2ywlzda43czqo2n/post/3mxgl5bou7222).
- **CSS-driven shapes and connectors.** [Temani Afif's diagram series](https://blog.master.dev/creating-diagrams-and-graphs-using-modern-css/)
  uses anchors and `border-shape`; compare the [spring](https://css-tip.com/spring-connector/),
  [zig-zag](https://css-tip.com/zig-zag-connector/), and [dynamic nodes](https://css-tip.com/node-connection/).
  Stretch, reverse, and overlap endpoints. Preserve meaningful relationships in text or SVG when
  [experimental `border-shape`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-shape)
  is unavailable. [Series post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3n226rxhvzc2m), [spring post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3mznc2mdm3k2z), [nodes post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3mofnfvexjk2i).
- **Stylized range input.** Afif's [wiggly slider](https://css-tip.com/wiggly-range-slider/)
  keeps a native input under the decorative track. Test arrow keys, focus, touch, and the
  ordinary slider fallback before borrowing the effect. [Post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3moxadchao22d).
- **Layout as input to CSS.** [Agustin Capeletto's Computing with CSS Layout](https://noscript.ing/compute)
  experiments with treating measured box sizes as numbers. Afif's
  [responsive grid guide](https://css-tip.com/grid-information/) and [demo](https://codepen.io/t_afif/full/vEgqgob)
  derive row and column values for equal-width tracks; check after resizing or inserting an item.
  Keep computed geometry separate from essential content state.
  [Layout post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3mzlptlwfhc2g),
  [grid demo post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3mtdydv4yck2b).
- **CSS state-machine study.** [Capeletto's Solitaire port](https://codepen.io/editor/alowpoly/pen/01a232a7-0734-77bf-910e-63958135b9fa)
  credits Wes Cherry's original game. Its About text describes numeric state in a zero-timeline
  transition bank and separate timelines for state and input. Treat this as an experimental,
  demo-only investigation, not a reason to move application logic into CSS. Check registered
  properties and the exact [`animation-timeline`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline)
  behavior on target builds; parsing support does not prove the state machinery works. Trace a
  deal, legal move, undo, and resize before borrowing anything, and assess keyboard operation
  separately. Keep a static explanation or ordinary scripted implementation as the fallback.
  [Discovery post](https://bsky.app/profile/did:plc:fl26qf2ezkfpcjozja5t5ixh/post/3n4fivc3ruc2e).
- **Sibling-driven ornament.** [Jason Sabutis's rose window](https://codepen.io/jsabutis/pen/XJMwrYV)
  uses sibling values for geometry and color. [Firefox bug 2097799](https://bugzilla.mozilla.org/show_bug.cgi?id=2097799)
  is a reason to test repeated parent groups with different counts on the actual target build,
  not to declare `sibling-count()` broken everywhere. [Demo post](https://bsky.app/profile/did:plc:sbv2jskfxe54boogzhgsb4bt/post/3n2hg2nsi7s2r), [bug follow-up](https://bsky.app/profile/did:plc:mhu5ya2asqislku2audcqmtm/post/3n37dqgy33s2g).
- **External SVG parameters.** See [topic_index.md](topic_index.md#experimental-linked-parameters)
  for the Edge sprite example and its icon-identity fallback. [Post](https://bsky.app/profile/did:plc:ddm2y52pos3j7dgcifhz77vs/post/3n3uhj5fqec2e).
- **CSS art studies.** [Capeletto's Saturn](https://codepen.io/alowpoly/pen/XJMVyXW) exposes layers
  you can toggle; his [black hole](https://css.graphics/luminet/) and the
  [CSS LED challenge](https://youtu.be/QK7Hi_YiZyY) offer more composition examples. Afif's
  [confetti post](https://bsky.app/profile/did:plc:kzbz4qsltwkq3baxgue7ju4k/post/3myrs42umnc2u) is a visual demo, not a recipe. Study these as decorative layers,
  not as evidence that CSS-only rendering is preferable. [Saturn post](https://bsky.app/profile/did:plc:mhu5ya2asqislku2audcqmtm/post/3mxhgeomgck2i),
  [black-hole post](https://bsky.app/profile/did:plc:mhu5ya2asqislku2audcqmtm/post/3mtyi25vmkk2i), [LED post](https://bsky.app/profile/did:plc:nftkzupbqfhgc4h2cnaatp5w/post/3n2yjmwygxc24).
- **Historical CSS talk.** [Mathias Bynens's CSSconf EU talk](https://youtu.be/WjP7TEKB7Uo)
  is a historical reference. Check current guidance before reusing a 2014 technique. [Post](https://bsky.app/profile/did:plc:mdzzw3bmt7jyif4bcvuyeboj/post/3n3fg2atoqk24).

## Diagnostics and practice

- **Repair before adding overrides.** [CSS Golf](https://golf.theadminbar.com/) provides target
  comparisons and editable broken CSS, including cascade and positioning puzzles. Use a hole to
  identify the originating declaration and explain the fix before optimizing the stroke count.
  This is a practice tool, not evidence of accessible or production-ready components; test real
  content, zoom, and relevant feature support separately. These [two](https://bsky.app/profile/did:plc:lyk2pixxcmyeu4jrapaq26fy/post/3n3p5fumg3u2p)
  [posts](https://bsky.app/profile/did:plc:nux62joiy464ubu3l25jisu6/post/3n3p5fxl2zcd2)
  discover the same resource, counted once.
