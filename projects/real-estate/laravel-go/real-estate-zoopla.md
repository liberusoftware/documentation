# Real Estate Zoopla — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `real-estate-zoopla`
**Host repository:** [`project-real-estate-laravel-go`](https://github.com/liberusoftware/project-real-estate-laravel-go)
**Capability module package:** `module-real-estate-zoopla-laravel-go` (`github.com/liberusoftware/module-real-estate-zoopla-laravel-go`)
**Host source status:** README-only provisioned shell; no product source tree was present in the inspected default-branch root.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Zoopla sync state**
- **Provider payload boundary**
- **Retry and error state**

### Adapter boundary

net/http/Chi/pgx backend; publish the approved OpenAPI /api/v1 contract and reuse only supported presentation boundaries.

Do not infer routes, DTO fields, database tables, screens or state transitions from the capability label. Derive transport fields from the versioned API schema and map only to observed domain actions, queries, policies and invariants. Where the source mapping has no evidence, record a proposed design separately and label it as proposed.

### Required implementation and verification evidence

- Pin the host and capability-module repository commit SHAs and list concrete source entry points.
- Record request/response DTOs, validation, authorization, tenant context, idempotency, concurrency and error mappings.
- Link capability-specific handlers/screens, repositories/services and tests; a manifest, registration constant or generated README is not implementation evidence.
- Demonstrate contract, authorization, tenant-isolation, failure/retry, migration and end-to-end tests, with successful build/test logs.
- Document configuration, secrets, observability, deployment, rollback and supported platform/runtime versions.

### Observed domain and transport source evidence

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [ZooplaTransport.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-zoopla/src/Contracts/ZooplaTransport.php) | `public function sendProperty(string $reference, array $payload, array $credentials): array`<br>`public function removeProperty(string $reference, array $credentials): array`<br>`public function branchPropertyList(array $credentials): array` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [ZooplaSync.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-zoopla/src/Models/ZooplaSync.php) | No literal fillable array detected; inspect the model and API schema. |

| Observed API controller | Handler signatures |
| --- | --- |
| [ZooplaSyncController.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-zoopla-api/src/Http/Controllers/ZooplaSyncController.php) | `public function index(Request $request): JsonResponse`<br>`public function store(Request $request, CreateZooplaSync $create): JsonResponse`<br>`public function show(Request $request, ZooplaSync $zooplaSync): JsonResponse`<br>`public function sync(Request $request, ZooplaSync $zooplaSync, SyncZooplaListing $sync): JsonResponse`<br>`public function update(Request $request, ZooplaSync $zooplaSync, UpdateZooplaSync $update): JsonResponse`<br>`public function destroy(Request $request, ZooplaSync $zooplaSync, DeleteZooplaSync $delete): Response` |

**Observed route declarations:**

[modules/real-estate-zoopla-api/routes/api.php](https://github.com/liberusoftware/project-real-estate-laravel-filament/blob/178d8015b601c99dec43acfdc12724aae2b3731a/modules/real-estate-zoopla-api/routes/api.php)

```php
Route::prefix('api/v1/real-estate/integrations/zoopla/syncs')->middleware(['api', 'auth:sanctum', 'throttle:api', 'api.idempotency'])->group(function (): void {
Route::get('/', [ZooplaSyncController::class, 'index']);
Route::post('/', [ZooplaSyncController::class, 'store']);
Route::post('/{zooplaSync}/sync', [ZooplaSyncController::class, 'sync']);
Route::get('/{zooplaSync}', [ZooplaSyncController::class, 'show']);
Route::delete('/{zooplaSync}', [ZooplaSyncController::class, 'destroy']);
```
<!-- layer-implementation-plan:end -->
