# Liberu Music: Clip Launcher and Scenes — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#clip-launcher). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-clip-launcher`. See [domain specification](../features/clip-launcher.md).

## Public application boundary

Own quantized clip launch, scenes, follow actions and recording performances into the arrangement. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** Launch decisions execute on the engine clock at the chosen musical boundary.

**Dependencies:** audio-engine, arrangement, tempo-groove. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Verify quantized launches during tempo changes and reject invalid follow-action cycles. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Quantized clip launch**
- **Scenes**
- **Follow actions**
- **Recording performances into the arrangement**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/clip-launcher.md) · [Filament 5](../filament/clip-launcher.md) · [Livewire 4](../livewire/clip-launcher.md) · [React + Inertia](../react/clip-launcher.md) · [Vue + Inertia](../vue/clip-launcher.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/clip-launcher.md) · [Next.js](../nextjs/clip-launcher.md) · [React Native](../react-native/clip-launcher.md) · [Flutter & Dart](../flutter/clip-launcher.md)
<!-- core-implementation-plan:end -->
