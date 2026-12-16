# Accounting: Accounting Mileage React + Inertia

<!-- source-reconciliation:start -->
**Source reconciliation:** [design-to-source map](../SOURCE-MAPPING.md#accounting-mileage). No dedicated package name match was found for this layer in the scanned module manifests. Requirements and examples below describe the target design; the linked source reference records observed metadata and code, and does not certify release availability or implemented parity.
<!-- source-reconciliation:end -->

## Canonical one-to-one React/Inertia implementation

**Package:** `module-accounting-accounting-mileage-react-inertia`
**Matching domain module:** `accounting-mileage`
**Application:** Accounting
**Source feature:** [Accounting Mileage](../features/accounting-mileage.md)
**Architecture:** [REACT.md](../../../standards/REACT.md) · [API.md](../../../architecture/API.md) · [Matching API module](../api/accounting-mileage.md) · [MODULES.md](../../../architecture/MODULES.md) · [TESTING.md](../../../standards/TESTING.md)

## 1. Purpose and ownership

This optional React 19.2 + Inertia 3 presentation package adapts the matching domain contract through Laravel-owned Inertia routes. It contributes reusable Inertia pages, React components, hooks, typed API adapters, forms, and actions to application-owned Laravel applications while delegating authentication, authorization, validation, team context, persistence, and business rules to the matching public application/API boundary. It must not contain another module's UI, private Laravel model access, or application-specific `App\` coupling.

## 2. Module-specific surfaces

- **Vehicles/rates:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Trip capture/import:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Distance:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Business purpose:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Projects:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Policy:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Approval:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Reimbursement:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.
- **Regional reporting:** page, component, hook, form, and failure-state behavior for this module's authorized workflow.

## 3. React 19.2 + Inertia 3 implementation

- Register a stable `module-accounting-accounting-mileage-react-inertia` package and expose only explicitly prefixed public exports; applications compose it explicitly.
- Keep Inertia pages under `resources/js/Pages`, shared UI under `resources/js/Components`, hooks under `resources/js/hooks`, typed contracts under `resources/js/types`, and transport/error adapters under `resources/js/lib`.
- Use `createInertiaApp`, `Link`, `router`, `useForm`, typed page props, loading/error states, and accessible components over the matching API contract; never duplicate server-side invariants in client validation.
- Resolve actor, team, locale, and sensitive-field visibility through trusted Laravel/API context and fail closed when required context is missing.

### Capability mapping

- `vehicles-rates`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `trip-capture-import`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `distance`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `business-purpose`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `projects`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `policy`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `approval`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `reimbursement`: map the matching API query/action to a focused React page, component, hook, or Inertia form.
- `regional-reporting`: map the matching API query/action to a focused React page, component, hook, or Inertia form.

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

- Package identity, public exports, API dependency, and module dependency match `accounting-mileage` one-to-one.
- Every required route or application surface has an explicit page/component/hook/form/API-action mapping and no undeclared surface is discovered.
- Production asset/SSR build, route generation, API contract compatibility, authorization, team isolation, accessibility, compatibility, and meaningful TypeScript coverage gates pass.

<!-- layer-implementation-plan:start -->
## Structured feature plan, skeleton repository, and source evidence

| Delivery boundary | Repository / specification | Role in implementation |
| --- | --- | --- |
| Product Inertia React host skeleton (Laravel PHP) | [`project-accounting-erp-laravel-inertia-react`](https://github.com/liberusoftware/project-accounting-erp-laravel-inertia-react) | Laravel 13 + Inertia 3 + React 19.2 host shell, web/session/CSRF routes, and Vite build ([template](https://github.com/liberusoftware/project-boilerplate-laravel-inertia-react) · [wayfinder](../../wayfinders/laravel-inertia-react.md) · [runbook](../../../guides/presentation/INERTIA.md)) |
| Laravel Go full-stack backend (reuses React Inertia) | `project-accounting-erp-laravel-go` · `module-accounting-mileage-laravel-go` (`github.com/liberusoftware/module-accounting-mileage-laravel-go`) | Replaces Laravel PHP for backend/API with compiled Go (`net/http`/Chi/pgx) while directly reusing this React Inertia frontend module ([standard](../../../standards/LARAVEL-GO.md) · [wayfinder](../../wayfinders/laravel-go.md) · [runbook](../../../guides/presentation/LARAVEL-GO.md)) |
| Laravel Rust full-stack backend (reuses React Inertia) | `project-accounting-erp-laravel-rust` · `module-accounting-mileage-laravel-rust` (`liberu-accounting-mileage`) | Replaces Laravel PHP for backend/API with compiled Rust (Axum/Tokio/SQLx) while directly reusing this React Inertia frontend module ([standard](../../../standards/LARAVEL-RUST.md) · [wayfinder](../../wayfinders/laravel-rust.md) · [runbook](../../../guides/presentation/LARAVEL-RUST.md)) |
| Capability React Inertia module skeleton | [`module-accounting-mileage-react-inertia`](https://github.com/liberusoftware/module-accounting-mileage-react-inertia) (`@liberusoftware/module-accounting-mileage-react-inertia`) | Reusable Inertia React pages, hooks, forms, and framework-independent React UI ([foundation](https://github.com/liberusoftware/module-boilerplate-react-inertia) · [catalog](../../../modules/skeletons/laravel-inertia-react.md)) |
| Shared React reuse | [Next.js plan](../nextjs/accounting-mileage.md) · [Core plan](../core/accounting-mileage.md) · [API plan](../api/accounting-mileage.md) | Share presentational React components and DTO types with Next.js while keeping Inertia navigation/forms in this adapter |

### React 19.2 + Inertia 3 feature and component matrix

| Feature / aspect | Inertia React page, shared component & hook contract | Backend handler (Laravel PHP / Go / Rust), `useForm` mutation & recovery contract |
| --- | --- | --- |
| **Vehicles/rates** | Render `vehicles/rates` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Trip capture/import** | Render `trip capture/import` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Distance** | Render `distance` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Business purpose** | Render `business purpose` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Projects** | Render `projects` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Policy** | Render `policy` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Approval** | Render `approval` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Reimbursement** | Render `reimbursement` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |
| **Regional reporting** | Render `regional reporting` with typed Inertia page props (`resources/js/Pages`) and framework-neutral React components (`resources/js/Components`). | Submit commands via Inertia `useForm`/`router` to session/CSRF routes (Laravel PHP, Laravel Go, or Laravel Rust); map validation (422), conflict (409/412), and pending operations without losing draft state. |

### Observed domain and transport source evidence

| Observed core query | Public method signatures |
| --- | --- |
| [MileageQuery.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Queries/MileageQuery.php) | `public function trips(?int $teamId = null, int $perPage = 25): LengthAwarePaginator`<br>`public function rates(?int $teamId = null, int $perPage = 25): LengthAwarePaginator`<br>`public function regionalReport(?int $teamId = null, ?string $region = null): array` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [ApproveTrip.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/ApproveTrip.php) | `public function handle(MileageTrip $trip, string $actor, bool $approved = true, ?string $reason = null): MileageTrip` |
| [CaptureTrip.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/CaptureTrip.php) | `public function handle(array $attributes): MileageTrip` |
| [CreateVehicle.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/CreateVehicle.php) | `public function handle(array $attributes): Vehicle` |
| [RecordMileageRate.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/RecordMileageRate.php) | `public function handle(array $attributes): MileageRate` |
| [ReimburseTrip.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/ReimburseTrip.php) | `public function handle(MileageTrip $trip, string $payee, ?string $externalRef = null): MileageReimbursement` |
| [SubmitTrip.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Actions/SubmitTrip.php) | `public function handle(MileageTrip $trip): MileageTrip` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [MileageApproval.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/MileageApproval.php) | `trip_id`, `actor_ref`, `decision`, `reason`, `decided_at`, `metadata` |
| [MileagePolicy.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/MileagePolicy.php) | `team_id`, `name`, `region`, `max_distance_per_trip`, `max_distance_per_day`, `requires_purpose`, `requires_project`, `approval_threshold`, `currency`, `active`, `metadata` |
| [MileageRate.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/MileageRate.php) | `team_id`, `region`, `vehicle_type`, `currency`, `rate_per_distance`, `effective_from`, `effective_until`, `active`, `metadata` |
| [MileageReimbursement.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/MileageReimbursement.php) | `trip_id`, `payee_ref`, `currency`, `amount`, `status`, `external_ref`, `failure_message`, `paid_at`, `metadata` |
| [MileageTrip.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/MileageTrip.php) | `team_id`, `trip_ref`, `employee_ref`, `vehicle_id`, `rate_id`, `policy_id`, `project_ref`, `origin`, `destination`, `trip_date`, `distance`, `distance_unit`, `business_purpose`, `region`, `currency`, `reimbursement_amount`, `status`, `source`, `source_hash`, `submitted_at`, `approved_at`, `reimbursed_at`, `metadata` |
| [Vehicle.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage/src/Models/Vehicle.php) | `team_id`, `owner_ref`, `registration`, `make`, `model`, `fuel_type`, `co2_g_per_km`, `active`, `metadata` |

| Observed API controller | Handler signatures |
| --- | --- |
| [MileageController.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage-api/src/Http/Controllers/MileageController.php) | `public function index(Request $request, MileageQuery $query): mixed`<br>`public function store(Request $request, CaptureTrip $action): MileageResource`<br>`public function show(MileageTrip $trip): MileageResource`<br>`public function vehicles(Request $request): mixed`<br>`public function vehicle(Request $request, CreateVehicle $action): JsonResponse`<br>`public function rate(Request $request, RecordMileageRate $action): JsonResponse`<br>`public function submit(MileageTrip $trip, SubmitTrip $action): MileageResource`<br>`public function approve(Request $request, MileageTrip $trip, ApproveTrip $action): MileageResource`<br>`public function reimburse(Request $request, MileageTrip $trip, ReimburseTrip $action): JsonResponse`<br>`public function report(Request $request, MileageQuery $query): array` |

**Observed route declarations:**

[modules/accounting-mileage-api/routes/api.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-mileage-api/routes/api.php)

```php
Route::middleware(['api', 'auth:sanctum', 'throttle:api'])->prefix('api/v1/accounting/mileage')->group(function (): void {
Route::get('/', [MileageController::class, 'index'])->name('accounting.mileage.list');
Route::post('/', [MileageController::class, 'store'])->name('accounting.mileage.create');
Route::get('/vehicles', [MileageController::class, 'vehicles'])->name('accounting.mileage.vehicles');
Route::post('/vehicles', [MileageController::class, 'vehicle'])->name('accounting.mileage.vehicle');
Route::post('/rates', [MileageController::class, 'rate'])->name('accounting.mileage.rate');
Route::get('/report/regional', [MileageController::class, 'report'])->name('accounting.mileage.report');
Route::get('/{trip}', [MileageController::class, 'show'])->name('accounting.mileage.get');
Route::post('/{trip}/submit', [MileageController::class, 'submit'])->name('accounting.mileage.submit');
Route::post('/{trip}/approve', [MileageController::class, 'approve'])->name('accounting.mileage.approve');
Route::post('/{trip}/reimburse', [MileageController::class, 'reimburse'])->name('accounting.mileage.reimburse');
```
<!-- layer-implementation-plan:end -->
