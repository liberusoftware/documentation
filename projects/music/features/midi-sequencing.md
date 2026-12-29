# Liberu Music: MIDI and Expressive Editing — Domain specifications

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#midi-sequencing). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Domain module:** `module-music-midi-sequencing`

## 1. Purpose

The MIDI and Expressive Editing module owns Piano roll, drum editor, step entry, controller lanes, note expression, MPE and MIDI import/export. It is the authoritative domain boundary for this capability across web, mobile, and desktop DAW surfaces.

## 2. Full feature scope

- **Piano roll:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for piano roll.
- **Drum editor:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for drum editor.
- **Step entry:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for step entry.
- **Controller lanes:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for controller lanes.
- **Note expression:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for note expression.
- **MPE:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for mpe.
- **MIDI import/export:** implement the complete domain rules, sample/musical-time invariants, authorization, revision state, and user/operator feedback required for midi import/export.

## Ownership and workflow

Piano roll, drum editor, step entry, controller lanes, note expression, MPE and MIDI import/export.

**Required journey:** Record a MIDI phrase, quantize selected notes and edit per-note expression.

**Invariant:** Notes and expression retain stable identifiers and explicit time units.

**Dependencies:** projects, audio-engine, tempo-groove. Dependencies use public contracts rather than private tables or models.

## Acceptance

Round-trip supported MIDI events and test note-off cleanup after stop or device loss. Include denied access, missing dependencies and recovery after interruption. Store musical positions, sample positions and frame positions with explicit units wherever used.

See the [core plan](../core/midi-sequencing.md), [API plan](../api/midi-sequencing.md) and [surface support](../PRESENTATION.md).

<!-- feature-technology-matrix:start -->
## Cross-technology implementation plan and feature matrix

The feature names below define product scope only. They are not evidence of implemented tables, commands, endpoints, UI components or state machines.

### Declared feature scope

- **Piano roll**
- **Drum editor**
- **Step entry**
- **Controller lanes**
- **Note expression**
- **MPE**
- **MIDI import/export**

### Technology delivery matrix

