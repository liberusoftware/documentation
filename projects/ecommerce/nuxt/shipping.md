# Ecommerce: Shipping Nuxt

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#shipping). Implementation also lives in the [application tree](../SOURCE-APPLICATION.md); preserve this documented module. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical one-to-one Nuxt 4 implementation

**Nuxt package:** `module-ecommerce-shipping-nuxt`
**Matching domain module:** `ecommerce-shipping`
**Application:** Ecommerce
**Source feature:** [Shipping](../features/shipping.md)
**Architecture:** [NUXT.md](../../../standards/NUXT.md) · [API.md](../../../architecture/API.md) · [Matching API module](../api/shipping.md) · [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md)

## 1. Purpose and ownership

This optional Nuxt 4 presentation package presents exactly one matching API module. It contributes reusable pages, layouts, components, composables, typed API clients, and actions to application-owned Nuxt applications while delegating authorization, validation, team context, persistence, and business rules to the `ecommerce-shipping` public API boundary. It must not contain another module's UI or depend on application `App\` classes.

## 2. Module-specific surfaces

- **Zones:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Methods:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Rates:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Packages:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Restrictions:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Free shipping:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Table rates:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Carrier adapters:** page/component/composable/API-action behavior for this module's authorized workflow.
- **Delivery estimates:** page/component/composable/API-action behavior for this module's authorized workflow.

## 3. Nuxt 4 implementation

- Register a stable `module-ecommerce-shipping-nuxt` Nuxt module or layer and expose only prefixed exports from this package; applications compose it explicitly.
- Keep pages under `app/pages`, shared UI under `app/components`, data access under `app/composables`, and typed contracts under `shared/`.
- Use typed API clients, `useFetch`/`useAsyncData`, composables, route metadata, loading/error states, and accessible components over the matching API contract; never duplicate server-side invariants in client validation.
- Resolve actor, team, locale, and sensitive-field visibility through trusted API context and fail closed when required context is missing.

### Capability mapping

- `zones`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `methods`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `rates`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `packages`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `restrictions`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `free-shipping`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `table-rates`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `carrier-adapters`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.
- `delivery-estimates`: map the API query/action to the appropriate Nuxt page, component, composable, or typed API action.

## 4. API contract and Nuxt consumption

- Consume only the matching API module linked above; use its documented OpenAPI schemas, routes, authentication, permissions, team context, pagination, errors, and operation semantics.
- Keep a typed API client and module-local composables under the package boundary; use `useFetch` or `useAsyncData` for SSR-safe reads and `$fetch` for event-driven mutations.
- Forward Sanctum cookies or approved authorization headers through a controlled client boundary; never persist long-lived tokens in browser storage or expose secrets in SSR payloads.
- Validate client input for user experience, but rely on the API for authoritative authorization, validation, concurrency, idempotency, and business invariants.
- Map loading, empty, stale, unauthorized, forbidden, validation, rate-limit, and server-error responses to accessible UI states.

## 5. Security and verification

- Prove allowed, denied, wrong-team, invalid, stale/concurrent, duplicate, partial-failure, and recovery paths for every exposed surface.
- Add package discovery/collision, architecture-boundary, authorization, team-context, accessibility, localization, and minimal-host installation tests.
- Test observable browser and SSR behavior with Vitest, Vue Test Utils, Playwright, TypeScript, and the supported Nuxt 4/Vue 3 stack; domain behavior remains covered by the owning module.

## 6. Definition of done

- Package identity, public exports, API dependency, and module dependency match `ecommerce-shipping` one-to-one.
- Every required route or application surface has an explicit page/component/composable/API-action mapping and no undeclared surface is discovered.
- Production build, route generation, API contract compatibility, authorization, team isolation, accessibility, compatibility, and meaningful TypeScript coverage gates pass.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Nuxt 4 host skeleton | [`project-ecommerce-nuxt-vue`](https://github.com/liberusoftware/project-ecommerce-nuxt-vue) | Standalone Nuxt 4 + Vue 3 application shell, Nitro server handlers, and SSR runtime config ([template](https://github.com/liberusoftware/project-boilerplate-nuxt-vue) · [wayfinder](../../wayfinders/nuxt-vue.md) · [runbook](../../../guides/presentation/NUXT.md)) |
| Shared product API backend | [`project-ecommerce-laravel-api`](https://github.com/liberusoftware/project-ecommerce-laravel-api) (or `/api/v1` parity on `project-ecommerce-laravel-go` / `project-ecommerce-laravel-rust`) | Authoritative HTTP composition root (Laravel PHP, Go, or Rust) publishing versioned `/api/v1` endpoints ([backend guide](../../../guides/LARAVEL-API-BACKENDS.md) · [API plan](../api/shipping.md)) |
| Capability Nuxt module skeleton | [`module-ecommerce-shipping-nuxt`](https://github.com/liberusoftware/module-ecommerce-shipping-nuxt) (`@liberusoftware/module-ecommerce-shipping-nuxt`) | Reusable Nuxt 4 components, composables, and typed DTO parsers ([foundation](https://github.com/liberusoftware/module-boilerplate-nuxt) · [catalog](../../../modules/skeletons/nuxt-vue.md)) |

### Nuxt 4 feature, SSR, and API integration matrix

| Feature / aspect | Nuxt 4 page, Vue component & composable contract | SSR cache isolation, `$fetch` command & recovery contract |
| --- | --- | --- |
| **Zones** | Expose composable and Vue 3 component for `zones` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Methods** | Expose composable and Vue 3 component for `methods` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Rates** | Expose composable and Vue 3 component for `rates` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Packages** | Expose composable and Vue 3 component for `packages` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Restrictions** | Expose composable and Vue 3 component for `restrictions` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Free shipping** | Expose composable and Vue 3 component for `free shipping` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Table rates** | Expose composable and Vue 3 component for `table rates` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Carrier adapters** | Expose composable and Vue 3 component for `carrier adapters` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |
| **Delivery estimates** | Expose composable and Vue 3 component for `delivery estimates` using validated DTOs from `shared/`; share framework-neutral Vue UI with [Vue Inertia](../vue/shipping.md). | Use actor/tenant-scoped `useFetch`/`useAsyncData` keys (`private, no-store` default for authenticated reads) and `$fetch` mutations against `project-ecommerce-laravel-api`. |

### Observed domain and transport source evidence

No dedicated source files were matched in the pinned module roots for this spelling. Consult the [project source map](../SOURCE-MAPPING.md) and owning domain/API plans before implementing new callables or routes.
<!-- layer-implementation-plan:end -->
