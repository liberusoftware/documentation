# Liberu Music: Video and Timecode — Core

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#video-timecode). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-video-timecode`. See [domain specification](../features/video-timecode.md).

## Public application boundary

Own reference video, frame-rate-aware timeline display, timecode offsets and audio-to-picture synchronization. Provide typed commands, immutable query DTOs, versioned serialized state and after-commit events for saved changes.

**Invariant:** Frame rate, drop-frame mode and project offset are explicit metadata.

**Dependencies:** projects, audio-engine, tempo-groove. Resolve foundation services through their canonical contracts. Authorize actor, workspace and referenced assets for all server actions; local audio execution consumes an already validated snapshot.

## Persistence and runtime

Laravel persists metadata and coordinates jobs. Audio device, DSP and sample scheduling behavior belongs in the separately versioned native runtime described in [architecture](../ARCHITECTURE.md). Never run a PHP action in the audio callback. Record schema version, revision and asset references; support migration preview, backups and safe disablement without deleting recordings.

## Verification

Verify supported frame-rate conversions, long-session drift and missing video recovery. Verify policy, revision conflict, idempotent command replay and cross-module contract compatibility. See [core architecture](../../../architecture/MODULES.md).

<!-- core-implementation-plan:start -->
## Module-specific implementation evidence

This section records observed source evidence. Proposed behavior must be explicitly marked as proposed; do not infer schemas, actions, queries, events or transitions from a feature label.

Shared DDD, Laravel, security, tenancy, testing and release requirements live in [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md); this file records only capability-specific evidence.

### Declared capability scope

- **Reference video**
- **Frame-rate-aware timeline display**
- **Timecode offsets**
- **Audio-to-picture synchronization**
### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.

### Consuming adapter specifications

- [HTTP API contract](../api/video-timecode.md) · [Filament 5](../filament/video-timecode.md) · [Livewire 4](../livewire/video-timecode.md) · [React + Inertia](../react/video-timecode.md) · [Vue + Inertia](../vue/video-timecode.md) · [Laravel Rust](../../wayfinders/laravel-rust.md) · [Laravel Go](../../wayfinders/laravel-go.md) · [Nuxt 4](../nuxt/video-timecode.md) · [Next.js](../nextjs/video-timecode.md) · [React Native](../react-native/video-timecode.md) · [Flutter & Dart](../flutter/video-timecode.md)
<!-- core-implementation-plan:end -->
