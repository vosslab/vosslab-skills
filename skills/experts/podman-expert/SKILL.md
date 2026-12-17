---
name: podman-expert
description: Use when designing or diagnosing a Podman runtime, build, networking, storage, pod, Quadlet, registry, or macOS machine workflow.
---

# Podman expert

## Overview

Build repeatable, rootless-first container workflows with an explicit runtime,
storage, networking, and operator contract. Own Podman, Buildah, Skopeo,
Containerfiles, compose, pods, Quadlet, and `podman machine` work. Start with
[references/task_selection.md](references/task_selection.md), then use
[references/topic_index.md](references/topic_index.md) to route the symptom.

## Workflow

1. Classify the project shape and state the container contract.
- Inspect the repository for a Containerfile, compose file, Quadlet units,
  systemd integration, image references, ports, health checks, and CI commands.
- Name the service, build context, base image, runtime user, ports, persistent
  paths, secrets source, registry, platform, and the required success signal.
- Follow the existing-project or greenfield branch in
  [references/project_workflow.md](references/project_workflow.md).
2. Select the lifecycle route before changing files.
- Route build, run, compose, service, pod, registry, troubleshooting, or macOS
  machine work through [references/task_selection.md](references/task_selection.md).
- Confirm current CLI flags, Quadlet syntax, and platform behavior in the
  official Podman documentation when versions matter.
3. Build the smallest rootless, reproducible image.
- Use a Containerfile or Buildah recipe with a minimal build context and a
  current base image; record its resolved digest and refresh it with dependency updates.
- Prefer a non-root runtime user and read-only filesystem. Mount only named,
  explicit writable volumes or bind mounts with documented ownership and labels.
- Read [references/topic_index.md](references/topic_index.md) for focused
  commands and [references/local_books.md](references/local_books.md) when the
  local corpus is available.
4. Run and observe one bounded service path.
- Start with explicit ports, environment sources, network, and volume mounts;
  use `podman inspect` and `podman logs` to verify the actual configuration.
- When asked to stop all jobs for one containerized application, stop its owning
  systemd unit first (`systemctl --user stop <unit>` for a user service), rather
  than using a broad process-name kill; a restart policy can otherwise recreate
  the container, and unrelated workloads must remain untouched.
- Verify shutdown at all three boundaries: `systemctl --user is-active <unit>`,
  `podman ps --filter name=<container> --format '{{.Names}} {{.Status}}'`, and
  `ss -ltnp` for the application's known listener. Report only that verified
  scope: stopping the frontend does not prove upstream inference jobs stopped.
- Honor an intervening stop request before continuing update or repair work;
  leave the application down unless restart is explicitly authorized, and do not
  imply an updater was created or an update ran when only shutdown was verified.
- For macOS, establish the `podman machine` state and host-to-VM mount or port
  boundary before diagnosing the container.
- Use [references/testing_and_oracles.md](references/testing_and_oracles.md)
  for the build-then-run oracle and reproducibility evidence.
5. Choose the durable deployment boundary.
- For an existing service updater, preserve the owning unit, secrets, and data
  mounts; implement the requested stop → update → offline checks → start → live
  checks sequence. Distinguish creating the updater from authorization to run it,
  especially when the user has explicitly left the application stopped.
- Follow [references/service_updates.md](references/service_updates.md) for
  transactional backups, failure recovery, and staged verification.
- Keep one-process services simple; use compose for an explicitly coordinated
  local stack, pods for Podman-managed co-location, and Quadlet/systemd for a
  host-managed service lifecycle.
- Pair generated Kubernetes YAML with application and target-cluster validation.
6. Hand off destructive operations explicitly.
- Inspect, build, run, and use ordinary stop operations within the resolved
  service boundary.
- For `podman rm -f`, `podman rmi -f`, `podman kill`, `podman stop -t 0`,
  `podman system prune`, or any volume, network, or image removal or prune,
  give the user the exact resolved command, target, and data-loss effect.
- Resume after the user confirms the resulting state.

## Implementation defaults

- Default to rootless Podman; document every justified rootful exception.
- Default to a read-only root filesystem plus explicit named volumes or bind
  mounts for each writable path; declare every persistence boundary explicitly.
- Honor the operator's explicit image policy rather than substituting a release
  discovery mechanism. For this user's Open WebUI updater, pull the existing
  `ghcr.io/open-webui/open-webui:latest` reference directly; do not add GitHub
  release lookup, hard-coded versions, digest pinning, or local retagging. Explain
  a documented floating-tag/stable distinction when relevant without silently
  overriding the chosen tag. Image-ID comparison verifies deployment; it is not
  version pinning.
- Apply KISS aggressively to maintenance scripts: preserve the existing service
  configuration and use one fixed update path. Add options, modes, state flags,
  logs, or validation gates only for a concrete requirement or meaningful failure
  risk. Backups protect migration data; unrelated configuration policies do not
  belong in an updater.
- Prefer a standard-library Python updater when Bash mostly embeds Python for
  SQLite, JSON, and HTTP. Preserve the exact requested filename and existing
  behavior during conversion; keep subprocess calls as argument lists and show
  long-running pull progress. Verify the full command flow with isolated doubles
  before removing the old entry point; writing an updater does not authorize a
  live maintenance run.
- Scope requested image cleanup to untagged images of the named application
  after successful verification. Preserve tagged images, the deployed image,
  and unrelated workloads; do not add accumulating rollback copies when the
  operator has explicitly rejected them for disk usage.
- Use registry credentials through the target environment's secret mechanism;
  keep Containerfiles, compose files, images, and command history credential-free.
- Treat Linux SELinux labels, UID mappings, and macOS VM mounts as different
  boundaries, each with its own observable check.
- Consult [references/reference_survey.md](references/reference_survey.md) for
  passage-verified local coverage; use current official documentation when the
  corpus is absent or the topic is thin.

## Quality bar

- Rebuild from a clean context, run the intended entry point, and verify a
  health or functional command through the published port or service boundary.
- Inspect image identity, effective mounts, ports, user, environment sources,
  and logs; report the configuration that actually took effect.
- Keep persistent data and secret handling explicit and recoverable.
- Provide a precise operator handoff for each destructive cleanup request,
  including every resolved `podman rm -f`, `podman rmi -f`, `podman kill`,
  `podman stop -t 0`, system prune, volume prune or removal, network prune or
  removal, and image prune or removal command.

## Output expectations

When using this skill, produce:

- The project shape, selected lifecycle route, rootless or rootful decision,
  image identity, runtime user, writable paths, ports, network, and platform.
- File- and service-specific changes with an explanation of volumes, UID or
  SELinux labeling, and macOS machine boundaries where applicable.
- Executed build, run, inspection, log, health, and clean-rebuild evidence.
- The exact user-run command and consequence when deletion, kill, or prune is
  required, plus a clear next step after the user completes it.
