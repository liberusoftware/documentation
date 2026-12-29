# Liberu Music: Arrangement and Audio Editing — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#arrangement). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-arrangement`. See [domain specification](../features/arrangement.md).

## Public application boundary

Own timeline clips, fades, splits, slip edits, crossfades, markers, warp anchors and nondestructive pitch/time changes. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** Edits preserve source audio and explicitly distinguish musical time from sample time.

**Dependencies:** projects, media-library, tempo-groove. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Verify sample boundaries, crossfade continuity and undo/redo across tempo changes. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Timeline clips**
- **Fades**
- **Splits**
- **Slip edits**
- **Crossfades**
- **Markers**
- **Warp anchors**
- **Nondestructive pitch/time changes**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/arrangement.md) · [Filament 5](../filament/arrangement.md) · [Livewire 4](../livewire/arrangement.md) · [React + Inertia](../react/arrangement.md) · [Vue + Inertia](../vue/arrangement.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/arrangement.md) · [Next.js](../nextjs/arrangement.md) · [React Native](../react-native/arrangement.md) · [Flutter & Dart](../flutter/arrangement.md)
<!-- core-implementation-plan:end -->
