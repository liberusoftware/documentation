# Crm Resource Planning — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `crm-resource-planning`
**Host repository:** [`project-crm-laravel-go`](https://github.com/liberusoftware/project-crm-laravel-go)
**Capability module package:** `module-crm-resource-planning-laravel-go` (`github.com/liberusoftware/module-crm-resource-planning-laravel-go`)
**Host source status:** README-only provisioned shell; no product source tree was present in the inspected default-branch root.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Skills**
- **Capacity**
- **Allocation**
- **Utilization**
- **Tentative/confirmed bookings**
- **Conflicts**
- **Rates**
- **Staffing forecasts**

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

| Observed core query | Public method signatures |
| --- | --- |
| [ResourcePlanningQuery.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Queries/ResourcePlanningQuery.php) | `public function skills(int $teamId)`<br>`public function capacity(int $teamId)`<br>`public function bookings(int $teamId)`<br>`public function forecasts(int $teamId)` |

| Observed core action / service / policy | Public method signatures |
| --- | --- |
| [CreateBooking.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Actions/CreateBooking.php) | `public function __construct(private readonly ResourcePlanningPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ResourceBooking` |
| [RecordForecast.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Actions/RecordForecast.php) | `public function __construct(private readonly ResourcePlanningPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ResourceForecast` |
| [SetCapacity.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Actions/SetCapacity.php) | `public function __construct(private readonly ResourcePlanningPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ResourceCapacity` |
| [SetRate.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Actions/SetRate.php) | `public function __construct(private readonly ResourcePlanningPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ResourceRate` |
| [UpsertSkill.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Actions/UpsertSkill.php) | `public function __construct(private readonly ResourcePlanningPolicy $policy)`<br>`public function execute(int $teamId, int $userId, array $input): ResourceSkill` |
| [ResourcePlanningPolicy.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Services/ResourcePlanningPolicy.php) | `public function canManage(int $teamId, int $userId): bool` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [ResourceBooking.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Models/ResourceBooking.php) | No literal fillable array detected; inspect the model and API schema. |
| [ResourceCapacity.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Models/ResourceCapacity.php) | No literal fillable array detected; inspect the model and API schema. |
| [ResourceForecast.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Models/ResourceForecast.php) | No literal fillable array detected; inspect the model and API schema. |
| [ResourceRate.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Models/ResourceRate.php) | No literal fillable array detected; inspect the model and API schema. |
| [ResourceSkill.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning/src/Models/ResourceSkill.php) | No literal fillable array detected; inspect the model and API schema. |

| Observed API controller | Handler signatures |
| --- | --- |
| [ResourcePlanningController.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning-api/src/Http/Controllers/ResourcePlanningController.php) | `public function skills(Request $r, ResourcePlanningQuery $q)`<br>`public function skill(Request $r, UpsertSkill $a)`<br>`public function capacity(Request $r, ResourcePlanningQuery $q)`<br>`public function setCapacity(Request $r, SetCapacity $a)`<br>`public function bookings(Request $r, ResourcePlanningQuery $q)`<br>`public function booking(Request $r, CreateBooking $a)`<br>`public function rate(Request $r, SetRate $a)`<br>`public function forecast(Request $r, RecordForecast $a)` |

**Observed route declarations:**

[modules/crm-resource-planning-api/routes/api.php](https://github.com/liberusoftware/project-crm-laravel-filament/blob/63aad94e94c0f9a18038e301eb979138c657be64/modules/crm-resource-planning-api/routes/api.php)

```php
Route::middleware('auth:sanctum')->prefix('api/v1/crm/resource-planning')->group(function (): void {
Route::get('/skills', [ResourcePlanningController::class, 'skills']);
Route::post('/skills', [ResourcePlanningController::class, 'skill']);
Route::get('/capacity', [ResourcePlanningController::class, 'capacity']);
Route::post('/capacity', [ResourcePlanningController::class, 'setCapacity']);
Route::get('/bookings', [ResourcePlanningController::class, 'bookings']);
Route::post('/bookings', [ResourcePlanningController::class, 'booking']);
Route::post('/rates', [ResourcePlanningController::class, 'rate']);
Route::post('/forecasts', [ResourcePlanningController::class, 'forecast']);
```
<!-- layer-implementation-plan:end -->
