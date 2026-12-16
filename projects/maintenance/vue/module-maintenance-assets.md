# Maintenance: Module Maintenance Assets Vue + Inertia

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#module-maintenance-assets). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical one-to-one Vue/Inertia implementation

**Package:** `module-maintenance-module-maintenance-assets-vue-inertia`
**Matching domain module:** `module-maintenance-assets`
**Application:** Maintenance
**Source feature:** [Module Maintenance Assets](../features/module-maintenance-assets.md)
**Architecture:** [VUE-INERTIA.md](../../../standards/VUE.md) · [API.md](../../../architecture/API.md) · [Matching API module](../api/module-maintenance-assets.md) · [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md)

## 1. Purpose and ownership

This optional Vue 3 + Inertia 3 presentation package adapts the matching domain contract through Laravel-owned Inertia routes. It contributes reusable Inertia pages, Vue components, hooks, typed API adapters, forms, and actions to application-owned Laravel applications while delegating authentication, authorization, validation, team context, persistence, and business rules to the matching public application/API boundary. It must not contain another module's UI, private Laravel model access, or application-specific `App\` coupling.

## 2. Module-specific surfaces

- **Hierarchies:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Categories:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Specifications:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Meters:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Warranties:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Condition:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **QR/barcodes:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **History:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.

## 3. Vue 3 + Inertia 3 implementation

- Register a stable `module-maintenance-module-maintenance-assets-vue-inertia` package and expose only explicitly prefixed public exports; applications compose it explicitly.
- Keep Inertia pages under `resources/js/Pages`, shared UI under `resources/js/Components`, composables under `resources/js/composables`, typed contracts under `resources/js/types`, and transport/error adapters under `resources/js/lib`.
- Use `createInertiaApp`, `Link`, `router`, `useForm`, typed page props, loading/error states, and accessible components over the matching API contract; never duplicate server-side invariants in client validation.
- Resolve actor, team, locale, and sensitive-field visibility through trusted Laravel/API context and fail closed when required context is missing.

### Capability mapping

- `hierarchies`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `categories`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `specifications`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `meters`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `warranties`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `condition`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `qr-barcodes`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.
- `history`: map the matching API query/action to a focused Vue page, component, hook, or Inertia form.

## 4. API contract and Inertia consumption

<!-- inertia-transport:start -->
### Inertia transport boundary

Use backend-owned Inertia page/command routes for visits and forms — served either by Laravel PHP, or by the **Laravel Go** (`net/http`/Chi/pgx) or **Laravel Rust** (Axum/Tokio/SQLx) full-stack backends that replace Laravel PHP while directly reusing these exact React/Vue Inertia frontend modules. The backend handler invokes the module's public application actions in the same host (or uses a deliberate API adapter), then returns an Inertia page/redirect response. A bare REST JSON resource response is not an Inertia page. Keep authoritative domain authorization and validation in the owning backend boundary for every path.

Independent API consumers and Next.js use their reviewed HTTP/session integration against `project-{product}-laravel-api` (or `/api/v1` parity on Laravel Go / Laravel Rust). Share DTOs and framework-independent UI primitives; keep Inertia page props, visits, form errors and redirects in the Inertia wrapper. Do not introduce loopback HTTP solely to reuse a public action inside the same host.

