# Liberu Music: Arrangement and Audio Editing — API

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#arrangement). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-arrangement-api`. Depends on the [core contract](../core/arrangement.md).

## Proposed contract scope

Expose authorized metadata, capability discovery and command/job status for timeline clips, fades, splits, slip edits, crossfades, markers, warp anchors and nondestructive pitch/time changes. The first consumer journey is: arrange clips, trim and crossfade, stretch to tempo and undo the edit group. Exact routes and payloads remain to be reviewed in OpenAPI before implementation.

Use workspace-scoped resource identifiers, explicit units, revision preconditions for edits, idempotency keys for retryable commands and paginated collections. Return validation, denied, not-found, revision-conflict, quota and unsupported-capability outcomes. Long processing returns a cancellable job reference with progress and a terminal result. Asset transfer uses short-lived scoped URLs, checksums and resumable upload contracts.

Project updates use ordered revision events with reconnect cursors; consumers resync after a sequence gap. Local transport/MIDI/sample scheduling stays on the engine clock. Remote transport requests require a separately authenticated, paired session with expiry and acknowledgment; network arrival is never a sample-accurate timestamp.

## Contract verification

Verify sample boundaries, crossfade continuity and undo/redo across tempo changes. Test revoked access, wrong workspace, stale revisions, duplicate requests and interrupted event streams. Revalidate this invariant in the authoritative owner: edits preserve source audio and explicitly distinguish musical time from sample time. Follow [API architecture](../../../architecture/API.md).

<!-- layer-implementation-plan:start -->
## Product API backend and feature-to-operation plan

This API contract is composed into [project-music-daw-laravel-api](https://github.com/liberusoftware/project-music-daw-laravel-api) (Laravel PHP), or served with /api/v1 parity by the compiled Go and Rust hosts ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [Laravel Go](../../../standards/LARAVEL-GO.md) · [Laravel Rust](../../../standards/LARAVEL-RUST.md)).

### Declared API capability scope

These labels are domain scope only. Define concrete operations, paths, DTO fields, permissions and concurrency behavior from observed source or a separately approved proposal.

- Timeline clips
- Fades
- Splits
- Slip edits
- Crossfades
- Markers
- Warp anchors
- Nondestructive pitch/time changes
<!-- layer-implementation-plan:end -->
