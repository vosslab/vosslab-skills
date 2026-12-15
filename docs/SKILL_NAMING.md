# Skill naming convention

This is the vosslab-wide convention for naming Agent Skills so skill folder
names stay distinct, predictable, and free of collisions with plugin skills
and Claude Code harness built-ins. Apply it to every skill under `skills/`
in this repo and any sibling vosslab repos that ship skills.

Category folders organize the catalog but do not change skill names or
invocation syntax. Public skills live at
`skills/<category>/<skill-name>/SKILL.md`; the final folder still matches the
frontmatter `name` exactly. Each direct category is discovered from its
`CATEGORY.md`; choose the category whose metadata best describes the skill's
primary workflow role. Specialist skills use the `-expert` or `-engineer`
suffix, and the shared parity gate discovers those suffixes across categories.

## Rules

1. **Front-load the distinguisher.** The first two hyphen-delimited tokens of a
   skill name carry its identity. Tokens 3+ are not a recall surface: users
   who type `/<name>` into the skill menu remember the first two tokens of
   the slash command, not the suffix.
2. **First-3-character prefix uniqueness.** No two active vosslab skills may
   share the same first three characters. This is a stricter form of rule 1
   that catches near-collisions like `web-` vs `webwork-`. Skills prefixed
   with `old-` are exempt (deprecation marker). A deliberate presentation
   variant pair may be exempt only when each description names the selection
   boundary and the pair is recorded in
   `index_lib/list_loaded_skills.py INTENTIONAL_PREFIX_GROUPS`.
3. **Avoid plugin and harness leading tokens.** Do not use a leading token
   that overlaps with a currently-loaded plugin skill or a harness built-in
   (see the reserved list below). Use
   `index_lib/list_loaded_skills.py --check <candidate>` and
   `index_lib/list_loaded_skills.py --collisions` to verify.
4. **No redundant tokens** such as `-skill`, `-tool`, or `-helper`.
5. **Frontmatter `name:` must match the directory name** exactly.
6. **Verb-first for process skills, domain-noun-first for specialists.**
   - **Process / cross-cutting skills** (those whose leading token would be
     a generic process verb like `manager`, `review`, `audit`, `read`,
     `execute`, `plan`): use verb-first ordering. The leading verb is the
     user's recall anchor. Examples: `blueprint-plan-drafter`,
     `delegate-manager-to-subagents`, `audit-code-reviewer`.
   - **Domain-specialist skills** (those whose leading token is unique
     domain vocabulary like `bptools`, `webwork`, `typescript`, `pyside6`,
     `computer-vision`): use agent-form suffix (`-writer`, `-engineer`,
     `-expert`, `-builder`). The domain token at position 1 already carries
     identity; the suffix names what the skill is. Examples:
     `bptools-writer-expert`, `typescript-engineer`, `vision-expert`.
   - Long names are fine when the extra tokens add searchable keywords
     (`delegate-manager-to-subagents`, `blueprint-plan-drafter`,
     `html-game-parallel-builder`). What matters is that the first
     two tokens carry identity; tokens 3+ are bonus keywords.
7. **`old-` prefix marks deprecated skills.** Use `old-<original-name>` for
   skills retained for occasional reference but no longer recommended for
   daily use. Old-skills are exempt from rules 2 and 3.
8. **Skill markdown files must not use `..` paths to leave the skill
   folder.** `..` references that exit the skill (e.g.
   `[name](../other-skill/SKILL.md)` or `[docs/X.md](../../docs/X.md)`)
   break when the skill is loaded outside this repo (personal overlay,
   marketplace plugin cache). Use plain backticked names instead
   (`` `audit-code-reviewer` ``, `` `docs/PYTHON_STYLE.md` ``). Internal
   `..` references that stay within the skill folder (e.g. `../SKILL.md`
   from a `references/` subdirectory) are fine because the skill's own
   layout travels with it. See `tests/test_relative_paths.py`.

## Suffix families

