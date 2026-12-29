# Module Cms Hello — Laravel Go adapter

<!-- layer-implementation-plan:start -->
## Source-backed domain contract and adapter status

**Domain module:** `module-cms-hello`
**Host repository:** [`project-cms-laravel-go`](https://github.com/liberusoftware/project-cms-laravel-go)
**Capability module package:** `module-cms-hello-laravel-go` (`github.com/liberusoftware/module-cms-hello-laravel-go`)
**Host source status:** README-only provisioned shell; no product source tree was present in the inspected default-branch root.

The domain evidence below is observed in the pinned Laravel/PHP source mapping. It defines the behavior the adapter must preserve; it does not claim that this Rust, Go or Dart adapter already implements that behavior.

### Declared capability scope

- **Starter module manifest verification**
- **Service provider and route registration check**
- **Sample authorized query and action boundary**
- **Theme default view resolution smoke check**
- **Package testbench verification**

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
| [GreeterInterface.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/src/Contracts/GreeterInterface.php) | `public function greet(string $name): string` |
| [Greeter.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/src/Services/Greeter.php) | `public function __construct(private string $template)`<br>`public function greet(string $name): string` |

| Observed storage model | Fillable attributes (review sensitivity for DTO projection) |
| --- | --- |
| [Greeting.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/src/Models/Greeting.php) | `name`, `message` |

| Observed API controller | Handler signatures |
| --- | --- |
| [GreetingApiController.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/src/Http/Controllers/GreetingApiController.php) | `public function index(): AnonymousResourceCollection` |
| [HelloController.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/src/Http/Controllers/HelloController.php) | `public function __construct( private GreeterInterface $greeter, private EventBusInterface $events, )`<br>`public function __invoke(string $name = 'world'): JsonResponse` |

**Observed route declarations:**

[modules/cms-hello/routes/api.php](https://github.com/liberusoftware/project-cms-laravel-filament/blob/5d91aa9c0a3d4ae6b1cf238b324e9d0a05ba68e7/modules/cms-hello/routes/api.php)

```php
Route::get('api/v1/hello/{name?}', HelloController::class)->name('cms.hello.greet');
```
<!-- layer-implementation-plan:end -->
