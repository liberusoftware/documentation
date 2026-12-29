# Liberu Music: Audio Engine and Transport — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#audio-engine). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-audio-engine`. See [domain specification](../features/audio-engine.md).

## Public application boundary

Own native audio graph, sample clock, play/stop/seek, buffers, latency compensation and offline graph rendering. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** Audio callbacks never wait for network, database, allocation or UI locks.

**Dependencies:** projects. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Measure callback deadlines, underruns, seek accuracy and latency compensation on reference hardware. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Native audio graph**
- **Sample clock**
- **Play/stop/seek**
- **Buffers**
- **Latency compensation**
- **Offline graph rendering**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/audio-engine.md) · [Filament 5](../filament/audio-engine.md) · [Livewire 4](../livewire/audio-engine.md) · [React + Inertia](../react/audio-engine.md) · [Vue + Inertia](../vue/audio-engine.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/audio-engine.md) · [Next.js](../nextjs/audio-engine.md) · [React Native](../react-native/audio-engine.md) · [Flutter & Dart](../flutter/audio-engine.md)
<!-- core-implementation-plan:end -->