See the [Inertia standard](../../../standards/INERTIA.md), [Laravel Go standard](../../../standards/LARAVEL-GO.md), [Laravel Rust standard](../../../standards/LARAVEL-RUST.md), [request lifecycle](https://inertiajs.com/docs/v3/core-concepts/how-it-works) and [redirect behavior](https://inertiajs.com/docs/v3/the-basics/redirects).
<!-- inertia-transport:end -->

- Reuse the matching public application/API contracts. For HTTP consumption, use its documented schemas, routes, authentication, permissions, tenant context, errors and operation semantics; Inertia visits still require an Inertia response.
- Keep a typed module-local API client and hooks boundary; use Inertia visits for page transitions and `useForm`/`router` for mutations, preserving server validation and redirect semantics.
- Forward Sanctum cookies or approved authorization headers through a controlled first-party boundary; never persist long-lived tokens in browser storage or expose secrets in page props.
- Validate client input for user experience, but rely on the API for authoritative authorization, validation, concurrency, idempotency, and business invariants.
- Map loading, empty, stale, unauthorized, forbidden, validation, rate-limit, and server-error responses to accessible UI states.

## 5. Security and verification

- Prove allowed, denied, wrong-team, invalid, stale/concurrent, duplicate, partial-failure, and recovery paths for every exposed surface.
- Add package discovery/collision, architecture-boundary, authorization, team-context, accessibility, localization, SSR hydration where enabled, and minimal-host installation tests.
- Test observable behavior with TypeScript, ESLint, Vitest, Vue Test Utils, Playwright, and the supported Laravel/Inertia stack; domain behavior remains covered by the owning module.

## 6. Definition of done

- Package identity, public exports, API dependency, and module dependency match `module-maintenance-assets` one-to-one.
- Every required route or application surface has an explicit page/component/hook/form/API-action mapping and no undeclared surface is discovered.
- Production asset/SSR build, route generation, API contract compatibility, authorization, team isolation, accessibility, compatibility, and meaningful TypeScript coverage gates pass.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Inertia Vue host skeleton (Laravel PHP) | [`project-maintenance-laravel-inertia-vue`](https://github.com/liberusoftware/project-maintenance-laravel-inertia-vue) | Laravel 13 + Inertia 3 + Vue 3 host shell, web/session/CSRF routes, and `vue-tsc` Vite build ([template](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-vue) · [wayfinder](../../wayfinders/laravel-inertia-vue.md) · [runbook](../../../guides/presentation/INERTIA.md)) |
| Laravel Go full-stack backend (reuses Vue Inertia) | `project-maintenance-laravel-go` · `module-maintenance-assets-laravel-go` (`github.com/liberusoftware/module-maintenance-assets-laravel-go`) | Replaces Laravel PHP for backend/API with compiled Go (`net/http`/Chi/pgx) while directly reusing this Vue Inertia frontend module ([standard](../../../standards/LARAVEL-GO.md) · [wayfinder](../../wayfinders/laravel-go.md) · [runbook](../../../guides/presentation/LARAVEL-GO.md)) |
| Laravel Rust full-stack backend (reuses Vue Inertia) | `project-maintenance-laravel-rust` · `module-maintenance-assets-laravel-rust` (`liberu-maintenance-assets`) | Replaces Laravel PHP for backend/API with compiled Rust (Axum/Tokio/SQLx) while directly reusing this Vue Inertia frontend module ([standard](../../../standards/LARAVEL-RUST.md) · [wayfinder](../../wayfinders/laravel-rust.md) · [runbook](../../../guides/presentation/LARAVEL-RUST.md)) |
| Capability Vue Inertia module skeleton | [`module-maintenance-assets-vue-inertia`](https://github.com/liberusoftware/module-maintenance-assets-vue-inertia) (`@liberusoftware/module-maintenance-assets-vue-inertia`) | Reusable Inertia Vue SFC pages, composables, forms, and framework-independent Vue UI ([foundation](https://github.com/liberusoftware/module-boilerplate-vue-inertia) · [catalog](../../../modules/skeletons/laravel-inertia-vue.md)) |
| Shared Vue reuse | [Nuxt plan](../nuxt/module-maintenance-assets.md) · [Core plan](../core/module-maintenance-assets.md) · [API plan](../api/module-maintenance-assets.md) | Share presentational Vue SFCs and DTO types with Nuxt 4 while keeping Inertia navigation/forms in this adapter |

### Vue 3 + Inertia 3 feature and component matrix

| Feature / aspect | Inertia Vue SFC page, shared component & composable contract | Backend handler (Laravel PHP / Go / Rust), `useForm` mutation & recovery contract |
| --- | --- | --- |
| **Hierarchies** | Render `hierarchies` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **Categories** | Render `categories` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **Specifications** | Render `specifications` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **Meters** | Render `meters` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **Warranties** | Render `warranties` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **Condition** | Render `condition` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **QR/barcodes** | Render `qr/barcodes` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |
| **History** | Render `history` with `<script setup lang="ts">` Inertia page props (`resources/js/Pages`) and reusable Vue primitives (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); preserve drafts, focus invalid fields, and surface conflicts clearly. |

### Observed domain and transport source evidence

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateAsset.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Actions/CreateAsset.php) | `public function handle(int $teamId, array $attributes): Asset` |
| [DeleteAsset.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Actions/DeleteAsset.php) | `public function handle(int $teamId, Asset $asset): void` |
| [RecordAssetHistory.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Actions/RecordAssetHistory.php) | `public function handle(int $teamId, Asset $asset, string $type, string $note, ?int $actorId = null): Asset` |
| [UpdateAsset.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Actions/UpdateAsset.php) | `public function handle(int $teamId, Asset $asset, array $attributes): Asset` |
| [AssetPolicy.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Policies/AssetPolicy.php) | `public function viewAny(object $user): bool`<br>`public function view(object $user, Asset $asset): bool`<br>`public function create(object $user): bool`<br>`public function update(object $user, Asset $asset): bool`<br>`public function delete(object $user, Asset $asset): bool` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [Asset.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets/src/Models/Asset.php) | `team_id`, `name`, `description`, `code`, `category`, `serial_number`, `model`, `manufacturer`, `location`, `purchase_date`, `warranty_expiry`, `notes`, `condition`, `criticality`, `status`, `qr_code`, `barcode`, `sensor_enabled`, `sensor_type`, `sensor_id`, `sensor_config`, `last_sensor_reading_at`, `metadata` |

| Observed API controller | Handler signatures |
| --- | --- |
| [AssetController.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets-api/src/Http/Controllers/AssetController.php) | `public function index(Request $request): JsonResponse`<br>`public function store(Request $request, CreateAsset $create): JsonResponse`<br>`public function show(Request $request, Asset $asset): JsonResponse`<br>`public function history(Request $request, Asset $asset, RecordAssetHistory $recordHistory): JsonResponse`<br>`public function update(Request $request, Asset $asset, UpdateAsset $update): JsonResponse`<br>`public function destroy(Request $request, Asset $asset, DeleteAsset $delete): JsonResponse` |

**Observed route declarations:**

[modules/module-maintenance-assets-api/routes/api.php](https://github.com/liberusoftware/project-maintenance-laravel-filament/blob/c267d625e264e86ad223be8a3a08a3728afc7344/modules/module-maintenance-assets-api/routes/api.php)

```php
Route::middleware('auth:sanctum')->prefix('api/v1/maintenance/assets')->group(function (): void {
Route::get('/', [AssetController::class, 'index']);
Route::post('/', [AssetController::class, 'store']);
Route::post('/{asset}/history', [AssetController::class, 'history']);
Route::get('/{asset}', [AssetController::class, 'show']);
Route::patch('/{asset}', [AssetController::class, 'update']);
Route::delete('/{asset}', [AssetController::class, 'destroy']);
```
<!-- layer-implementation-plan:end -->
