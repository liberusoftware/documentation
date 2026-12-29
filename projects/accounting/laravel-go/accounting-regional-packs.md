# Accounting Regional Packs — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `accounting-regional-packs`
**Host repository:** [`project-accounting-erp-laravel-go`](https://github.com/liberusoftware/project-accounting-erp-laravel-go)
**Capability module package:** `module-accounting-regional-packs-laravel-go` (`github.com/liberusoftware/module-accounting-regional-packs-laravel-go`)
**Host source status:** README-only provisioned shell; no product source tree was present in the inspected default-branch root.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Country-specific tax**
- **Reports**
- **Document formats**
- **Filing calendars**
- **Account templates**
- **Terminology**
- **Compliance tests**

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
| [CreateRegionalPack.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs/src/Actions/CreateRegionalPack.php) | `public function handle(array $attributes): RegionalPack` |
| [PublishRegionalPack.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs/src/Actions/PublishRegionalPack.php) | `public function handle(RegionalPack $pack, array $artifacts): RegionalPack` |
| [RunComplianceTests.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs/src/Actions/RunComplianceTests.php) | `public function handle(RegionalPack $pack): RegionalPack` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [RegionalPack.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs/src/Models/RegionalPack.php) | `country_code`, `locale`, `currency`, `version`, `status`, `effective_from`, `effective_to`, `metadata` |
| [RegionalPackArtifact.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs/src/Models/RegionalPackArtifact.php) | `pack_id`, `type`, `key`, `definition`, `status`, `test_results`, `metadata` |

| Observed API controller | Handler signatures |
| --- | --- |
| [RegionalPacksController.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs-api/src/Http/Controllers/RegionalPacksController.php) | `public function index(): mixed`<br>`public function store(Request $request, CreateRegionalPack $action): RegionalPack`<br>`public function show(RegionalPack $pack): RegionalPack`<br>`public function publish(Request $request, RegionalPack $pack, PublishRegionalPack $action): RegionalPack`<br>`public function test(RegionalPack $pack, RunComplianceTests $action): RegionalPack` |

**Observed route declarations:**

[modules/accounting-regional-packs-api/routes/api.php](https://github.com/liberusoftware/project-accounting-erp-laravel-filament/blob/39a49babafc0b8caf12c018abdd765f215ecf207/modules/accounting-regional-packs-api/routes/api.php)

```php
Route::middleware(['api', 'auth:sanctum', 'throttle:api'])->prefix('api/v1/accounting/regional-packs')->group(function (): void {
Route::get('/', [RegionalPacksController::class, 'index']);
Route::post('/', [RegionalPacksController::class, 'store']);
Route::get('/{pack}', [RegionalPacksController::class, 'show']);
Route::post('/{pack}/publish', [RegionalPacksController::class, 'publish']);
Route::post('/{pack}/compliance-tests', [RegionalPacksController::class, 'test']);
```
<!-- layer-implementation-plan:end -->
