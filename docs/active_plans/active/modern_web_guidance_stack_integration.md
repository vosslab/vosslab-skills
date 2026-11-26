# Plan: Keep modern web guidance within the Vosslab stack

## Goal and context

Give the three Vosslab skills a common reference for modern web development practices and a
clear division of responsibility when applying them in a TypeScript, Rust/Wasm, and CSS project.

## Design philosophy

Before writing custom web behavior, check what HTML, CSS, or a web API already provides in the
project's supported browsers. Apply this to new features as well as existing code. Use custom
code for an application requirement or a browser fallback that the native feature leaves unmet.
Adapt the guide's example to the language, framework, and build tools chosen by the user and
project. Use local textbooks for concepts and worked examples. If sources disagree, use the
current specification for API behavior or deprecation, compatibility data for browser support,
and the tool's own documentation for compiler or binding behavior.

## Skill responsibilities

| Skill | Responsibility |
| --- | --- |
| Modern Web Guidance | Guides modern web development across HTML, CSS, web APIs, accessibility, performance, security, and browser compatibility. Leads the search for legacy web patterns when a project or folder is being modernized. |
| CSS Creative Expert | Implements layout, cascade, theming, motion, and CSS fallbacks. Verifies the rendered result at the project's supported viewport sizes. |
| TypeScript Engineer | Owns application types, typed DOM access, and runtime checks. Uses the compiler to verify types and exercises runtime checks with representative inputs. |
| Wasm Rust Expert | Owns Rust computation, Wasm exports, bindings, and module loading. Verifies that the built module runs in its target host and agrees with native Rust. |

Each specialist should name `$modern-web-guidance:modern-web-guidance`. If it is unavailable or
lacks a relevant guide, use the local references and primary documentation. Offline, distinguish
observed browser behavior from support claims that still need checking.
[Chrome guide catalog](https://developer.chrome.com/docs/modern-web-guidance/guides)

For a named feature or component, search the catalog for the relevant guide. For a requested
folder or project modernization, use Google's `legacy-scan`, inspect each match in context,
and report verified findings. The scanner covers only patterns with detection rules. When edits
are requested, retrieve the matching guide, implement the change with the specialist responsible
for the affected code, then rescan and run the project's relevant tests. Preserve fallbacks
needed by the project's supported browsers.
[Modernization workflow](https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow)

## File scope

| Location | Change |
| --- | --- |
| `skills/experts/` | Update the three entrypoints and reconcile CSS and Wasm passages about when to use current sources. Reuse the tooltip and dialog examples. |
| `docs/CHANGELOG.md` | Record the Wasm integration and the shared guidance on sources and project stack. |
| `docs/active_plans/active/modern_web_guidance_stack_integration.md` | Save this plan when implementation begins. |

## Milestones

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| 1 | Align the three specialists | Add the source-selection rule where each skill chooses its approach. Use the optional plugin's version-independent skill name. | All three can use modern guidance within the project's TS, Rust/Wasm, and CSS stack. |
| 2 | Verify realistic decisions | Try a textbook tooltip workaround, a React DOM example with an unchecked cast, and a Rust/Wasm worker task with a C++ example. Check compiler-only or WASI-only routing, the plugin-absent path, and the existing structure and link checks. | Each specialist selects a technique that fits the project and can also work independently. |

*Plan created with `vosslab-skills:medium-plan-drafter`.*
