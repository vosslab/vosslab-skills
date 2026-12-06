# Bluesky CSS reading list

Use this list to find a guide, worked example, or diagnostic for the CSS problem at hand. The
post links explain where each lead came from; the guide or demo is the technical source. Check
current compatibility for the exact feature, value, or function before adopting it. A demo is
not a production default. The initial pass covered the public likes catalog as of 2026-12-05.

## Layout and design systems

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
- **Avoid generic visual defaults.** [Shadeed's web personality essay](https://ishadeed.com/article/web-personality/)
  is design critique, not CSS compatibility evidence. Name a content or brand cue and implement
  it in the hierarchy or composition before adding decoration. [Post quoting it](https://bsky.app/profile/did:plc:wjzw74n44kuehrcwoqerbuvn/post/3n3bpbm4pj22w).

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
