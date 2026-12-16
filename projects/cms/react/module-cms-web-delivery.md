# CMS: Module Cms Web Delivery React + Inertia

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#module-cms-web-delivery). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical one-to-one React/Inertia implementation

**Package:** `module-cms-module-cms-web-delivery-react-inertia`
**Matching domain module:** `module-cms-web-delivery`
**Application:** CMS
**Source feature:** [Module Cms Web Delivery](../features/module-cms-web-delivery.md)
**Architecture:** [REACT.md](../../../standards/REACT.md) · [API.md](../../../architecture/API.md) · [Matching API module](../api/module-cms-web-delivery.md) · [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md)

## 1. Purpose and ownership

This optional React 19.2 + Inertia 3 presentation package adapts the matching domain contract through Laravel-owned Inertia routes. It contributes reusable Inertia pages, React components, hooks, typed API adapters, forms, and actions to application-owned Laravel applications while delegating authentication, authorization, validation, team context, persistence, and business rules to the matching public application/API boundary. It must not contain another module's UI, private Laravel model access, or application-specific `App\` coupling.

## 2. Module-specific surfaces

- **Canonical route rendering:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Response metadata:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Cache tags:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Preview mode:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Redirects:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Errors:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Maintenance:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Edge invalidation:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.

## 3. React 19.2 + Inertia 3 implementation

- Register a stable `module-cms-module-cms-web-delivery-react-inertia` package and expose only explicitly prefixed public exports; applications compose it explicitly.
- Keep Inertia pages under `resources/js/Pages`, shared UI under `resources/js/Components`, hooks under `resources/js/hooks`, typed contracts under `resources/js/types`, and transport/error adapters under `resources/js/lib`.
- Use `createInertiaApp`, `Link`, `router`, `useForm`, typed page props, loading/error states, and accessible components over the matching API contract; never duplicate server-side invariants in client validation.
- Resolve actor, team, locale, and sensitive-field visibility through trusted Laravel/API context and fail closed when required context is missing.

### Capability mapping

- `canonical-route-rendering`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `response-metadata`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `cache-tags`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `preview-mode`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `redirects`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `errors`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `maintenance`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `edge-invalidation`: map the matching API query/action to a focused React page, component, hook, or Inertia form.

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
- Test observable behavior with TypeScript, ESLint, Vitest, React Testing Library, Playwright, and the supported Laravel/Inertia stack; domain behavior remains covered by the owning module.

## 6. Definition of done