| Suffix | Role | Example skills |
| --- | --- | --- |
| `-builder` | Builds or assembles a deliverable end to end | `html-game-parallel-builder` |
| `-docs` | Creates or refreshes documentation artifacts | `arch-docs`, `readme-docs`, `setup-install-usage-docs` |
| `-drafter` | Authors a first-pass artifact (plan, spec, blueprint) | `blueprint-plan-drafter` |
| `-engineer` | Implements or refactors code in a domain | `typescript-engineer`, `pyside6-engineer`, `ui-ux-engineer` |
| `-expert` | Designs and reviews work in a specialized field | `vision-expert`, `bptools-writer-expert`, `webwork-writer-expert` |
| `-fixer` | Trims and standardizes a single named artifact in place | `agents-md-fixer` |
| `-guide` | Reads or explains rules and reference material | `pdf-guide` |
| `-manager-to-X` / `-manager` | Coordinates plans, milestones, or delegated execution. Verb-first variants encode WHAT the manager does (`delegate-`, `draft-`, `review-`); only one skill may lead with a bare `manager-` token. | `delegate-manager-to-subagents` |
| `-reader` | Reads or summarizes content | `repo-rules-reader` |
| `-reviewer` | Reviews code or output for quality | `audit-code-reviewer` |
| `-starter` | Generates first-pass scaffolding | `unit-test-starter` |

Singleton suffix families are acceptable when the skill's role is clearly
distinct (e.g. `-builder`, `-fixer`, `-starter`). What matters is that the
first two tokens identify the skill, not that the suffix has multiple members.

## Reserved leading tokens (harness built-ins)

The tokens `init`, `review`, `simplify`, `loop`, `schedule`, `update-config`,
`keybindings-help`, `fewer-permission-prompts`, `claude-api`, and
`security-review` are reserved by the Claude Code harness. Do not use them
as the leading token of a vosslab skill. This list is advisory and should
be re-audited whenever the harness updates its built-in skill set.

## Plugin tokens to avoid

Loaded `superpowers:*` plugin skills (and similar marketplace plugins) carry
their own leading tokens. As of 2026-05-20 the loaded set includes:
`brainstorming`, `dispatching-parallel-agents`, `executing-plans`,
`finishing-a-development-branch`, `receiving-code-review`,
`requesting-code-review`, `subagent-driven-development`,
`systematic-debugging`, `test-driven-development`, `using-git-worktrees`,
`using-superpowers`, `verification-before-completion`, `writing-plans`,
`writing-skills`. Avoid leading tokens that share 3+ characters with any of
these (e.g. `execute-`, `executing-`, `subagent-`, `dispatching-`,
`writing-`).

## Enumerating loaded skills

Use `index_lib/list_loaded_skills.py` to inspect which skills are currently
visible and to check a candidate name for collisions.

```bash
source source_me.sh && python3 index_lib/list_loaded_skills.py
source source_me.sh && python3 index_lib/list_loaded_skills.py --collisions
source source_me.sh && python3 index_lib/list_loaded_skills.py --names-only
source source_me.sh && python3 index_lib/list_loaded_skills.py --check my-new-skill
```

The default output tabulates every loaded skill with a `Prefix collisions`
column listing other skills sharing 3+ leading characters. The `--collisions`
flag filters that output to only the colliding rows. The `--check` flag
exits non-zero when the supplied candidate name shares a leading
hyphen-token (5+ chars) with another skill or has a content collision.

## Audit table (post-2026-05-08 reset)

