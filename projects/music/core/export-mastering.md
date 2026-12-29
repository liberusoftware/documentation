# Liberu Music: Export, Mastering and Delivery — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#export-mastering). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-export-mastering`. See [domain specification](../features/export-mastering.md).

## Public application boundary

Own offline bounce, stems, freeze/flatten, dithering, loudness/true-peak analysis and delivery manifests. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** A render records source revision, graph/plugin versions, format and processing settings.

**Dependencies:** audio-engine, mixer-routing, media-library. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Compare realtime/offline output within declared tolerances and test clipping, tails and cancellation. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Offline bounce**
- **Stems**
- **Freeze/flatten**
- **Dithering**
- **Loudness/true-peak analysis**
- **Delivery manifests**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/export-mastering.md) · [Filament 5](../filament/export-mastering.md) · [Livewire 4](../livewire/export-mastering.md) · [React + Inertia](../react/export-mastering.md) · [Vue + Inertia](../vue/export-mastering.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/export-mastering.md) · [Next.js](../nextjs/export-mastering.md) · [React Native](../react-native/export-mastering.md) · [Flutter & Dart](../flutter/export-mastering.md)
<!-- core-implementation-plan:end -->