- Package identity, public exports, API dependency, and module dependency match `module-cms-web-delivery` one-to-one.
- Every required route or application surface has an explicit page/component/hook/form/API-action mapping and no undeclared surface is discovered.
- Production asset/SSR build, route generation, API contract compatibility, authorization, team isolation, accessibility, compatibility, and meaningful TypeScript coverage gates pass.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Inertia React host skeleton (Laravel PHP) | [`project-cms-laravel-inertia-react`](https://github.com/liberusoftware/project-cms-laravel-inertia-react) | Laravel 13 + Inertia 3 + React 19.2 host shell, web/session/CSRF routes, and Vite build ([template](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) · [wayfinder](../../wayfinders/laravel-inertia-react.md) · [runbook](../../../guides/presentation/INERTIA.md)) |
| Laravel Go full-stack backend (reuses React Inertia) | `project-cms-laravel-go` · `module-cms-web-delivery-laravel-go` (`github.com/liberusoftware/module-cms-web-delivery-laravel-go`) | Replaces Laravel PHP for backend/API with compiled Go (`net/http`/Chi/pgx) while directly reusing this React Inertia frontend module ([standard](../../../standards/LARAVEL-GO.md) · [wayfinder](../../wayfinders/laravel-go.md) · [runbook](../../../guides/presentation/LARAVEL-GO.md)) |
| Laravel Rust full-stack backend (reuses React Inertia) | `project-cms-laravel-rust` · `module-cms-web-delivery-laravel-rust` (`liberu-cms-web-delivery`) | Replaces Laravel PHP for backend/API with compiled Rust (Axum/Tokio/SQLx) while directly reusing this React Inertia frontend module ([standard](../../../standards/LARAVEL-RUST.md) · [wayfinder](../../wayfinders/laravel-rust.md) · [runbook](../../../guides/presentation/LARAVEL-RUST.md)) |
| Capability React Inertia module skeleton | [`module-cms-web-delivery-react-inertia`](https://github.com/liberusoftware/module-cms-web-delivery-react-inertia) (`@liberusoftware/module-cms-web-delivery-react-inertia`) | Reusable Inertia React pages, hooks, forms, and framework-independent React UI ([foundation](https://github.com/liberusoftware/module-boilerplate-react-inertia) · [catalog](../../../modules/skeletons/laravel-inertia-react.md)) |
| Shared React reuse | [Next.js plan](../nextjs/module-cms-web-delivery.md) · [Core plan](../core/module-cms-web-delivery.md) · [API plan](../api/module-cms-web-delivery.md) | Share presentational React components and DTO types with Next.js while keeping Inertia navigation/forms in this adapter |

### React 19.2 + Inertia 3 feature and component matrix

| Feature / aspect | Inertia React page, shared component & hook contract | Backend handler (Laravel PHP / Go / Rust), `useForm` mutation & recovery contract |
| --- | --- | --- |
| **Canonical route rendering** | Render `canonical route rendering` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Response metadata** | Render `response metadata` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Cache tags** | Render `cache tags` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Preview mode** | Render `preview mode` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Redirects** | Render `redirects` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Errors** | Render `errors` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Maintenance** | Render `maintenance` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Edge invalidation** | Render `edge invalidation` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |

### Observed domain and transport source evidence

| Observed core query | Public method signatures |
| --- | --- |
| [DeliveryRouteQuery.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-web-delivery/src/Queries/DeliveryRouteQuery.php) | `public function paginate(int $perPage = 15, string $search = '', ?string $status = null): LengthAwarePaginator`<br>`public function find(string $path): ?DeliveryRoute` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [WebDeliveryService.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-web-delivery/src/Actions/WebDeliveryService.php) | `public function __construct(private EdgeInvalidationRegistry $edge)`<br>`public function registerRoute(array $attributes): DeliveryRoute`<br>`public function updateRoute(DeliveryRoute $route, array $attributes): DeliveryRoute`<br>`public function deleteRoute(DeliveryRoute $route): void`<br>`public function render(string $path, ?string $previewToken = null): DeliveryResult`<br>`public function issuePreviewToken(DeliveryRoute $route): string`<br>`public function setMaintenance(DeliveryRoute $route, bool $enabled): DeliveryRoute`<br>`public function invalidate(array $cacheTags, string $idempotencyKey, ?string $provider = null, int\|string\|null $teamId = null): DeliveryInvalidation` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [DeliveryInvalidation.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-web-delivery/src/Models/DeliveryInvalidation.php) | `idempotency_key`, `cache_tags`, `status`, `provider`, `failure_reason`, `completed_at`, `team_id` |
| [DeliveryRoute.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-web-delivery/src/Models/DeliveryRoute.php) | `path`, `route_type`, `content_type`, `content_id`, `body`, `canonical_url`, `redirect_url`, `redirect_status`, `metadata`, `cache_tags`, `cache_ttl`, `preview_enabled`, `preview_token_hash`, `preview_expires_at`, `maintenance`, `status`, `error_status`, `error_message`, `team_id` |

| Observed API controller | Handler signatures |
| --- | --- |
| [WebDeliveryController.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/module-cms-web-delivery-api/src/Http/Controllers/WebDeliveryController.php) | `public function __construct(private DeliveryRouteQuery $routes, private WebDeliveryService $delivery)`<br>`public function index(Request $request): AnonymousResourceCollection`<br>`public function show(string $path): DeliveryRouteResource`<br>`public function create(Request $request): DeliveryRouteResource`<br>`public function update(Request $request, int $route): DeliveryRouteResource`<br>`public function destroy(int $route): JsonResponse`<br>`public function resolve(Request $request): JsonResponse`<br>`public function previewToken(int $route): JsonResponse`<br>`public function invalidate(Request $request): JsonResponse`<br>`public function maintenance(Request $request, int $route): DeliveryRouteResource` |
<!-- layer-implementation-plan:end -->