| Skill | Status | Previous name | Rationale |
| --- | --- | --- | --- |
| `active-learning-expert` | compliant | (new) | Active learning names the teaching specialty, `act` is a unique prefix, and `-expert` fits evidence-informed design and review. |
| `agents-md-fixer` | compliant | (new) | `-fixer` suffix family for in-place trim/standardize of a named artifact (`AGENTS.md`). |
| `arch-docs` | compliant | (unchanged) | Clean `-docs` suffix, unique leading token. |
| `audit-code-reviewer` | compliant | review-code-changes | First-2 "audit code" reads as the activity; user-confirmed acceptable. |
| `blueprint-plan-drafter` | accepted-rename | planning-manager / manager-make-new-plan | Verb-first; first-2 "blueprint plan" carries the artifact + domain; `manager-` lead retired. |
| `book-to-markdown` | accepted-rename | book-pdf-to-markdown | The broader name matches its PDF, EPUB, HTML, DOCX, ODT, Markdown, and text inputs. `boo` remains unique, verified with `index_lib/list_loaded_skills.py --check`. |
| `bptools-writer-expert` | accepted-rename | bptools-writer | Standardized suffix to `-expert`; `bpt` 3-char prefix unique; `writer` kept mid-name for discoverability. |
| `css-creative-expert` | compliant | (new) | Domain-noun-first CSS specialist; `css` is unique, `creative` identifies visual craft, and `-expert` matches design and review work. |
| `vision-expert` | accepted-rename | computer-vision-expert | Domain-noun-first; `vis` 3-char prefix unique; `-expert` suffix matches specialist role. |
| `delegate-manager-to-subagents` | accepted-rename | execution-manager / manager-driven-execution | Verb-first; first-2 "delegate manager"; "subagents" keyword in token 4 for searchability. |
| `make-goal` | compliant | `distill-plan-goal` | Verb-first; first-2 "make goal" names the artifact and action; `mak` 3-char prefix is unique. |
| `docset-updater` | compliant | docset-refresh | Agent-form suffix matches update-if-drifted behavior. |
| `gas-town-workflow` | borderline-no-change | (unchanged) | Repo-specific brand name; leading token unique. |
| `game-design-expert` | compliant | (new) | Domain-noun-first game-design specialist; `gam` is unique and `-expert` matches design and review work. |
| `geometry-expert` | compliant | (new) | Domain-noun-first; `geo` 3-char prefix unique; `-expert` suffix matches specialist role. |
| `glass-expert` | compliant | (new) | Domain-noun-first; `gla` 3-char prefix unique; `-expert` suffix matches specialist role. |
| `html-game-parallel-builder` | accepted-rename | web-game-parallel-builder | Drops `web-` collision with `webwork-`; `html` is short, evergreen. |
| `hic-human-interact-expert` | accepted-rename | human-interact-expert | User-selected `hic` prefix reserves the memorable `humanizer` name for prose editing. |
| `humanizer` | compliant | prose-humanizer | User-selected name for prose editing; `hum` is unique after renaming the interaction specialist. |
| `install-usage-docs` | accepted-rename | setup-install-usage-docs | Both `install` and `usage` collide with built-in CLI args; `setup-` lead token clears the collision while keeping `install`/`usage` mid-name for discoverability, with the `-docs` suffix. |
| `old-python-code-review` | deprecated | python-reviewer / python-code-review | `old-` prefix marks for occasional use. |
| `parallel-plan` | borderline-no-change | (unchanged) | Leading token distinct; in-flight nudge skill. |
| `pdf-guide` | compliant | pdf-skill | Drops redundant `-skill` token. |
| `podman-expert` | compliant | (new) | Domain-noun-first container specialist; `pod` is unique and `-expert` matches lifecycle design and review work. |
| `postgresql-expert` | compliant | (new) | Lowercase domain-noun-first specialist; `pos` is unique and the spelling matches the other 35 skill directories. |
| `pyside6-engineer` | compliant | (unchanged) | Framework token plus `-engineer` suffix. |
| `readme-docs` | compliant | readme-fix | Joins `-docs` family. |
| `repo-rules-reader` | compliant | read-repo-rules | `-reader` suffix; user-confirmed acceptable. |
| `rust-code-expert` | compliant | (new) | Domain-noun-first specialist; `rus` is unique and `code` keeps core Rust engineering distinct from WebAssembly delivery. |
| `typescript-engineer` | compliant | (unchanged) | Language token plus `-engineer` suffix. |
| `ui-ux-engineer` | compliant | (unchanged) | Domain token plus `-engineer` suffix. |
| `unit-test-starter` | compliant | (unchanged) | Unique leading token, `-starter` suffix. |
| `wasm-rust-expert` | compliant | (new) | WebAssembly domain first; `was` is unique and the Rust token makes the implementation toolchain searchable. |
| `webwork-writer-expert` | accepted-rename | webwork-writer | Standardized suffix to `-expert`; `web` 3-char prefix unique; `writer` kept mid-name for discoverability. |

This table records the audited naming decisions across compliant,
borderline-no-change, accepted-rename, and deprecated statuses. Use
`index_lib/list_loaded_skills.py --names-only` for the complete live skill set,
including skills added outside this audit table. Additional `old-*` skills
(`old-manager-review-existing-plan`,
`old-orchestrate-next-milestone`) were archived to
[docs/archive/skills/](archive/skills/) and are no longer indexed under
`skills/`; see [docs/archive/skills/README.md](archive/skills/README.md)
for retirement context.
