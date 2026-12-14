# Usage

Use this repository to maintain canonical `SKILL.md` sources, authored Claude-compatible agent
instructions, searchable indexes, and local installations.

## Quick start

Run the guided installer from the repository root:

```bash
./install_skills.py
```

The installer uses the current operating-system home automatically. The interview defaults to
platforms with existing skill directories, or to Claude and Codex when it finds none. You can
enter any supported platform names. The installer shows each destination and writes only after
final approval. Skill sources and authored Claude agents are linked. Re-run the interview after
changing target declarations, authored agents, or `agents/CATALOG.yaml`. Link targets also remove
stale symlinks that point into this clone and no longer match an installed skill or agent.

Codex and Hermes link repository categories at `~/.codex/skills/<category>` and
`~/.hermes/skills/<category>`. Claude keeps individual skill links flat at
`~/.claude/skills/<skill>`, as do Cursor (`~/.cursor/skills`), OpenCode
(`~/.config/opencode/skills`), and Grok (`~/.grok/skills`); `.agents/skills` remains an unused
shared compatibility location. Hermes installs skills only; it has no agent files.

Select `openwebui` to package the published skills for Open WebUI's own skill picker. See
[INSTALL.md](INSTALL.md#open-webui-skills) for browser import and direct API import.

## Invoke a skill

| Interface | Example |
| --- | --- |
| Codex with the Vosslab plugin | Select `$vosslab-skills:repo-rules-reader`. |
| Hermes chat CLI or TUI | Start in the repository and type `/repo-ru` to see `/repo-rules-reader` in autocomplete. Send `/repo-rules-reader` without quotes. |
| Open WebUI workspace | Type `$repo-rules-reader` and select the imported skill. |
| Open WebUI connected to Hermes | In a Hermes-backed chat, send `Use your installed repo-rules-reader skill. Call skill_view and apply it to this repository.` Include the repository path when the chat starts outside it. |

In Hermes, use `/help repo-rules-reader` to check command availability and `/reload skills` to
refresh the catalog. In the Open WebUI gateway setup, the browser picker uses Open WebUI
workspace imports, while a plain-language request can load the copy installed for the Hermes
profile. [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills),
[Open WebUI skills](https://docs.openwebui.com/features/skills/),
[Open WebUI Hermes gateway](https://docs.openwebui.com/getting-started/quick-start/connect-an-agent/hermes-agent/#connect-the-hermes-gateway)

## Platform outputs

| Source | Generated projection | Installation adapters |
| --- | --- | --- |
| `skills/<category>/<name>/SKILL.md` | `docs/SKILLS_INDEX.md`, platform manifests, and the Open WebUI archive | `claude_markdown`, `codex_toml`, `cursor_markdown`, `opencode_markdown`, `skills_only`, `openwebui_import` |
| `agents/<name>.md` | Target-specific agent file at install time | Claude Markdown (also Grok), Codex TOML, Cursor Markdown, OpenCode Markdown |
| `agents/CATALOG.yaml` | `docs/AGENTS_INDEX.md` | Catalog identity, role, and access data |

Claude and Codex are primary outputs. Cursor, OpenCode, Grok, and Hermes are compatibility outputs
with linked skills, linked or generated agent files where the platform has them, and focused
adapter checks. Open WebUI receives a skill import archive and can import it into an account.
This compatibility tier supplies
structural evidence while the primary tier supplies the release-gated integration evidence.

## Regenerate outputs

Edit canonical skill, category, sidecar, catalog, or authored agent source data, then run the
merged indexing command. Its check form reports sidecar or generated-output drift without writing.

```bash
source source_me.sh && python3 index_lib/build_all.py
source source_me.sh && python3 index_lib/build_all.py --check
```

The merged launcher validates OpenAI sidecars, produces Claude, Codex, Cursor, and OpenCode
manifest artifacts, writes [SKILLS_INDEX.md](SKILLS_INDEX.md), and builds
[AGENTS_INDEX.md](AGENTS_INDEX.md) from
[agents/CATALOG.yaml](../agents/CATALOG.yaml) and authored Markdown. The installer renders each
target-specific agent file directly from those canonical sources.
The focused commands under [index_lib/](../index_lib/) remain available when maintaining one
projection. `index_lib/openai_sidecars.py --check` validates every tracked skill's
`agents/openai.yaml`: a non-empty display name, a 25-64 character short description, a default
prompt containing the skill's `$name`, and category-specific required paths from `CATEGORY.md`.

## Installer lifecycle

[install_skills.py](../install_skills.py) is the human-facing entry point.
[install_lib/interview.py](../install_lib/interview.py) owns questions and confirmations, while
[install_lib/installer.py](../install_lib/installer.py) owns side-effect-free planning, links, and
generated native agent files.

The installer writes the selected platforms' skills, agents, or import archive at their declared
destinations. Matching local entries are left alone and mismatches are replaced after final
confirmation. Open WebUI API imports skip existing IDs and names. The interview uses the operating
system home as its installation root.

## Verification

Run the fast metadata, projection, installer, and Markdown-link checks:

```bash
source source_me.sh && python3 -m pytest \
  tests/test_skills_index_in_sync.py \
  tests/test_agent_adapters.py \
  tests/test_skill_installer.py \
  tests/test_install_target_data.py \
  tests/test_openai_sidecars.py \
  tests/test_markdown_links.py
source source_me.sh && python3 tests/e2e/e2e_primary_adapter_contract.py
```

## Known gaps

- [ ] Record optional live-client smoke observations with the relevant platform release.
