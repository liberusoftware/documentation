# Liberu Music: Recording and Take Comping — Nuxt

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#recording). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

**Status: proposed design.** These are requirements and design identifiers, not verified source packages, published artifacts or implemented features.

**Design identifier:** `module-music-recording-nuxt`. Uses [core](../core/recording.md) and, for remote access, [API](../api/recording.md).

## Surface workflow

Present: arm tracks, capture multiple takes, select comp ranges and recover a partial capture. Domain scope: track arming, count-in, punch and loop recording, take lanes, comp segments and recoverable disk writes.

Use API-backed composables with workspace-scoped cache keys. Initialize AudioWorklet/device access only on the client after a user gesture; clear private cached data at logout.

Apply the [surface support matrix](../PRESENTATION.md) before enabling editing, capture or DSP. For unsupported local capabilities, provide metadata/review and an explicit handoff to a capable host; never imply that a remote server is monitoring live audio.

Show loading, empty, denied, missing-device/plugin/media, pending-sync, conflict and failed-job states as applicable. Preserve drafts and expose retry/cancel with authoritative results. Use keyboard and screen-reader alternatives for visual controls, scalable text, reduced motion and labeled meters.

## Verification

Capture sustained multitrack audio and recover complete blocks after a forced process exit. Verify the supported subset on the actual target runtime, navigation cleanup, permission denial and offline recovery. Mobile acceptance requires physical iOS/Android devices and release builds. Honor the invariant through the owning contract: original takes remain immutable; a comp stores references rather than overwriting recordings.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Nuxt 4 host skeleton | [`project-music-daw-nuxt-vue`](https://github.com/liberusoftware/project-music-daw-nuxt-vue) | Standalone Nuxt 4 + Vue 3 application shell, Nitro server handlers, and SSR runtime config ([template](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) · [wayfinder](../../wayfinders/nuxt-vue.md) · [runbook](../../../guides/presentation/NUXT.md)) |
| Shared product API backend | [`project-music-daw-laravel-api`](https://github.com/liberusoftware/project-music-daw-laravel-api) (or `/api/v1` parity on `project-music-daw-laravel-go` / `project-music-daw-laravel-rust`) | Authoritative HTTP composition root (Laravel PHP, Go, or Rust) publishing versioned `/api/v1` endpoints ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [API plan](../api/recording.md)) |
| Capability Nuxt module skeleton | [`module-music-recording-nuxt`](https://github.com/liberusoftware/module-music-recording-nuxt) (`@liberusoftware/module-music-recording-nuxt`) | Reusable Nuxt 4 components, composables, and typed DTO parsers ([foundation](https://github.com/liberusoftware/module-boilerplate-nuxt) · [catalog](../../../modules/skeletons/nuxt-vue.md)) |

### Nuxt 4 feature, SSR, and API integration matrix

| Feature / aspect | Nuxt 4 page, Vue component & composable contract | SSR cache isolation, `$fetch` command & recovery contract |
| --- | --- | --- |
| **Track arming** | Expose composable and Vue 3 component for `track arming` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Count-in** | Expose composable and Vue 3 component for `count-in` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Punch** | Expose composable and Vue 3 component for `punch` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Loop recording** | Expose composable and Vue 3 component for `loop recording` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Take lanes** | Expose composable and Vue 3 component for `take lanes` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Comp segments** | Expose composable and Vue 3 component for `comp segments` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |
| **Recoverable disk writes** | Expose composable and Vue 3 component for `recoverable disk writes` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/recording.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-music-daw-laravel-api`. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.
<!-- layer-implementation-plan:end -->
