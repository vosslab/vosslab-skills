# Updating existing container services

## Establish the contract

1. Inspect the owning systemd unit or Quadlet source, container image reference,
   persistent mounts, secret references, health URL, and application version URL.
   Modify the authoritative source rather than replacing an established deployment
   with a newly invented `podman run` command.
2. Read the requested image policy before choosing the update mechanism. For
   this user's Open WebUI updater, pull the unit's existing
   `ghcr.io/open-webui/open-webui:latest` directly. Do not resolve a GitHub release,
   pin a version/digest, or retag a release locally. A floating tag is not proof
   of stable-release semantics; describe that distinction accurately while
   preserving the explicit choice. Record the pulled image ID only to verify
   that the restarted container actually uses it.
3. Separate permission to write the script from permission to execute its
   stop/update/start transaction. Preserve an explicit stopped state until startup
   is authorized. Honor the requested lifecycle ordering; do not silently move
   image updates ahead of the stop step merely to minimize downtime.

## Implement the transaction

1. Validate prerequisites and capture prior service state. Keep one fixed path
   through the transaction, reusing the established service configuration. Add a
   lock when concurrent invocations could overwrite the same backup or deployment;
   do not build a general updater framework, option matrix, or separate state
   machinery without a demonstrated need.
2. Stop the owning service and verify the container/listener are down before
   copying mutable application data; a live filesystem copy of SQLite data is
   not a consistent backup strategy.
3. Follow the agreed backup policy rather than adding retention implicitly.
   When rollback is required, create a private recovery directory beneath the
   retained recovery root and copy the stopped unit and full application data,
   including SQLite sidecars. Mark backup readiness only after completion. When
   the operator rejects rollback copies, omit them and state that migrations
   cannot be undone automatically; do not label a restart as data rollback.
4. Pull and inspect the intended image. Change only the exact image token in the
   deployment source, asserting the expected replacement count; retain secret
   references, mount options, ports, and other existing settings. Validate the
   resulting unit with `systemd-analyze --user verify <unit-path>` where applicable.
5. Run offline checks, reload systemd, then start the service. Use bounded health
   polling with an individual request timeout; suppress expected connection-refused
   noise during startup, but retain logs for terminal failure diagnosis.
6. Check the running image identity, application version, service state, database
   integrity, and required application configuration. Compare persistent features
   to a pre-update baseline rather than merely checking they are nonempty. Counts
   establish count preservation only; compare stable IDs/content when claiming an
   unchanged skill or configuration set. Preserve intentionally disabled features;
   do not require every skill to be active unless the user requested that policy.
   Check configured model discovery for a usable response rather than hard-coding
   today's model IDs into a perpetual updater; catalogs legitimately change.

## Failure handling

- Use an EXIT trap that captures `$?` immediately and performs recovery only for
  nonzero status; explicit `exit 1` validations need coverage as well as command
  errors. Map INT/TERM to nonzero exits and disable traps inside recovery to avoid
  recursion.
- Track transaction phases explicitly. Restore data only after a complete backup,
  stop the new process before restoration, and restore the previous unit before
  daemon reload. Attempt restoration of prior running/stopped state and report
  recovery failures separately from the original update error.
- Perform explicitly requested cleanup only after successful live checks. For
  untagged Open WebUI cleanup, scope `podman image prune --force` with both
  `--filter dangling=true` and
  `--filter label=org.opencontainers.image.source=https://github.com/open-webui/open-webui`.
  Confirm image labels before relying on the filter. Preserve tagged and in-use
  images and unrelated applications; never replace this with global system prune.

## Verify and report at the right boundary

- For Bash, run `bash -n <script>`; for Python, compile with the pycache prefix
  directed to scratch. Exercise stop → pull → offline checks → start → health →
  final checks → cleanup using isolated subprocess and HTTP doubles, covering
  pull/start/health failures as well as success. Syntax and helper-only checks
  do not validate this lifecycle. Rehearse any image-token substitution without
  writing the live unit and preserve actual secret/mount references.
- For Python conversions, use `sqlite3`, `urllib.request`, `json`, and
  `subprocess.run([...], check=True)` instead of shell pipelines. Use explicit
  exceptions for operational validation: `assert` disappears under `python -O`.
  Catch expected HTTP/transport exceptions during bounded health polling, not
  every programming error. Keep pull progress visible and report subprocess
  diagnostics without disclosing credentials.
- Print the final model allowlist from Open WebUI's persisted connection config
  and validate it against the authenticated upstream catalog. Do not substitute
  a hard-coded catalog or describe this as frontend chat verification. Keep
  connector keys out of output.
- When execution is authorized, exercise the real transaction and read back the
  live service. Without execution, report syntax/rehearsal validation only, not a
  working or rollback-tested update.
- A direct authenticated upstream `/models` request proves upstream catalog
  reachability, not that a frontend cache was refreshed or chat works. Name that
  boundary accurately; use a real frontend chat request to verify the reported
  chat failure separately.
- Diagnose payload-validation errors at the frontend-to-backend request boundary
  before recommending a container rebuild or blaming model selection. Healthy
  HTTP/version checks do not prove a valid chat payload.
- Keep the handoff short: absolute script path, exact invocation, what was
  actually tested, whether it ran, current service state, and any unverified
  user-visible behavior. Never imply a chat regression is fixed solely because
  container, database, and catalog checks passed.
