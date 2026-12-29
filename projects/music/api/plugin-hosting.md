# Liberu Music: Plugin Hosting and Isolation — API

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#plugin-hosting). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-plugin-hosting-api`. Depends on the [core contract](../core/plugin-hosting.md).

## Proposed contract scope

Expose authorized metadata, capability discovery and command/job status for plugin discovery, scanning, process isolation, state snapshots, compatibility and missing-plugin recovery. The first consumer journey is: scan an approved directory, load a plugin, save state and recover a crashed instance. Exact routes and payloads remain to be reviewed in OpenAPI before implementation.

Use workspace-scoped resource identifiers, explicit units, revision preconditions for edits, idempotency keys for retryable commands and paginated collections. Return validation, denied, not-found, revision-conflict, quota and unsupported-capability outcomes. Long processing returns a cancellable job reference with progress and a terminal result. Asset transfer uses short-lived scoped URLs, checksums and resumable upload contracts.

Project updates use ordered revision events with reconnect cursors; consumers resync after a sequence gap. Local transport/MIDI/sample scheduling stays on the engine clock. Remote transport requests require a separately authenticated, paired session with expiry and acknowledgment; network arrival is never a sample-accurate timestamp.

## Contract verification

Crash a scanner/worker and reopen a session with the plugin absent. Test revoked access, wrong workspace, stale revisions, duplicate requests and interrupted event streams. Revalidate this invariant in the authoritative owner: untrusted plugin scans never run in the main application process. Follow [API architecture](../../../architecture/API.md).

<!-- layer-implementation-plan:start -->
## Product API backend and feature-to-operation plan

This API contract is composed into [project-music-daw-laravel-api](https://github.com/liberusoftware/project-music-daw-laravel-api) (Laravel PHP), or served with /api/v1 parity by the compiled Go and Rust hosts ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [Laravel Go](../../../standards/LARAVEL-GO.md) · [Laravel Rust](../../../standards/LARAVEL-RUST.md)).

### Declared API capability scope

These labels are domain scope only. Define concrete operations, paths, DTO fields, permissions and concurrency behavior from observed source or a separately approved proposal.

- Plugin discovery
- Scanning
- Process isolation
- State snapshots
- Compatibility
- Missing-plugin recovery
<!-- layer-implementation-plan:end -->
