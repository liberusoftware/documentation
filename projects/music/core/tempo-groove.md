# Liberu Music: Tempo, Meter and Groove — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#tempo-groove). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-tempo-groove`. See [domain specification](../features/tempo-groove.md).

## Public application boundary

Own tempo maps, meter changes, groove templates, swing, metronome and musical/sample-time conversion. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** Time conversion is deterministic at tempo and meter boundaries.

**Dependencies:** projects. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Check conversion round trips, ramp integration and metronome alignment. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Tempo maps**
- **Meter changes**
- **Groove templates**
- **Swing**
- **Metronome**
- **Musical/sample-time conversion**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/tempo-groove.md) · [Filament 5](../filament/tempo-groove.md) · [Livewire 4](../livewire/tempo-groove.md) · [React + Inertia](../react/tempo-groove.md) · [Vue + Inertia](../vue/tempo-groove.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/tempo-groove.md) · [Next.js](../nextjs/tempo-groove.md) · [React Native](../react-native/tempo-groove.md) · [Flutter & Dart](../flutter/tempo-groove.md)
<!-- core-implementation-plan:end -->