| Technology layer | Specification | Host & skeleton repositories | Delivery boundary |
| --- | --- | --- | --- |
| Core domain (`PHP 8.5 / Laravel 13`) | [Core plan](../core/midi-sequencing.md) | [Source map](../SOURCE-MAPPING.md#midi-sequencing) | Authoritative domain model, actions, queries, policies, migrations, and events |
| HTTP API (`OpenAPI 3.1 / Sanctum`) | [API plan](../api/midi-sequencing.md) | [`project-music-daw-laravel-api`](https://github.com/liberusoftware/project-music-daw-laravel-api) | Versioned `/api/v1` REST/OpenAPI contract for independent web, mobile, and desktop clients |
| Filament 5 (`Laravel Admin`) | [Filament plan](../filament/midi-sequencing.md) | [`project-music-daw-laravel-filament`](https://github.com/liberusoftware/project-music-daw-laravel-filament) · [`module-music-midi-sequencing-filament`](https://github.com/liberusoftware/module-music-midi-sequencing-filament) (`liberusoftware/music-midi-sequencing-filament`) | Resources, schemas, tables, infolists, widgets, and panel actions |
| Livewire 4 (`Server UI`) | [Livewire plan](../livewire/midi-sequencing.md) | [`project-music-daw-laravel-filament`](https://github.com/liberusoftware/project-music-daw-laravel-filament) | Server-driven reactive components and namespaced default Blade views |
| React 19.2 + Inertia 3 | [React Inertia plan](../react/midi-sequencing.md) | [`project-music-daw-laravel-inertia-react`](https://github.com/liberusoftware/project-music-daw-laravel-inertia-react) · [`module-music-midi-sequencing-react-inertia`](https://github.com/liberusoftware/module-music-midi-sequencing-react-inertia) (`@liberusoftware/module-music-midi-sequencing-react-inertia`) | Laravel session/CSRF routes with typed Inertia page props and shared React primitives |
| Vue 3 + Inertia 3 | [Vue Inertia plan](../vue/midi-sequencing.md) | [`project-music-daw-laravel-inertia-vue`](https://github.com/liberusoftware/project-music-daw-laravel-inertia-vue) · [`module-music-midi-sequencing-vue-inertia`](https://github.com/liberusoftware/module-music-midi-sequencing-vue-inertia) (`@liberusoftware/module-music-midi-sequencing-vue-inertia`) | Laravel session/CSRF routes with Vue SFC pages and shared composables |
| Laravel Rust (`Full-Stack + Inertia`) | [Laravel Rust wayfinder](../../wayfinders/laravel-rust.md) · [Core](../core/midi-sequencing.md) · [React](../react/midi-sequencing.md) / [Vue](../vue/midi-sequencing.md) | `project-music-daw-laravel-rust` · `module-music-midi-sequencing-laravel-rust` (`liberu-music-midi-sequencing`) | Full-stack Rust (Axum/Tokio/SQLx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Laravel Go (`Full-Stack + Inertia`) | [Laravel Go wayfinder](../../wayfinders/laravel-go.md) · [Core](../core/midi-sequencing.md) · [React](../react/midi-sequencing.md) / [Vue](../vue/midi-sequencing.md) | `project-music-daw-laravel-go` · `module-music-midi-sequencing-laravel-go` (`github.com/liberusoftware/module-music-midi-sequencing-laravel-go`) | Full-stack Go (`net/http`/Chi/pgx) backend + optional `/api/v1` parity reusing Inertia 3 React/Vue UI |
| Nuxt 4 + Vue 3 | [Nuxt plan](../nuxt/midi-sequencing.md) | [`project-music-daw-nuxt-vue`](https://github.com/liberusoftware/project-music-daw-nuxt-vue) · [`module-music-midi-sequencing-nuxt`](https://github.com/liberusoftware/module-music-midi-sequencing-nuxt) (`@liberusoftware/module-music-midi-sequencing-nuxt`) | Standalone Vue SSR client consuming `project-music-daw-laravel-api` with isolated caches |
| Next.js + React 19.2 | [Next.js plan](../nextjs/midi-sequencing.md) | [`project-music-daw-next-react`](https://github.com/liberusoftware/project-music-daw-next-react) · [`module-music-midi-sequencing-nextjs`](https://github.com/liberusoftware/module-music-midi-sequencing-nextjs) (`@liberusoftware/module-music-midi-sequencing-nextjs`) | App Router Server/Client components consuming `project-music-daw-laravel-api` |
| React Native + Expo | [React Native plan](../react-native/midi-sequencing.md) | [`project-music-daw-mobile-react`](https://github.com/liberusoftware/project-music-daw-mobile-react) · [`module-music-midi-sequencing-react-native`](https://github.com/liberusoftware/module-music-midi-sequencing-react-native) (`@liberusoftware/module-music-midi-sequencing-react-native`) | Native iOS/Android mobile screens with SecureStore credentials and offline recovery |
| Flutter mobile | [Flutter plan](../flutter/midi-sequencing.md) | [`project-music-daw-mobile-flutter`](https://github.com/liberusoftware/project-music-daw-mobile-flutter) · [`module-music-midi-sequencing-flutter`](https://github.com/liberusoftware/module-music-midi-sequencing-flutter) (`module_music_midi_sequencing_flutter`) | Native iOS/Android Dart/Flutter widgets and typed repository client |
| Dart mobile & desktop | [Flutter & Dart plan](../flutter/midi-sequencing.md) | [`project-music-daw-dart-mobile`](https://github.com/liberusoftware/project-music-daw-dart-mobile) · [`module-music-midi-sequencing-dart-mobile`](https://github.com/liberusoftware/module-music-midi-sequencing-dart-mobile) (`module_music_midi_sequencing_dart_mobile`)<br>[`project-music-daw-dart-desktop`](https://github.com/liberusoftware/project-music-daw-dart-desktop) · [`module-music-midi-sequencing-dart-desktop`](https://github.com/liberusoftware/module-music-midi-sequencing-dart-desktop) (`module_music_midi_sequencing_dart_desktop`) | Dedicated mobile (`iOS`/`Android`) and desktop (`Linux`/`macOS`/`Windows`) Flutter hosts |
<!-- feature-technology-matrix:end -->
